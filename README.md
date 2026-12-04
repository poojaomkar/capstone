# SurakshaSathi - AI-Based Senior Citizen Scam & Fraud Protection System

MCA capstone project. A web app that helps older people in India recognise scam messages, calls, links,
numbers and UPI IDs, in **English, Hindi and Marathi**, and alerts a trusted family member when something
dangerous shows up.

| For the senior (`/`) | For the family member (`/guardian`) |
|---|---|
| Paste or speak a message and press **Is this safe?** | Enter a family code to see a risk history |
| Verdict with a risk meter, plain reasons and "what to do now" | 14-day chart, most common scam types, recent checks |
| Check a phone number, UPI ID or link | Alerts that were sent, with how they were delivered |
| Scam awareness cards and the 1930 helpline | Tips on what to say when an alert arrives |

## Modules

1. **Scam message detector** (`surakshasathi/analyzer.py`, `ml/`): a TF-IDF classifier (word + character n-grams) compared across
   Naive Bayes, Logistic Regression and Random Forest, combined with an **explainable rule layer** that produces the reasons
   ("asks you to share an OTP", "creates urgency", "claims to be police") in three languages.
2. **Link, number and UPI checker** (`url_checker.py`, `db.py`): URL heuristics (look-alike bank names, shorteners, IP hosts,
   odd endings, `@` tricks, punycode) plus a community report list.
3. **Voice input**: browser speech recognition (en-IN / hi-IN / mr-IN) fills the message box. An optional
   server endpoint `/api/transcribe` uses Whisper if you install `faster-whisper`.
4. **Family guardian dashboard** (`/guardian`) and alerts (`notifier.py`): email via SMTP, SMS via Twilio, or logged only (demo mode).
5. **Senior-friendly UI**: 20px text, 56px+ tap targets, bottom tab bar, a verdict that never relies on colour alone, three languages.
6. **Awareness feed + report flow**: current scam patterns, link to **1930** and cybercrime.gov.in.

## Quick start

```bash
pip install -r requirements.txt

python ml/generate_dataset.py      # builds ml/dataset/scam_dataset.csv   (already included)
python ml/train.py                 # trains, compares 3 models, saves ml/artifacts/model.joblib (already included)

python seed_demo.py                # optional: demo data for presentations
python -m surakshasathi.app        # http://localhost:5000      (PORT=8000 to change)
#   senior app:        http://localhost:5000/
#   family dashboard:  http://localhost:5000/guardian?code=DEMO-2345    (after seed_demo.py)

python -m pytest                   # 69 tests
```

Works offline. Only the Google Fonts stylesheet needs internet; without it the page falls back to system fonts.

## How a verdict is produced

```
message --> normalise (mask urls/numbers) --> TF-IDF classifier ---------> ml_prob
        \-> rule signals (OTP, urgency, threat, authority, ...) ---------> rule_score + reasons
        \-> links (URL heuristics) + phones/UPI (community reports) -----> extra signals
final risk = noisy-OR(0.9*ml_prob, 0.9*rule_score);  critical signal => at least 0.80;
             a pure fraud *warning* ("never share your OTP") with no other signal => capped at 0.25
level: >= 65% Dangerous | 35-65% Doubtful | < 35% Looks safe        (guardian is alerted on Dangerous only)
```

The classifier and the rules cover each other: rules give explanations and catch brand-new scams the model never saw,
the model catches scam wording the rules do not know.

## REST API

| Method | Path | Purpose |
|---|---|---|
| POST | `/api/check` | `{text, lang}` -> verdict, reasons, advice, links. With `X-Profile-Token` it is saved and may alert the guardian |
| POST | `/api/lookup` | `{value}` phone / UPI / link -> report count and verdict |
| POST | `/api/report` | `{value}` report a number, UPI ID or link |
| POST | `/api/profile` | create a senior profile -> `token` (private) and `pair_code` (share with family) |
| GET | `/api/guardian/summary?code=ABCD-2345&level=scam` | dashboard data |
| GET | `/api/awareness?lang=hi` | awareness cards |
| GET | `/api/history` | the senior's own recent checks |
| POST | `/api/transcribe` | optional server speech-to-text |
| GET | `/api/health` | status and whether the model is loaded |

## Project layout

```
surakshasathi/
  app.py  analyzer.py  url_checker.py  i18n.py  db.py  notifier.py  awareness.py  text_utils.py
  templates/ (index.html, guardian.html, base.html)   static/ (css/app.css, js/*.js)
ml/
  generate_dataset.py  train.py  finetune_transformer.py (optional)  dataset/  artifacts/ (model, metrics, plots)
tests/            69 tests: analyser, URL checker, API, privacy masking, rate limiting
docs/             ARCHITECTURE.md  REPORT_OUTLINE.md  DATASET_GUIDE.md  LIMITATIONS_AND_FUTURE_WORK.md
seed_demo.py  requirements.txt  .env.example
```

## Privacy and security choices

- Messages are stored **masked** (long digit runs and UPI IDs hidden) and truncated; the raw message is never saved.
- The senior's API token and the family's pairing code are different secrets; the family code only grants read access.
- Browser rendering uses `textContent` only (no HTML injection) and a strict Content-Security-Policy; the API is rate limited per IP.
- Reports use a threshold (`SURAKSHA_REPORT_THRESHOLD`) so one malicious report cannot easily brand a real site as a scam in production.

## Read this before you present: honest limitations

- **The dataset is synthetic.** It was generated from hand-written templates (English, Hinglish, Hindi, Marathi) because no
  internet was available while building. The reported scores are measured on a *template-disjoint* split (the test set contains
  wordings the model never saw), which is fairer than a random split, but they are still **optimistic**. Real messages are messier.
  Replace or extend the data with real labelled messages (see `docs/DATASET_GUIDE.md`) and re-run `ml/train.py` before you quote numbers.
- Hindi and Marathi have far fewer wordings than English, so those are the least reliable languages.
- The transformer comparison (`ml/finetune_transformer.py`) is written but was **not run**. Run it on Colab and add the results.
- Domain age and live reputation checks (WHOIS, Google Safe Browsing) are not used because they need the internet.
- Alerts by email/SMS work only after you configure SMTP / Twilio; otherwise they are recorded in the dashboard ("demo mode").
- The app cannot read SMS or WhatsApp automatically; the user pastes, shares or speaks the message. A native Android app with
  SMS permission is listed as future work.
- This is a decision-support tool, not a guarantee. It is not a substitute for calling your bank or 1930.
