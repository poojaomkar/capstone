"""Fill the database with demo data so the guardian dashboard looks alive during a presentation.

Usage:  python seed_demo.py
Then open  http://localhost:5000/guardian?code=DEMO-2345
"""
from __future__ import annotations

import random
import sqlite3
from datetime import datetime, timedelta, timezone

from surakshasathi import db
from surakshasathi.analyzer import analyze_message
from surakshasathi.app import create_app

DEMO_CODE = "DEMO-2345"
SAMPLES = [
    "Dear customer, your SBI account will be BLOCKED today. Update your KYC immediately: http://sbi-kyc-update.xyz/verify",
    "Your Aadhaar is linked to a parcel with illegal items. You are under digital arrest. Do not disconnect this video call or tell anyone.",
    "Sir, I am calling from HDFC Bank. Share the 6 digit OTP to stop an unauthorised transaction.",
    "Congratulations! You won Rs 25,00,000 in the KBC lucky draw. Pay a processing fee of Rs 4,500 to claim. Call 9000011122",
    "Hello Dadaji, I had an accident. Please send Rs 25,000 right now and don't tell Mom and Dad.",
    "Install AnyDesk and tell us the 9 digit code so our engineer can fix your phone virus.",
    "Your electricity will be disconnected tonight at 9:30 PM. Call 9000011133 immediately.",
    "Rs 4,500 debited from your SBI A/c XX1234 on 12-03-2026. Avl Bal Rs 25,000. If this was not you, contact your branch.",
    "Your pension for November has been credited to A/c XX1234. Amount Rs 18,400.",
    "Dadi, we will reach home by 6 pm on Sunday. Please keep dinner ready. Love you!",
    "Reminder: you have an appointment with Dr. Patil at 11:00 on 5-12-2026 at City Hospital.",
    "123456 is your OTP for Amazon login. Valid for 10 minutes. Do not share this OTP with anyone.",
    "Your parcel is held at customs. Pay Rs 1,500 clearance fee at http://bit.ly/x7Kd92Q to release it.",
]


def main() -> None:
    app = create_app()
    path = app.config["DB_PATH"]
    if db.get_profile_by_code(path, DEMO_CODE):
        print(f"Demo profile already exists. Open /guardian?code={DEMO_CODE}")
        return
    prof = db.create_profile(path, "Ramesh Kulkarni", "en", "Anita Kulkarni", "anita@example.com", "9876500000",
                             pair_code=DEMO_CODE, token="demo-token-ramesh")
    rnd = random.Random(7)
    conn = sqlite3.connect(path)
    for day in range(13, -1, -1):
        for _ in range(rnd.randint(0, 4)):
            text = rnd.choice(SAMPLES)
            r = analyze_message(text, "en")
            when = datetime.now(timezone.utc) - timedelta(days=day, hours=rnd.randint(0, 10), minutes=rnd.randint(0, 59))
            cur = conn.execute(
                "INSERT INTO checks(profile_id,created_at,kind,excerpt,risk,level,category,reasons,alerted) VALUES(?,?,?,?,?,?,?,?,?)",
                (prof["id"], when.strftime("%Y-%m-%dT%H:%M:%SZ"), "message", db.mask_text(text), r["risk"], r["level"],
                 r.get("category"), "[]", 1 if r["level"] == "scam" else 0))
            if r["level"] == "scam":
                conn.execute(
                    "INSERT INTO alerts(profile_id,check_id,created_at,channel,status,message) VALUES(?,?,?,?,?,?)",
                    (prof["id"], cur.lastrowid, when.strftime("%Y-%m-%dT%H:%M:%SZ"), "log", "logged",
                     f"SurakshaSathi alert: Ramesh Kulkarni received a message rated DANGEROUS ({int(r['risk']*100)}% risk, {r['category']}). "
                     "Please call Ramesh Kulkarni and make sure no OTP, PIN or money was sent."))
    conn.commit()
    conn.close()
    for kind, val in (("phone", "9000011122"), ("phone", "9000011133"), ("url", "sbi-kyc-update.xyz")):
        db.add_report(path, kind, val)
    print(f"Demo data created. Senior app token: {prof['token']}")
    print(f"Open http://localhost:5000/guardian?code={DEMO_CODE}")


if __name__ == "__main__":
    main()
