"""Heuristic URL / link analysis (works fully offline).

Domain age (WHOIS) and live reputation lookups (Google Safe Browsing, PhishTank)
are *not* used because they need network access; see docs/FUTURE_WORK.md.
"""
from __future__ import annotations

import ipaddress
import re
from urllib.parse import urlparse

from .i18n import URL_FLAGS, URL_VERDICT, pick

OFFICIAL_DOMAINS = {
    "sbi.co.in", "onlinesbi.sbi", "sbi.bank.in", "hdfcbank.com", "icicibank.com", "axisbank.com",
    "pnbindia.in", "bankofbaroda.in", "canarabank.com", "kotak.com", "unionbankofindia.co.in",
    "irctc.co.in", "amazon.in", "amazon.com", "flipkart.com", "paytm.com", "phonepe.com",
    "npci.org.in", "rbi.org.in", "cybercrime.gov.in", "incometax.gov.in", "uidai.gov.in",
    "indiapost.gov.in", "epfindia.gov.in", "google.com", "gov.in", "nic.in",
}
BRANDS = ["sbi", "hdfc", "icici", "axis", "pnb", "kotak", "baroda", "canara", "paytm", "phonepe",
          "gpay", "irctc", "amazon", "flipkart", "uidai", "aadhaar", "aadhar", "incometax", "rbi",
          "npci", "epfo", "lic", "jio", "airtel", "bsnl"]
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "cutt.ly", "is.gd", "rb.gy", "ow.ly",
              "shorturl.at", "tiny.cc", "rebrand.ly", "wa.me"}
BAD_TLDS = {"xyz", "top", "icu", "site", "club", "live", "online", "info", "click", "buzz", "work",
            "cfd", "sbs", "rest", "fit", "link", "monster", "cyou", "vip", "shop", "store"}
KEYWORDS = ("kyc", "verify", "update", "secure", "login", "refund", "claim", "reward", "bonus",
            "prize", "winner", "gift", "unblock", "reactivate", "suspend")
SECOND_LEVEL = {"co", "gov", "nic", "org", "ac", "com", "net", "edu", "res", "bank"}

WEIGHTS = {
    "brand_impersonation": 0.65, "ip_host": 0.5, "punycode": 0.5, "at_sign": 0.4, "shortener": 0.35,
    "suspicious_tld": 0.25, "scam_keywords": 0.2, "no_https": 0.15, "many_hyphens": 0.15,
    "deep_subdomain": 0.15,
}

URL_RE = re.compile(
    r"(?:https?://[^\s<>\"']+|www\.[^\s<>\"']+|"
    r"\b(?:bit\.ly|tinyurl\.com|t\.co|goo\.gl|cutt\.ly|is\.gd|rb\.gy|ow\.ly|shorturl\.at)/[^\s<>\"']+|"
    r"\b[a-z0-9][a-z0-9\-]*(?:\.[a-z0-9\-]+)*\.(?:com|in|co|net|org|xyz|top|online|info|icu|site|club|live|click|buzz|cfd|link|me)\b(?:/[^\s<>\"']*)?)",
    re.I,
)
_TRAIL = ".,;:!?)]}>।\"'"


def extract_urls(text: str) -> list[str]:
    seen, out = set(), []
    for m in URL_RE.finditer(text or ""):
        u = m.group(0).rstrip(_TRAIL)
        # skip things that are really e-mail / UPI domains (name@bank.com)
        start = m.start()
        if start > 0 and text[start - 1] == "@":
            continue
        if u.lower() not in seen:
            seen.add(u.lower())
            out.append(u)
    return out


def registered_domain(host: str) -> str:
    parts = host.split(".")
    if len(parts) <= 2:
        return host
    if len(parts[-1]) == 2 and parts[-2] in SECOND_LEVEL:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


def _is_official(host: str) -> bool:
    reg = registered_domain(host)
    if reg in OFFICIAL_DOMAINS:
        return True
    # *.gov.in and *.nic.in are government domains
    return host.endswith(".gov.in") or host.endswith(".nic.in")


def _brand_in_host(host: str) -> str | None:
    labels = re.split(r"[.\-_]", host)
    joined_labels = [l for l in labels if l]
    for b in BRANDS:
        for l in joined_labels:
            if l == b:
                return b
            if len(b) >= 4 and (l.startswith(b) or l.endswith(b)):
                return b
            if len(b) <= 3 and re.fullmatch(rf"{b}\d*", l):
                return b
    return None


def analyze_url(url: str, lang: str = "en", reported_count: int = 0) -> dict:
    raw = url.strip()
    parsed = urlparse(raw if "://" in raw else "http://" + raw)
    scheme_given = "://" in raw
    host = (parsed.hostname or "").lower().strip(".")
    path = (parsed.path or "") + (("?" + parsed.query) if parsed.query else "")
    flags: list[str] = []

    result = {"url": raw, "host": host, "official": False}
    if not host:
        return {**result, "risk": 0.0, "level": "doubtful", "flags": [],
                "flag_texts": [], "verdict": pick(URL_VERDICT, "doubtful", lang)}

    reg = registered_domain(host)
    if _is_official(host) and "@" not in parsed.netloc and not host.startswith("xn--"):
        risk = 0.0
        result["official"] = True
        flag_ids = ["official"]
    else:
        try:
            ipaddress.ip_address(host)
            flags.append("ip_host")
        except ValueError:
            pass
        if host in SHORTENERS or reg in SHORTENERS:
            flags.append("shortener")
        if any(lbl.startswith("xn--") for lbl in host.split(".")):
            flags.append("punycode")
        if "@" in parsed.netloc:
            flags.append("at_sign")
        if parsed.scheme == "http" and (scheme_given or True) and "shortener" not in flags:
            flags.append("no_https")
        tld = host.rsplit(".", 1)[-1]
        if tld in BAD_TLDS:
            flags.append("suspicious_tld")
        if reg.count("-") >= 2 or host.count("-") >= 3:
            flags.append("many_hyphens")
        if host.count(".") >= 4:
            flags.append("deep_subdomain")
        brand = _brand_in_host(host) if "ip_host" not in flags else None
        if brand:
            flags.append("brand_impersonation")
        if any(k in host or k in path.lower() for k in KEYWORDS):
            flags.append("scam_keywords")
        keep = 1.0
        for f in flags:
            keep *= 1 - WEIGHTS[f]
        risk = 1 - keep
        flag_ids = list(flags)

    if reported_count:
        risk = max(risk, 0.9)
        flag_ids.append("reported")

    level = "scam" if risk >= 0.6 else "doubtful" if risk >= 0.3 else "safe"
    return {
        **result,
        "risk": round(risk, 3),
        "level": level,
        "flags": flag_ids,
        "flag_texts": [pick(URL_FLAGS, f, lang) for f in flag_ids],
        "verdict": pick(URL_VERDICT, level, lang),
        "reported_count": reported_count,
    }
