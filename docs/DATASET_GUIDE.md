# Dataset guide

## What is in the box

`ml/dataset/scam_dataset.csv` is **synthetic**. `ml/generate_dataset.py` fills hand-written message templates with random values
(bank names, amounts, phone numbers, fake links) and adds light noise (casing, typos, "FWD:", emojis).

| | Count |
|---|---|
| Rows | 2,352 (1,190 scam, 1,162 safe) |
| Scam types | KYC block, OTP request, digital arrest, UPI collect, lottery, electricity cut, tax refund, family emergency, pension stop, parcel/customs, fake investment, SIM block, remote access, insurance bonus, card block, task/job, fake customer care |
| Safe types | bank debit/credit alerts, pension credit, genuine OTP, family chat, family money transfers, delivery, appointments, bills, greetings, medicine reminders, society notices, promotions, **fraud warnings**, EMI reminders, clinic calls, official services |
| Language styles | English, Hinglish (romanised Hindi), Hindi (Devanagari), Marathi (Devanagari) |

Columns: `text, label (1=scam), category, language, template_id, split`.

**Why the split is by template:** every template yields about 14 near-duplicates. With a random split, copies of the same template would
land in both train and test and the score would be meaningless. Here, whole templates are held out.

## Why you must still add real data

Template data teaches the model your wording, not the world's. Reviewers will ask about this. Plan for at least 1,500-3,000
real labelled messages and report scores on them.

## Where to get real data (check each licence and cite it)

- UCI **SMS Spam Collection** (English) - a classic benchmark; add Indian-context scams on top.
- Kaggle datasets for SMS spam / phishing SMS / phishing URLs (search "SMS spam India", "phishing URL"). Phishing URL datasets such as
  PhishTank / OpenPhish feeds can validate `url_checker.py`.
- **Your own collection (best for novelty):** ask family, friends and college staff to forward scam messages they have received
  (with consent, after removing names and numbers). Also collect *genuine* messages the same way: banks, UPI, delivery, family, society groups.
  Genuine messages are what stop false alarms.
- Public scam awareness pages (RBI, I4C, state cyber police, bank websites) list real scam scripts you can paraphrase into Hindi and Marathi.
  Write the wording yourself instead of copying.

## Labelling protocol (put this in your report)

1. Two annotators label each message independently: `scam` / `safe`, plus a scam type.
2. Compute inter-annotator agreement (Cohen's kappa) and report it.
3. Resolve disagreements by discussion.
4. Remove personal data: names, numbers, account numbers.
5. Keep a held-out test set that you never tune on.

## Adding your data

1. Create `ml/dataset/real_messages.csv` with columns `text,label,category,language`.
2. In `ml/train.py`, concatenate it with the synthetic frame and give real rows a `split` (for example 80/20, stratified by label).
   Keep synthetic rows in **train only** so the test set is 100% real.
3. Re-run `python ml/train.py` and `python -m pytest`.
4. Update the numbers in the report from the new `ml/artifacts/metrics.json`.

## Ethics

Obtain consent from contributors, anonymise, store the dataset privately, and state in the report that it contains scam content
collected for research. Do not publish raw personal messages.
