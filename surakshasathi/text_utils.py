"""Text normalisation shared by training and inference.

Keeping this in one module means the model sees exactly the same preprocessing
at training time and in production.
"""
from __future__ import annotations

import re
import unicodedata

_URL = re.compile(r"(https?://\S+|www\.\S+|\b(?:bit\.ly|tinyurl\.com|t\.co|goo\.gl|cutt\.ly)/\S+)", re.I)
_UPI = re.compile(r"\b[\w.\-]{2,}@[a-z]{2,}\b", re.I)
_PHONE = re.compile(r"(?<!\d)(?:\+?91[\s-]?)?[6-9]\d{9}(?!\d)")
_OTPNUM = re.compile(r"(?<!\d)\d{4,8}(?!\d)")
_MONEY = re.compile(r"(?:rs\.?|inr|₹)\s*[\d,]+(?:\.\d+)?", re.I)
_NUM = re.compile(r"\d+")
_SPACE = re.compile(r"\s+")


def normalize(text: str) -> str:
    """Lower-case, mask volatile tokens (urls, phones, amounts, numbers) so the
    model learns *patterns* rather than specific values."""
    text = unicodedata.normalize("NFKC", text or "")
    text = text.lower()
    text = _URL.sub(" urltoken ", text)
    text = _UPI.sub(" upitoken ", text)
    text = _PHONE.sub(" phonetoken ", text)
    text = _MONEY.sub(" moneytoken ", text)
    text = _OTPNUM.sub(" numtoken ", text)
    text = _NUM.sub(" ", text)
    return _SPACE.sub(" ", text).strip()
