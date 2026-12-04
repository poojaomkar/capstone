import pytest

from surakshasathi.url_checker import analyze_url, extract_urls, registered_domain


@pytest.mark.parametrize("url", ["https://www.sbi.co.in/web/personal-banking", "https://onlinesbi.sbi", "https://www.incometax.gov.in",
                                 "https://www.irctc.co.in/nget/train-search", "https://uidai.gov.in/en/"])
def test_official_sites_are_safe(url):
    r = analyze_url(url)
    assert r["official"] and r["level"] == "safe" and r["risk"] == 0


@pytest.mark.parametrize("url", [
    "http://sbi-kyc-update.xyz/verify",
    "https://hdfc-bank-login.top",
    "http://192.168.4.20/kyc",
    "http://sbi.co.in.secure-verify.xyz/login",       # official name used as a subdomain of another site
    "https://paytm-refund-claim.online/reward",
    "http://xn--sbi-login-9xa.com",
])
def test_fake_sites_are_dangerous(url):
    r = analyze_url(url)
    assert not r["official"] and r["level"] in ("scam", "doubtful") and r["risk"] >= 0.3
    assert r["flag_texts"]


def test_shortener_flagged():
    r = analyze_url("bit.ly/3xYz9Qa")
    assert "shortener" in r["flags"]


def test_lookalike_not_treated_as_official():
    assert registered_domain("sbi.co.in.secure-verify.xyz") == "secure-verify.xyz"
    assert not analyze_url("http://sbi.co.in.secure-verify.xyz").get("official")


def test_at_sign_trick():
    r = analyze_url("http://www.sbi.co.in@evil-site.top/login")
    assert "at_sign" in r["flags"] and not r["official"]


def test_reported_link_is_dangerous():
    r = analyze_url("http://example-shop.com/offer", reported_count=3)
    assert r["level"] == "scam" and "reported" in r["flags"]


def test_extract_urls_handles_punctuation_and_bare_domains():
    urls = extract_urls("Visit www.sbi.co.in. Or click http://x-kyc.top/a?b=1, thanks! Also bit.ly/abc")
    assert "www.sbi.co.in" in urls and "http://x-kyc.top/a?b=1" in urls and "bit.ly/abc" in urls


def test_extract_urls_ignores_upi_domain():
    assert extract_urls("pay to rahul@okaxis") == []
