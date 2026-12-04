"""Guardian alerts.

Delivery order
--------------
* Email  - if SMTP_HOST (+ SMTP_USER / SMTP_PASSWORD / SMTP_FROM) is configured and the
           guardian has an email address.
* SMS    - if TWILIO_ACCOUNT_SID / TWILIO_AUTH_TOKEN / TWILIO_FROM are configured and the
           guardian has a phone number.
* Log    - otherwise the alert is only recorded in the `alerts` table ("demo mode"), so the
           project works offline without any paid service.

Every attempt is stored in the `alerts` table so the guardian dashboard can show it.
"""
from __future__ import annotations

import os
import smtplib
from email.message import EmailMessage

import requests

from . import db


def build_message(profile, result: dict) -> str:
    cat = result.get("category") or "Suspected scam"
    reasons = "; ".join(r["text"] for r in result.get("reasons", [])[:3])
    return (f"SurakshaSathi alert: {profile['name']} received a message rated DANGEROUS "
            f"({result['percent']}% risk, {cat}). {reasons} "
            f"Please call {profile['name']} and make sure no OTP, PIN or money was sent.")


def _send_email(profile, body: str) -> tuple[bool, str]:
    host = os.environ.get("SMTP_HOST")
    if not (host and profile["guardian_email"]):
        return False, "not configured"
    msg = EmailMessage()
    msg["Subject"] = f"Scam alert for {profile['name']}"
    msg["From"] = os.environ.get("SMTP_FROM", os.environ.get("SMTP_USER", "alerts@surakshasathi.local"))
    msg["To"] = profile["guardian_email"]
    msg.set_content(body)
    try:
        with smtplib.SMTP(host, int(os.environ.get("SMTP_PORT", "587")), timeout=10) as s:
            s.starttls()
            if os.environ.get("SMTP_USER"):
                s.login(os.environ["SMTP_USER"], os.environ.get("SMTP_PASSWORD", ""))
            s.send_message(msg)
        return True, "sent"
    except Exception as e:  # noqa: BLE001
        return False, f"failed: {e}"


def _send_sms(profile, body: str) -> tuple[bool, str]:
    sid, tok, frm = (os.environ.get(k) for k in ("TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN", "TWILIO_FROM"))
    if not (sid and tok and frm and profile["guardian_phone"]):
        return False, "not configured"
    to = profile["guardian_phone"]
    if not to.startswith("+"):
        to = "+91" + to[-10:]
    try:
        r = requests.post(f"https://api.twilio.com/2010-04-01/Accounts/{sid}/Messages.json",
                          data={"From": frm, "To": to, "Body": body[:300]}, auth=(sid, tok), timeout=10)
        return (r.status_code < 300), f"status {r.status_code}"
    except Exception as e:  # noqa: BLE001
        return False, f"failed: {e}"


def alert_guardian(db_path, profile, check_id: int, result: dict) -> dict:
    """Raise a guardian alert and return {'channel','status'}."""
    body = build_message(profile, result)
    delivered = None
    for channel, fn in (("email", _send_email), ("sms", _send_sms)):
        ok, info = fn(profile, body)
        if info != "not configured":
            db.add_alert(db_path, profile["id"], check_id, channel, "sent" if ok else "failed", body)
            if ok:
                delivered = {"channel": channel, "status": "sent"}
    if delivered is None:
        db.add_alert(db_path, profile["id"], check_id, "log", "logged", body)
        delivered = {"channel": "log", "status": "logged"}
    db.mark_alerted(db_path, check_id)
    return delivered
