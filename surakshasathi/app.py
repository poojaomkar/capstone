"""Flask application: REST API + the two web front-ends (senior app, guardian dashboard)."""
from __future__ import annotations

import os
import re
import tempfile
import time
from collections import defaultdict, deque
from pathlib import Path

from flask import Flask, jsonify, render_template, request

from . import awareness, db
from .analyzer import analyze_message, model_available
from .i18n import ENTITY, LANGS, pick
from .notifier import alert_guardian
from .url_checker import analyze_url

MAX_TEXT = 5000
RATE_LIMIT = 60          # requests ...
RATE_WINDOW = 60         # ... per this many seconds, per IP


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=False)
    base = Path(__file__).resolve().parent.parent
    app.config.update(
        DB_PATH=os.environ.get("SURAKSHA_DB", str(base / "instance" / "surakshasathi.db")),
        RATE_LIMIT=RATE_LIMIT,
        REPORT_THRESHOLD=int(os.environ.get("SURAKSHA_REPORT_THRESHOLD", "1")),
        JSON_AS_ASCII=False,
    )
    if config:
        app.config.update(config)
    db.init_db(app.config["DB_PATH"])
    DB = lambda: app.config["DB_PATH"]  # noqa: E731

    # ------------------------------------------------------------------ helpers
    hits: dict[str, deque] = defaultdict(deque)

    @app.before_request
    def _rate_limit():
        if not request.path.startswith("/api/") or app.config["RATE_LIMIT"] <= 0:
            return None
        ip = request.headers.get("X-Forwarded-For", request.remote_addr or "?").split(",")[0].strip()
        q, t = hits[ip], time.time()
        while q and t - q[0] > RATE_WINDOW:
            q.popleft()
        if len(q) >= app.config["RATE_LIMIT"]:
            return jsonify(error="Too many requests. Please wait a minute."), 429
        q.append(t)
        return None

    @app.after_request
    def _headers(resp):
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["Referrer-Policy"] = "no-referrer"
        resp.headers["Permissions-Policy"] = "microphone=(self)"
        resp.headers["Content-Security-Policy"] = (
            "default-src 'self'; style-src 'self' https://fonts.googleapis.com; "
            "font-src https://fonts.gstatic.com; img-src 'self' data:; script-src 'self'; connect-src 'self'")
        if request.path.startswith("/api/"):
            resp.headers["Cache-Control"] = "no-store"
        return resp

    def body() -> dict:
        data = request.get_json(silent=True)
        return data if isinstance(data, dict) else {}

    def lang_of(data: dict | None = None) -> str:
        l = (data or {}).get("lang") or request.args.get("lang") or "en"
        return l if l in LANGS else "en"

    def current_profile():
        return db.get_profile_by_token(DB(), request.headers.get("X-Profile-Token"))

    def lookup(kind: str, value: str) -> int:
        n = db.report_count(DB(), kind, value)
        return n if n >= app.config["REPORT_THRESHOLD"] else 0

    # -------------------------------------------------------------------- pages
    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/guardian")
    def guardian_page():
        return render_template("guardian.html")

    # ---------------------------------------------------------------------- API
    @app.get("/api/health")
    def health():
        return jsonify(status="ok", model_loaded=model_available())

    @app.post("/api/profile")
    def create_profile():
        d = body()
        name = str(d.get("name", "")).strip()[:60]
        gname = str(d.get("guardian_name", "")).strip()[:60]
        email = str(d.get("guardian_email", "")).strip()[:120] or None
        phone = re.sub(r"[^\d+]", "", str(d.get("guardian_phone", "")))[:15] or None
        if not name or not gname:
            return jsonify(error="Please enter your name and your family member's name."), 400
        if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return jsonify(error="That email address does not look right."), 400
        if phone and not re.fullmatch(r"\+?\d{10,14}", phone):
            return jsonify(error="That phone number does not look right."), 400
        res = db.create_profile(DB(), name, lang_of(d), gname, email, phone)
        return jsonify(token=res["token"], pair_code=res["pair_code"], name=name, guardian_name=gname), 201

    @app.post("/api/check")
    def check_message():
        d = body()
        text = str(d.get("text", ""))
        lang = lang_of(d)
        if len(text) > MAX_TEXT:
            return jsonify(error=f"Message too long (max {MAX_TEXT} characters)."), 413
        result = analyze_message(text, lang, lookup)
        if "error" in result:
            return jsonify(error=result["error"]), 400
        profile = current_profile()
        result["guardian_alert"] = None
        if profile:
            if lang != profile["lang"]:
                db.update_profile_lang(DB(), profile["id"], lang)
            cid = db.add_check(DB(), profile["id"], "message", text, result)
            if result["level"] == "scam":
                delivery = alert_guardian(DB(), profile, cid, result)
                result["guardian_alert"] = {"guardian_name": profile["guardian_name"], **delivery}
            result["check_id"] = cid
        return jsonify(result)

    @app.post("/api/lookup")
    def lookup_entity():
        d = body()
        value = str(d.get("value", "")).strip()
        lang = lang_of(d)
        if not value or len(value) > 500:
            return jsonify(error=pick(ENTITY, "bad_input", lang)), 400
        kind = _guess_kind(value)
        if kind is None:
            return jsonify(error=pick(ENTITY, "bad_input", lang)), 400
        n = lookup(kind, value)
        out = {"kind": kind, "value": value, "reported_count": n}
        if kind == "url":
            link = analyze_url(value, lang, n)
            out.update(level=link["level"], verdict=link["verdict"], flag_texts=link["flag_texts"], official=link["official"])
        else:
            if n:
                out.update(level="scam" if n >= 3 else "doubtful",
                           verdict=pick(ENTITY, "reported", lang).format(n=n), flag_texts=[])
            else:
                out.update(level="unknown", verdict=pick(ENTITY, "not_reported", lang), flag_texts=[])
        profile = current_profile()
        if profile:
            fake = {"risk": {"scam": .9, "doubtful": .5, "safe": .05, "unknown": .3}[out["level"]],
                    "level": "safe" if out["level"] == "unknown" else out["level"], "category": None, "reasons": []}
            db.add_check(DB(), profile["id"], "lookup", f"{kind}: {value}", fake)
        return jsonify(out)

    @app.post("/api/report")
    def report():
        d = body()
        kind = d.get("kind") or _guess_kind(str(d.get("value", "")))
        res = db.add_report(DB(), kind, str(d.get("value", ""))) if kind in ("phone", "upi", "url") else None
        if not res:
            return jsonify(error=pick(ENTITY, "bad_input", lang_of(d))), 400
        return jsonify(ok=True, **res, helpline=awareness.HELPLINE), 201

    @app.get("/api/awareness")
    def awareness_feed():
        return jsonify(awareness.feed(lang_of()))

    @app.get("/api/history")
    def history():
        p = current_profile()
        if not p:
            return jsonify(error="Unknown profile."), 401
        return jsonify(checks=db.list_checks(DB(), p["id"], limit=30))

    @app.get("/api/guardian/summary")
    def guardian_summary():
        p = db.get_profile_by_code(DB(), request.args.get("code"))
        if not p:
            return jsonify(error="That family code was not found. Check it and try again."), 404
        level = request.args.get("level")
        return jsonify(
            senior={"name": p["name"], "guardian_name": p["guardian_name"], "since": p["created_at"], "lang": p["lang"]},
            stats=db.stats(DB(), p["id"]),
            checks=db.list_checks(DB(), p["id"], limit=50, level=level),
            alerts=db.list_alerts(DB(), p["id"], limit=10),
        )

    @app.post("/api/transcribe")
    def transcribe():
        """Optional server-side speech-to-text (needs `faster-whisper`). The web app
        normally uses the browser's own speech recognition instead."""
        try:
            from faster_whisper import WhisperModel  # type: ignore
        except Exception:  # noqa: BLE001
            return jsonify(error="Server speech-to-text is not installed. Use the microphone button in the browser, "
                                 "or `pip install faster-whisper` to enable this endpoint."), 501
        f = request.files.get("audio")
        if not f:
            return jsonify(error="Send an audio file in the 'audio' field."), 400
        with tempfile.NamedTemporaryFile(suffix=Path(f.filename or "a.wav").suffix or ".wav") as tmp:
            f.save(tmp.name)
            model = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), device="cpu", compute_type="int8")
            segments, info = model.transcribe(tmp.name)
            text = " ".join(s.text.strip() for s in segments)
        return jsonify(text=text, language=info.language)

    @app.errorhandler(404)
    def _404(e):
        if request.path.startswith("/api/"):
            return jsonify(error="Not found."), 404
        return render_template("index.html"), 404

    return app


def _guess_kind(value: str) -> str | None:
    v = value.strip()
    digits = re.sub(r"\D", "", v)
    if re.fullmatch(r"(?:\+?91[\s-]?)?[6-9]\d{9}", re.sub(r"[\s-]", "", v)) or (
            len(digits) in (10, 12) and re.fullmatch(r"[\d\s+\-]+", v) and digits[-10] in "6789"):
        return "phone"
    if re.fullmatch(r"[\w.\-]{2,}@[a-zA-Z]{2,}", v):
        return "upi"
    if "." in v and " " not in v:
        return "url"
    return None


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=bool(os.environ.get("DEBUG")))
