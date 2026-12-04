from surakshasathi import db

SCAM = "Share the OTP now or your SBI account is blocked http://sbi-kyc.xyz/verify call 9876543210"


def test_health(client):
    r = client.get("/api/health")
    assert r.status_code == 200 and r.get_json()["status"] == "ok"


def test_pages_render(client):
    assert client.get("/").status_code == 200
    assert client.get("/guardian").status_code == 200


def test_security_headers(client):
    r = client.get("/")
    assert r.headers["X-Content-Type-Options"] == "nosniff"
    assert "script-src 'self'" in r.headers["Content-Security-Policy"]


def test_check_requires_text(client):
    assert client.post("/api/check", json={"text": "  "}).status_code == 400
    assert client.post("/api/check", data="not json").status_code == 400


def test_check_too_long(client):
    assert client.post("/api/check", json={"text": "a" * 6000}).status_code == 413


def test_check_without_profile_works_and_stores_nothing(client, app):
    r = client.post("/api/check", json={"text": SCAM})
    assert r.status_code == 200 and r.get_json()["level"] == "scam"
    assert r.get_json()["guardian_alert"] is None


def test_profile_validation(client):
    assert client.post("/api/profile", json={"name": "A"}).status_code == 400
    assert client.post("/api/profile", json={"name": "A", "guardian_name": "B", "guardian_email": "nope"}).status_code == 400
    assert client.post("/api/profile", json={"name": "A", "guardian_name": "B", "guardian_phone": "12"}).status_code == 400


def test_scam_check_alerts_guardian_and_is_logged(client, profile):
    h = {"X-Profile-Token": profile["token"]}
    r = client.post("/api/check", json={"text": SCAM, "lang": "en"}, headers=h).get_json()
    assert r["guardian_alert"]["guardian_name"] == "Anita"
    s = client.get("/api/guardian/summary", query_string={"code": profile["pair_code"]}).get_json()
    assert s["stats"]["totals"]["scam"] == 1
    assert len(s["alerts"]) == 1 and s["checks"][0]["alerted"] == 1


def test_safe_check_does_not_alert(client, profile):
    h = {"X-Profile-Token": profile["token"]}
    r = client.post("/api/check", json={"text": "Dadi, we reach home at 6 pm on Sunday. Love you!"}, headers=h).get_json()
    assert r["level"] == "safe" and r["guardian_alert"] is None
    s = client.get("/api/guardian/summary", query_string={"code": profile["pair_code"]}).get_json()
    assert s["alerts"] == []


def test_stored_excerpt_is_masked(client, profile):
    h = {"X-Profile-Token": profile["token"]}
    client.post("/api/check", json={"text": "Tell me your OTP 482913 and card 4111111111111111, call 9876543210"}, headers=h)
    s = client.get("/api/guardian/summary", query_string={"code": profile["pair_code"]}).get_json()
    ex = s["checks"][0]["excerpt"]
    assert "482913" not in ex and "4111111111111111" not in ex and "9876543210" not in ex


def test_guardian_code_wrong(client):
    assert client.get("/api/guardian/summary", query_string={"code": "ZZZZ-9999"}).status_code == 404
    assert client.get("/api/guardian/summary").status_code == 404


def test_guardian_code_case_insensitive_and_filter(client, profile):
    h = {"X-Profile-Token": profile["token"]}
    client.post("/api/check", json={"text": SCAM}, headers=h)
    client.post("/api/check", json={"text": "Good morning! Hope you are well."}, headers=h)
    s = client.get("/api/guardian/summary", query_string={"code": profile["pair_code"].lower(), "level": "scam"}).get_json()
    assert {c["level"] for c in s["checks"]} == {"scam"}


def test_bad_token_is_ignored_not_trusted(client):
    r = client.post("/api/check", json={"text": SCAM}, headers={"X-Profile-Token": "forged"})
    assert r.status_code == 200 and r.get_json()["guardian_alert"] is None
    assert client.get("/api/history", headers={"X-Profile-Token": "forged"}).status_code == 401


def test_report_then_lookup(client):
    assert client.post("/api/lookup", json={"value": "9123456780"}).get_json()["level"] == "unknown"
    assert client.post("/api/report", json={"value": "+91 91234 56780"}).status_code == 201
    r = client.post("/api/lookup", json={"value": "9123456780", "lang": "hi"}).get_json()
    assert r["reported_count"] == 1 and r["level"] == "doubtful"
    for _ in range(2):
        client.post("/api/report", json={"value": "9123456780"})
    assert client.post("/api/lookup", json={"value": "9123456780"}).get_json()["level"] == "scam"


def test_reported_number_in_message_raises_alarm(client):
    base = client.post("/api/check", json={"text": "Please call 9123456780 for your delivery"}).get_json()["risk"]
    client.post("/api/report", json={"value": "9123456780"})
    after = client.post("/api/check", json={"text": "Please call 9123456780 for your delivery"}).get_json()
    assert after["risk"] > base and after["level"] == "scam"


def test_lookup_kinds(client):
    assert client.post("/api/lookup", json={"value": "rahul@okaxis"}).get_json()["kind"] == "upi"
    r = client.post("/api/lookup", json={"value": "https://www.sbi.co.in"}).get_json()
    assert r["kind"] == "url" and r["official"] and r["level"] == "safe"
    assert client.post("/api/lookup", json={"value": "hello world"}).status_code == 400
    assert client.post("/api/lookup", json={"value": ""}).status_code == 400


def test_report_rejects_garbage(client):
    assert client.post("/api/report", json={"value": "abc"}).status_code == 400
    assert client.post("/api/report", json={"kind": "phone", "value": "12345"}).status_code == 400


def test_awareness_in_three_languages(client):
    for lang in ("en", "hi", "mr"):
        d = client.get("/api/awareness", query_string={"lang": lang}).get_json()
        assert len(d["cards"]) >= 6 and d["helpline"]["number"] == "1930"
    en = client.get("/api/awareness?lang=en").get_json()["cards"][0]["title"]
    hi = client.get("/api/awareness?lang=hi").get_json()["cards"][0]["title"]
    assert en != hi


def test_rate_limit(app):
    app.config["RATE_LIMIT"] = 3
    c = app.test_client()
    codes = [c.get("/api/health").status_code for _ in range(5)]
    assert codes[:3] == [200, 200, 200] and 429 in codes[3:]


def test_transcribe_not_installed_gives_clear_error(client):
    r = client.post("/api/transcribe")
    assert r.status_code in (400, 501)


def test_unknown_api_route_is_json_404(client):
    r = client.get("/api/nope")
    assert r.status_code == 404 and r.is_json


def test_db_mask_text():
    out = db.mask_text("OTP 482913 pay to rahul.k@okaxis call 9876543210")
    assert "482913" not in out and "rahul.k" not in out and out.count("•") > 10
