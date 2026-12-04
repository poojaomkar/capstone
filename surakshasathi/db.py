"""SQLite persistence (standard library only).

Tables
------
profiles  - one per senior; holds guardian contact, a private API token and a pairing code
checks    - every message/link check (stored MASKED, never the raw message)
reports   - community reports of phone numbers, UPI IDs and links
alerts    - guardian alerts that were raised (and how they were delivered)
"""
from __future__ import annotations

import json
import re
import secrets
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse

SCHEMA = """
CREATE TABLE IF NOT EXISTS profiles (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT NOT NULL,
    lang          TEXT NOT NULL DEFAULT 'en',
    guardian_name TEXT NOT NULL,
    guardian_email TEXT,
    guardian_phone TEXT,
    token         TEXT NOT NULL UNIQUE,
    pair_code     TEXT NOT NULL UNIQUE,
    created_at    TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS checks (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    profile_id  INTEGER NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    created_at  TEXT NOT NULL,
    kind        TEXT NOT NULL,            -- message | lookup
    excerpt     TEXT NOT NULL,            -- masked, truncated
    risk        REAL NOT NULL,
    level       TEXT NOT NULL,            -- safe | doubtful | scam
    category    TEXT,
    reasons     TEXT NOT NULL DEFAULT '[]',
    alerted     INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_checks_profile ON checks(profile_id, created_at);
CREATE TABLE IF NOT EXISTS reports (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    kind     TEXT NOT NULL,               -- phone | upi | url
    value    TEXT NOT NULL,
    count    INTEGER NOT NULL DEFAULT 1,
    first_at TEXT NOT NULL,
    last_at  TEXT NOT NULL,
    UNIQUE(kind, value)
);
CREATE TABLE IF NOT EXISTS alerts (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    profile_id INTEGER NOT NULL REFERENCES profiles(id) ON DELETE CASCADE,
    check_id   INTEGER REFERENCES checks(id) ON DELETE SET NULL,
    created_at TEXT NOT NULL,
    channel    TEXT NOT NULL,             -- email | sms | log
    status     TEXT NOT NULL,             -- sent | failed | logged
    message    TEXT NOT NULL
);
"""


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def connect(path: str | Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with closing_conn(path) as c:
        c.executescript(SCHEMA)


@contextmanager
def closing_conn(path):
    conn = connect(path)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Privacy: mask before storing
# ---------------------------------------------------------------------------
_DIGITS = re.compile(r"\d{4,}")
_UPI = re.compile(r"\b([\w.\-]{2})[\w.\-]*(@[a-z]+)\b", re.I)


def mask_text(text: str, limit: int = 240) -> str:
    """Hide long digit runs (phones, OTPs, card/account numbers) and UPI handles."""
    t = _UPI.sub(r"\1***\2", text)
    t = _DIGITS.sub(lambda m: "•" * (len(m.group(0)) - 2) + m.group(0)[-2:], t)
    t = re.sub(r"\s+", " ", t).strip()
    return t[:limit] + ("…" if len(t) > limit else "")


# ---------------------------------------------------------------------------
# Normalisation for report lookups
# ---------------------------------------------------------------------------
def norm_value(kind: str, value: str) -> str | None:
    value = (value or "").strip()
    if kind == "phone":
        d = re.sub(r"\D", "", value)
        d = d[-10:]
        return d if re.fullmatch(r"[6-9]\d{9}", d) else None
    if kind == "upi":
        v = value.lower()
        return v if re.fullmatch(r"[\w.\-]{2,}@[a-z]{2,}", v) else None
    if kind == "url":
        raw = value if "://" in value else "http://" + value
        p = urlparse(raw)
        host = (p.hostname or "").lower().strip(".")
        if not host or "." not in host:
            return None
        if host.startswith("www."):
            host = host[4:]
        path = (p.path or "").rstrip("/")
        return host + path
    return None


# ---------------------------------------------------------------------------
# Profiles
# ---------------------------------------------------------------------------
_CODE_CHARS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def new_pair_code() -> str:
    raw = "".join(secrets.choice(_CODE_CHARS) for _ in range(8))
    return raw[:4] + "-" + raw[4:]


def create_profile(path, name: str, lang: str, guardian_name: str,
                   guardian_email: str | None, guardian_phone: str | None,
                   pair_code: str | None = None, token: str | None = None) -> dict:
    token = token or secrets.token_urlsafe(24)
    with closing_conn(path) as c:
        for _ in range(10):
            code = pair_code or new_pair_code()
            try:
                cur = c.execute(
                    "INSERT INTO profiles(name,lang,guardian_name,guardian_email,guardian_phone,token,pair_code,created_at)"
                    " VALUES(?,?,?,?,?,?,?,?)",
                    (name, lang, guardian_name, guardian_email, guardian_phone, token, code, now()))
                return {"id": cur.lastrowid, "token": token, "pair_code": code}
            except sqlite3.IntegrityError:
                if pair_code:
                    raise
    raise RuntimeError("could not allocate pairing code")


def get_profile_by_token(path, token: str | None):
    if not token:
        return None
    with closing_conn(path) as c:
        return c.execute("SELECT * FROM profiles WHERE token=?", (token,)).fetchone()


def get_profile_by_code(path, code: str | None):
    if not code:
        return None
    code = code.strip().upper()
    with closing_conn(path) as c:
        return c.execute("SELECT * FROM profiles WHERE pair_code=?", (code,)).fetchone()


def update_profile_lang(path, profile_id: int, lang: str) -> None:
    with closing_conn(path) as c:
        c.execute("UPDATE profiles SET lang=? WHERE id=?", (lang, profile_id))


# ---------------------------------------------------------------------------
# Checks / alerts
# ---------------------------------------------------------------------------
def add_check(path, profile_id: int, kind: str, text: str, result: dict) -> int:
    reasons = [r["id"] for r in result.get("reasons", [])]
    with closing_conn(path) as c:
        cur = c.execute(
            "INSERT INTO checks(profile_id,created_at,kind,excerpt,risk,level,category,reasons) VALUES(?,?,?,?,?,?,?,?)",
            (profile_id, now(), kind, mask_text(text), result["risk"], result["level"],
             result.get("category"), json.dumps(reasons)))
        return cur.lastrowid


def mark_alerted(path, check_id: int) -> None:
    with closing_conn(path) as c:
        c.execute("UPDATE checks SET alerted=1 WHERE id=?", (check_id,))


def add_alert(path, profile_id: int, check_id: int | None, channel: str, status: str, message: str) -> int:
    with closing_conn(path) as c:
        cur = c.execute(
            "INSERT INTO alerts(profile_id,check_id,created_at,channel,status,message) VALUES(?,?,?,?,?,?)",
            (profile_id, check_id, now(), channel, status, message))
        return cur.lastrowid


def list_checks(path, profile_id: int, limit: int = 50, level: str | None = None) -> list[dict]:
    q = "SELECT * FROM checks WHERE profile_id=?"
    args: list = [profile_id]
    if level in ("safe", "doubtful", "scam"):
        q += " AND level=?"
        args.append(level)
    q += " ORDER BY id DESC LIMIT ?"
    args.append(limit)
    with closing_conn(path) as c:
        rows = c.execute(q, args).fetchall()
    out = []
    for r in rows:
        d = dict(r)
        d["reasons"] = json.loads(d["reasons"])
        out.append(d)
    return out


def list_alerts(path, profile_id: int, limit: int = 30) -> list[dict]:
    with closing_conn(path) as c:
        return [dict(r) for r in c.execute(
            "SELECT * FROM alerts WHERE profile_id=? ORDER BY id DESC LIMIT ?", (profile_id, limit))]


def stats(path, profile_id: int, days: int = 14) -> dict:
    since = (datetime.now(timezone.utc) - timedelta(days=days - 1)).strftime("%Y-%m-%d")
    with closing_conn(path) as c:
        rows = c.execute(
            "SELECT substr(created_at,1,10) d, level, COUNT(*) n FROM checks "
            "WHERE profile_id=? AND substr(created_at,1,10)>=? GROUP BY d, level", (profile_id, since)).fetchall()
        total = c.execute("SELECT level, COUNT(*) n FROM checks WHERE profile_id=? GROUP BY level", (profile_id,)).fetchall()
        cats = c.execute(
            "SELECT category, COUNT(*) n FROM checks WHERE profile_id=? AND level='scam' AND category IS NOT NULL "
            "GROUP BY category ORDER BY n DESC LIMIT 5", (profile_id,)).fetchall()
    series = {}
    for i in range(days):
        day = (datetime.now(timezone.utc) - timedelta(days=days - 1 - i)).strftime("%Y-%m-%d")
        series[day] = {"date": day, "safe": 0, "doubtful": 0, "scam": 0}
    for r in rows:
        if r["d"] in series:
            series[r["d"]][r["level"]] = r["n"]
    totals = {"safe": 0, "doubtful": 0, "scam": 0}
    for r in total:
        totals[r["level"]] = r["n"]
    return {"series": list(series.values()), "totals": totals,
            "top_categories": [{"category": r["category"], "count": r["n"]} for r in cats]}


# ---------------------------------------------------------------------------
# Community reports
# ---------------------------------------------------------------------------
def add_report(path, kind: str, value: str) -> dict | None:
    v = norm_value(kind, value)
    if not v:
        return None
    t = now()
    with closing_conn(path) as c:
        c.execute(
            "INSERT INTO reports(kind,value,count,first_at,last_at) VALUES(?,?,1,?,?) "
            "ON CONFLICT(kind,value) DO UPDATE SET count=count+1, last_at=excluded.last_at", (kind, v, t, t))
        row = c.execute("SELECT count FROM reports WHERE kind=? AND value=?", (kind, v)).fetchone()
    return {"kind": kind, "value": v, "count": row["count"]}


def report_count(path, kind: str, value: str) -> int:
    v = norm_value(kind, value)
    if not v:
        return 0
    with closing_conn(path) as c:
        row = c.execute("SELECT count FROM reports WHERE kind=? AND value=?", (kind, v)).fetchone()
        if row:
            return row["count"]
        if kind == "url":                       # also match a reported host with any path
            host = v.split("/", 1)[0]
            row = c.execute("SELECT count FROM reports WHERE kind='url' AND value=?", (host,)).fetchone()
            return row["count"] if row else 0
    return 0
