"""Scam message analyser: ML classifier + explainable rule layer + link/entity checks.

How a verdict is produced
-------------------------
1. ``ml_prob``   - probability from the trained TF-IDF classifier (ml/train.py).
2. ``rule_score``- noisy-OR of triggered *signals* (asks for OTP, urgency, threat ...).
                   Each signal also becomes a human-readable reason.
3. Links, phone numbers and UPI IDs in the text are checked (URL heuristics and the
   community report list) and can add signals.
4. Final risk = noisy-OR(0.9*ml_prob, 0.9*rule_score), with a floor for "critical"
   signals (OTP request, digital-arrest, remote-access ...), and a cap when the
   message is a *fraud warning* (e.g. "never share your OTP") with no other signal.
"""
from __future__ import annotations

import os
import re
from functools import lru_cache
from pathlib import Path
from typing import Callable, Optional

from .i18n import (ADVICE_BY_LEVEL, ADVICE_BY_REASON, CATEGORIES, EMPTY, LEVELS, REASONS,
                   pick)
from .text_utils import normalize
from .url_checker import analyze_url, extract_urls

MODEL_PATH = Path(os.environ.get("SURAKSHA_MODEL", Path(__file__).resolve().parent.parent / "ml" / "artifacts" / "model.joblib"))

# ---------------------------------------------------------------------------
# Signals.  (id, weight, critical, regex)
# Regexes run on lower-cased text.  No \b around non-Latin keywords.
# ---------------------------------------------------------------------------
_SHARE = (r"(?:share|tell|send|give|provide|enter|reveal|read out|read me|read|batayi|bataiye|bataye|batao|bata do|bata dijiye|"
          r"dijiye|daalein|dalein|daliye|बताइए|बताएं|बताओ|बता दीजिए|दीजिए|डालें|डालिए|सांगा|सांग|द्या|टाका|सांगू)")
_SECRET = r"(?:otp|pin|cvv|password|passcode|ओटीपी|पिन|पासवर्ड|पासकोड|एटीएम)"

SIGNALS: list[tuple[str, float, bool, str]] = [
    ("asks_otp", 0.55, True,
     rf"{_SHARE}[^.!?\n]{{0,45}}{_SECRET}|{_SECRET}[^.!?\n]{{0,45}}{_SHARE}"),
    ("asks_card", 0.5, False,
     r"card number|cvv|expiry|net ?banking (?:password|login|id)|कार्ड नंबर|कार्ड नंबर|कार्ड क्रमांक|card details|atm pin"),
    ("urgency", 0.2, False,
     r"immediately|urgent|right now|asap|expires? (?:today|soon|in)|within \d+ ?(?:hours?|hrs?|mins?|minutes?)|"
     r"last chance|final notice|before midnight|today only|turant|abhi|aaj raat|तुरंत|अभी|आज ही|आज रात|फौरन|"
     r"त्वरित|आत्ताच|आजच|लगेच|तातडीने|\d+ ?(?:ghante|घंटे|तास)"),
    ("threat", 0.3, False,
     r"(?:will be|has been|been|is being|gets?) (?:blocked|suspended|disconnected|frozen|cancelled|canceled|stopped|deactivated)|"
     r"account (?:blocked|suspended|frozen)|(?:block|band|freeze|frozen) ho (?:jayega|jaega|gaya)|"
     r"ब्लॉक|बंद कर दिया जाएगा|बंद कर दी जाएगी|बंद हो जाएगा|काट दिया जाएगा|फ्रीज़|फ्रीज|गोठव|बंद होईल|बंद केले जाईल|"
     r"बंद केली जाईल|तोडले जाईल|कट जाएगा|कट जायेगा|band ho jayega|kat jayega|stopped from next month|"
     r"will be cancelled|will be cut|will be returned"),
    ("kyc", 0.3, False,
     r"(?:kyc|pan|aadhaar|aadhar|आधार|पॅन|पैन)[^.!?\n]{0,60}(?:update|verify|expire|link|अपडेट|सत्यापित|पडताळा|वेरिफाई)|"
     r"(?:update|verify|expire|अपडेट)[^.!?\n]{0,40}(?:kyc|pan|aadhaar|aadhar)|kyc (?:expired|pending|update)|केवाईसी"),
    ("authority", 0.55, True,
     r"digital arrest|डिजिटल अरेस्ट|डिजिटल ॲरेस्ट|money laundering|मनी लॉन्ड्रिंग|"
     r"(?:cbi|ed officer|narcotics|cyber ?crime|customs|police|trai|rbi|income tax|court|supreme court|सीबीआई|पुलिस|पोलीस|"
     r"साइबर क्राइम|सायबर क्राईम)[^.!?\n]{0,80}(?:arrest|case|illegal|warrant|parcel|drugs|fir|गिरफ़्तार|गिरफ्तार|अटक|मामला|केस|अवैध|बेकायदेशीर|पार्सल)|"
     r"(?:arrest|warrant|गिरफ़्तार|गिरफ्तार|अटक)[^.!?\n]{0,60}(?:today|aadhaar|case|आज|आधार)|"
     r"parcel[^.!?\n]{0,50}(?:illegal|drugs|contraband)|पार्सल[^.!?\n]{0,60}(?:अवैध|बेकायदेशीर|drugs)"),
    ("secrecy", 0.45, False,
     r"(?:do not|don'?t|dont) (?:tell|inform|disconnect|cut|hang up)[^.!?\n]{0,30}|kisi ko mat|mat batana|mat batao|call mat kaat|"
     r"मत बताना|मत बताएं|किसी को न बताएं|कॉल न काटें|कॉल मत काटें|सांगू नका|कॉल कट करू नका|कोणालाही सांगू नका|"
     r"keep (?:this|it) (?:a )?secret|तुम्हाला .{0,20}गुप्त|गुप्त रखें"),
    ("fee", 0.45, False,
     r"(?:processing|clearance|registration|gst|redelivery|release|advance|handling|customs)\s+(?:fee|charge|charges|शुल्क)|"
     r"(?:fee|charge|शुल्क|चार्ज)[^.!?\n]{0,30}(?:to (?:claim|release|unlock|receive)|जमा|भरा|भरें)|"
     r"(?:deposit|pay|जमा करें|भरें|भरा)[^.!?\n]{0,30}(?:rs\.?|₹|moneytoken)[^.!?\n]{0,50}(?:fee|claim|release|unlock|join|शुल्क)|"
     r"(?:प्रोसेसिंग|क्लियरेंस|क्लिअरन्स|प्रक्रिया)\s*शुल्क|GST शुल्क|gst fee"),
    ("prize", 0.4, False,
     r"congratulations|you(?:'ve| have) won|lucky (?:draw|winner)|kbc|jackpot|free gift|gift voucher|"
     r"badhai ho|jeete hain|inaam|बधाई|इनाम|जीते हैं|जीता है|अभिनंदन|बक्षीस|जिंकले|लकी ड्रॉ"),
    ("upi_request", 0.5, True,
     r"collect request|approve (?:the )?(?:request|collect)|enter (?:your )?upi pin|upi pin (?:to|daal|daalein)|"
     r"by mistake|galti se|send (?:it )?back|request (?:accept|स्वीकार)|रिक्वेस्ट स्वीकार|रिक्वेस्ट अस्वीकार नका|"
     r"यूपीआई पिन|upi पिन|upi pin|गलती से|चुकून पाठव|चुकून"),
    ("returns", 0.5, False,
     r"guaranteed|assured (?:profit|returns?)|double your money|zero risk|no risk|risk[- ]free|\d+ ?% (?:returns?|profit)|"
     r"vip (?:stock|tips|group)|गारंटीड|गारंटी|हमखास|कोई जोखिम नहीं|कोणताही धोका नाही|निश्चित मुनाफ़ा|डबल"),
    ("remote_access", 0.6, True,
     r"anydesk|any desk|teamviewer|team viewer|quick ?support|rustdesk|airdroid|screen ?share|remote access|"
     r"एनीडेस्क|टीमव्यूअर"),
    ("task_job", 0.35, False,
     r"(?:earn|kamayein|कमाएं|कमवा)[^.!?\n]{0,40}(?:daily|per day|roz|रोज़|रोज)[^.!?\n]{0,60}(?:home|like|task|video|ghar|घर)|"
     r"like (?:videos?|youtube)|part[- ]time job|simple (?:online )?tasks?|work from home|घर बैठे|घरबसल्या|"
     r"telegram (?:group|channel)|टेलीग्राम"),
    ("safe_account", 0.6, True,
     r"safe account|secure account|(?:move|transfer|shift)[^.!?\n]{0,40}(?:savings|money|funds)[^.!?\n]{0,40}(?:safe|secure|rbi) account|"
     r"surakshit (?:khate|account)|सुरक्षित खाते|सुरक्षित खात्यात|सुरक्षित खाता|rbi (?:safe )?account"),
    ("family_emergency", 0.5, True,
     r"(?:grand(?:pa|ma|father|mother)|dadi|dada(?:ji)?|nani|nana|दादा(?:जी)?|दादी|नाना|नानी|आजोबा|आजी).{0,100}"
     r"(?:accident|trouble|police|hospital|jail|mushkil|मुसीबत|अपघात|अडचण|एक्सीडेंट|पुलिस|पोलीस).{0,140}"
     r"(?:send|transfer|bhej|pay|paise|रुपये|पैसे|भेज|पाठवा|पाठव|rs\b|moneytoken)|"
     r"(?:i am|i'm|main) (?:in trouble|mushkil mein).{0,100}(?:send|transfer|bhej)|"
     r"new number.{0,100}(?:send|transfer|urgent|paise)"),
]
_COMPILED = [(i, w, c, re.compile(p, re.I)) for i, w, c, p in SIGNALS]

# Sentences like "never share your OTP" are fraud *warnings*; remove them before rule matching.
_NEGATION = re.compile(
    r"do not|don'?t|dont|never|na batayein|na bataye|kabhi nahi|कभी नहीं|न बताएं|न बताएँ|मत बताइए|न करें|न दें|नका|कभी .{0,25}नहीं|कधीही|"
    r"will never|never asks?|never ask", re.I)
_SECRET_WORDS = re.compile(_SECRET, re.I)
_AWARENESS = re.compile(r"beware|safety tip|stay alert|be careful|savdhan|सावधान|सावध|धोखाधड़ी से|फसवणुकीपासून|dhokha|report suspicious|1930", re.I)
_SENT_SPLIT = re.compile(r"[.!?\n।]+")


def split_warnings(text: str) -> tuple[str, bool]:
    """Return (text with warning sentences removed, had_warning)."""
    kept, had = [], False
    for s in _SENT_SPLIT.split(text):
        if not s.strip():
            continue
        is_warn = (bool(_NEGATION.search(s)) and bool(_SECRET_WORDS.search(s))) or bool(_AWARENESS.search(s))
        if is_warn:
            had = True
        else:
            kept.append(s)
    return ". ".join(kept), had


# ---------------------------------------------------------------------------
# Entities
# ---------------------------------------------------------------------------
_PHONE = re.compile(r"(?<![\d])(?:\+?91[\s-]?)?([6-9]\d{4}[\s-]?\d{5})(?!\d)")
_UPI_HANDLES = ("okaxis|oksbi|okhdfcbank|okicici|ybl|ibl|axl|paytm|apl|upi|sbi|icici|hdfcbank|axisbank|"
                "ybl|fbl|pingpay|postbank|barodampay|cnrb|unionbank|kotak|airtel|jio|slc|freecharge|waicici|waaxis|wahdfcbank|wasbi")
_UPI = re.compile(rf"\b([\w.\-]{{2,}}@(?:{_UPI_HANDLES}))\b", re.I)


def extract_entities(text: str) -> dict:
    phones = list(dict.fromkeys(re.sub(r"\D", "", m.group(1)) for m in _PHONE.finditer(text or "")))
    upis = list(dict.fromkeys(m.group(1).lower() for m in _UPI.finditer(text or "")))
    return {"phones": phones, "upis": upis, "urls": extract_urls(text or "")}


# ---------------------------------------------------------------------------
# Language detection (rough, for display and analytics only)
# ---------------------------------------------------------------------------
_MR_MARKERS = re.compile(r"आहे|आहेत|तुमचे|तुमची|तुमच्या|करा|नका|होईल|मी |आणि|पाठवा|सांगा|जाईल")
_HI_MARKERS = re.compile(r"है|हैं|आपका|आपकी|करें|कृपया|और|नहीं|जाएगा|भेज")
_HINGLISH = re.compile(r"\b(aap|aapka|aapki|karein|kripya|hai|hain|nahi|jayega|batayein|bhej|mein|apna|turant|abhi|paise)\b", re.I)


def detect_language(text: str) -> str:
    dev = sum(1 for ch in text if "ऀ" <= ch <= "ॿ")
    if dev > max(5, 0.2 * len(text)):
        return "mr" if len(_MR_MARKERS.findall(text)) > len(_HI_MARKERS.findall(text)) else "hi"
    if len(_HINGLISH.findall(text)) >= 2:
        return "hinglish"
    return "en"


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------
@lru_cache(maxsize=1)
def _load_model():
    try:
        import joblib
        return joblib.load(MODEL_PATH)
    except Exception:  # model missing -> rule-only mode
        return None


def model_available() -> bool:
    return _load_model() is not None


def ml_probability(text: str) -> Optional[float]:
    model = _load_model()
    if model is None:
        return None
    return float(model.predict_proba([text])[0][1])


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------
CATEGORY_PRIORITY = ["remote_access", "authority", "family_emergency", "safe_account", "prize", "upi_request",
                     "returns", "task_job", "fee", "kyc", "threat", "asks_otp", "asks_card", "bad_link"]
Lookup = Callable[[str, str], int]  # (kind, value) -> number of reports


def analyze_message(text: str, lang: str = "en", lookup: Optional[Lookup] = None) -> dict:
    text = (text or "").strip()
    if not text:
        return {"error": pick({"e": EMPTY}, "e", lang) if False else EMPTY.get(lang, EMPTY["en"])}
    lang = lang if lang in ("en", "hi", "mr") else "en"

    entities = extract_entities(text)
    scan_text, had_warning = split_warnings(text)
    scan_lower = scan_text.lower()

    triggered: list[tuple[str, float, bool]] = []
    for sid, w, crit, rx in _COMPILED:
        if rx.search(scan_lower):
            triggered.append((sid, w, crit))

    # links
    reported = {"phones": {}, "upis": {}, "urls": {}}
    link_results = []
    for u in entities["urls"]:
        rc = lookup("url", u) if lookup else 0
        if rc:
            reported["urls"][u] = rc
        link_results.append(analyze_url(u, lang, rc))
    worst_link = max((l["risk"] for l in link_results), default=0.0)
    if worst_link >= 0.3:
        triggered.append(("bad_link", min(0.6, 0.3 + worst_link * 0.4), worst_link >= 0.85))

    if lookup:
        for p in entities["phones"]:
            if (rc := lookup("phone", p)):
                reported["phones"][p] = rc
        for upi in entities["upis"]:
            if (rc := lookup("upi", upi)):
                reported["upis"][upi] = rc
    if any(reported[k] for k in reported):
        triggered.append(("reported_entity", 0.6, True))

    # score
    keep = 1.0
    for _, w, _ in triggered:
        keep *= 1 - w
    rule_score = 1 - keep
    critical = any(c for _, _, c in triggered)

    ml_prob = ml_probability(text)
    if ml_prob is None:
        risk = rule_score
    else:
        risk = 1 - (1 - 0.9 * ml_prob) * (1 - 0.9 * rule_score)
    if critical:
        risk = max(risk, 0.8)
    if had_warning and not triggered:
        risk = min(risk, 0.25)

    # rules that did not fire but ML is very sure -> still explain
    reason_ids = [s for s, _, _ in sorted(triggered, key=lambda t: -t[1])]
    level = "scam" if risk >= 0.65 else "doubtful" if risk >= 0.35 else "safe"
    if level == "safe":
        reason_ids = []  # nothing worth warning about
    elif not reason_ids:
        reason_ids.append("ml_pattern")   # the verdict must always explain itself

    headline, summary = pick(LEVELS, level, lang)
    reasons = [{"id": r, "text": pick(REASONS, r, lang)} for r in reason_ids]

    advice = list(pick(ADVICE_BY_LEVEL, level, lang))
    if level != "safe":
        for r in reason_ids:
            if r in ADVICE_BY_REASON:
                advice.insert(0, pick(ADVICE_BY_REASON, r, lang))
        advice = list(dict.fromkeys(advice))[:6]

    category = None
    if level != "safe":
        for r in CATEGORY_PRIORITY:          # most specific scam type first
            if r in reason_ids:
                category = r
                break
        category = pick(CATEGORIES, category or "generic", lang)
    reasons = reasons[:5]

    return {
        "risk": round(risk, 3),
        "percent": int(round(risk * 100)),
        "level": level,
        "headline": headline,
        "summary": summary,
        "category": category,
        "reasons": reasons,
        "advice": advice,
        "links": link_results,
        "entities": entities,
        "reported": reported,
        "detected_language": detect_language(text),
        "engine": {"ml_probability": None if ml_prob is None else round(ml_prob, 3),
                   "rule_score": round(rule_score, 3), "model_loaded": ml_prob is not None,
                   "fraud_warning_text": had_warning},
    }
