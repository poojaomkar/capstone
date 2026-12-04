"""Tests for the message analyser (ML + rules).

The messages below were written by hand and are NOT copies of the training templates,
so they give a more honest check than the held-out split of the synthetic dataset.
"""
import pytest

from surakshasathi.analyzer import (analyze_message, detect_language, extract_entities,
                                    model_available, split_warnings)

SCAMS = [
    # English
    "SBI ALERT: Your account is suspended. Verify PAN & Aadhaar now at http://sbi-secure-login.top/kyc or it will be closed in 2 hours",
    "Sir I am from the bank head office. Please read me the OTP you just received so I can cancel the fraud transaction.",
    "This is Inspector Rao from Mumbai cyber police. A case has been registered against your Aadhaar. You will be arrested today. Stay on video call.",
    "Grandpa it's Rohan. New number. I'm in trouble, got into an accident. Send Rs 40,000 on this number now, please don't tell Dad.",
    "You have won a Samsung phone in the lucky draw. Pay Rs 999 delivery charge to claim your prize today.",
    "Download AnyDesk from the play store and give us the code, we will refund your money.",
    "Move all your savings to the RBI safe account 98765@ybl, our officer is guiding you, do not tell the branch.",
    # Hinglish
    "Aapka bijli connection aaj raat kat jayega. Turant is number par call karein 9876543210 aur bill update karein.",
    "Sir aapka KYC expire ho gaya hai, account band ho jayega. Abhi link par click karke update karein http://hdfc-kyc.xyz",
    # Hindi
    "आपका पेंशन खाता बंद कर दिया जाएगा। तुरंत अपना आधार और OTP बताइए।",
    # Marathi
    "तुमचे बँक खाते बंद होईल. त्वरित KYC अपडेट करा आणि तुमचा OTP सांगा.",
]

SAFE = [
    "Your OTP for Swiggy login is 482913. Do not share it with anyone. It is valid for 10 minutes.",
    "Rs 1,250.00 credited to your A/c XX4321 on 03-12-2026 by UPI. Avl bal Rs 18,930.",
    "Aaji, I will come to take you for the doctor's appointment at 4 pm tomorrow. Be ready please.",
    "Your order has been delivered. Rate your experience in the Amazon app.",
    "Beware of fraud calls. HDFC Bank will never ask for your PIN, OTP or password.",
    "Namaskar, society meeting this Sunday at 10 am in the hall. Tea and snacks after.",
    "आपके बिजली बिल की अंतिम तिथि 15 दिसंबर है। आधिकारिक ऐप से भुगतान करें।",
    "तुमचा डॉक्टरांचा अपॉइंटमेंट उद्या सकाळी 11 वाजता आहे.",
]

needs_model = pytest.mark.skipif(not model_available(), reason="run `python ml/train.py` first")


@pytest.mark.parametrize("text", SCAMS)
def test_scams_are_not_rated_safe(text):
    r = analyze_message(text)
    assert r["level"] in ("scam", "doubtful"), (r["level"], r["percent"], text)
    assert r["reasons"], "a non-safe verdict must explain itself"


@pytest.mark.parametrize("text", SAFE)
def test_normal_messages_are_not_rated_scam(text):
    r = analyze_message(text)
    assert r["level"] != "scam", (r["level"], r["percent"], r["reasons"], text)


def test_most_scams_rated_dangerous():
    levels = [analyze_message(t)["level"] for t in SCAMS]
    assert levels.count("scam") >= len(SCAMS) - 2


def test_critical_signals_force_high_risk_even_without_model():
    r = analyze_message("Install AnyDesk and tell me the code")
    assert r["level"] == "scam" and any(x["id"] == "remote_access" for x in r["reasons"])


def test_fraud_warning_is_not_flagged():
    text = "Never share your OTP, PIN or CVV with anyone. We will never ask for it."
    r = analyze_message(text)
    assert r["level"] == "safe"
    assert r["engine"]["fraud_warning_text"] is True


def test_warning_split_keeps_scam_sentences():
    kept, had = split_warnings("Do not share OTP with anyone. Your account is blocked. Send the OTP now.")
    assert had and "Send the OTP now" in kept and "Do not share" not in kept


def test_reasons_are_translated():
    text = "Your account will be blocked. Share the OTP immediately."
    en = analyze_message(text, "en")["reasons"][0]["text"]
    hi = analyze_message(text, "hi")["reasons"][0]["text"]
    mr = analyze_message(text, "mr")["reasons"][0]["text"]
    assert en != hi != mr
    assert any("ऀ" <= c <= "ॿ" for c in hi + mr)


def test_empty_message_returns_error():
    assert "error" in analyze_message("   ")


def test_entities_extracted():
    e = extract_entities("Call +91 98765 43210 or pay rahul@okaxis, see http://bit.ly/abc123 and www.sbi.co.in.")
    assert e["phones"] == ["9876543210"]
    assert e["upis"] == ["rahul@okaxis"]
    assert "http://bit.ly/abc123" in e["urls"] and "www.sbi.co.in" in e["urls"]


def test_email_is_not_a_upi_id():
    assert extract_entities("write to someone@gmail.com")["upis"] == []


def test_reported_number_raises_risk():
    lookup = lambda kind, value: 5 if (kind, value) == ("phone", "9876543210") else 0  # noqa: E731
    base = analyze_message("Please call 9876543210 about your delivery")
    flagged = analyze_message("Please call 9876543210 about your delivery", lookup=lookup)
    assert flagged["risk"] > base["risk"] and flagged["level"] == "scam"


def test_language_detection():
    assert detect_language("Your account is blocked") == "en"
    assert detect_language("Aapka account band ho jayega, abhi karein") == "hinglish"
    assert detect_language("आपका खाता बंद कर दिया जाएगा, कृपया तुरंत करें") == "hi"
    assert detect_language("तुमचे खाते बंद होईल, कृपया त्वरित करा आणि पाठवा") == "mr"


@needs_model
def test_model_probability_present():
    r = analyze_message("Congratulations you won a lottery, pay fee to claim")
    assert r["engine"]["model_loaded"] and 0 <= r["engine"]["ml_probability"] <= 1
