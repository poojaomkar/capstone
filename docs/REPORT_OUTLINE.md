# Project report outline (MCA capstone)

Typical length is 60-90 pages. Figures that you can export are marked **[fig]**. The numbers below come from the run
packaged in `ml/artifacts/metrics.json`; if you retrain on real data, replace them.

## Front matter
Title page, certificate, declaration, acknowledgement, abstract (about 250 words), table of contents, list of figures and tables.

**Abstract draft (edit freely):**
Older adults are a prime target of digital fraud in India: fake KYC messages, OTP theft, "digital arrest" calls, UPI collect
requests and "grandchild in trouble" calls. SurakshaSathi is a multilingual (English, Hindi, Marathi) web application that lets a
senior citizen paste or speak a suspicious message, or enter a number, UPI ID or link, and receive a plain-language verdict with
reasons and next steps. A hybrid engine combines a TF-IDF text classifier with an explainable rule layer, URL heuristics and a
community report list. When a message is rated dangerous, a trusted family member is alerted and can follow a risk history on a
guardian dashboard.

## Chapter 1 - Introduction
1.1 Background: rise of cyber fraud against senior citizens. Cite NCRB / I4C / RBI annual-report statistics (look up the latest figures yourself and cite them).
1.2 Problem statement. 1.3 Objectives. 1.4 Scope and limitations. 1.5 Organisation of the report.

## Chapter 2 - Literature survey
Spam / phishing SMS detection (e.g. UCI SMS Spam Collection papers), URL phishing detection, scam-call detection, explainable text
classification, multilingual and code-mixed (Hinglish) NLP, digital literacy and accessibility for older users. End with a
**comparison table** of existing apps (Truecaller, bank anti-fraud alerts, Sanchar Saathi, Google Messages spam filter) against
SurakshaSathi: *languages, explains why, guardian alert, link check, voice input, senior-friendly UI*.

## Chapter 3 - System analysis
3.1 Feasibility (technical, economic, operational). 3.2 Stakeholders and personas (senior, family guardian, community reporter).
3.3 Functional requirements (module list from the README). 3.4 Non-functional requirements (accessibility, privacy, latency, offline-capable).
3.5 Hardware / software requirements.

## Chapter 4 - System design
4.1 Architecture **[fig: docs/ARCHITECTURE.md #1]**. 4.2 Use-case diagram. 4.3 Sequence diagram **[fig #2]**. 4.4 Decision logic **[fig #3]**.
4.5 ER diagram and data dictionary **[fig #4]**. 4.6 API design (table in README). 4.7 UI design: principles for older users (large type,
single primary action, never colour alone, three languages) with screenshots. 4.8 Security and privacy design.

## Chapter 5 - Implementation
5.1 Technology stack and why. 5.2 Text normalisation. 5.3 Dataset creation (Chapter 6 gives evaluation). 5.4 Classifier pipeline
(word + character TF-IDF, three algorithms). 5.5 Rule engine and explanation generation. 5.6 URL analysis. 5.7 Community reports.
5.8 Guardian alerts. 5.9 Front-end and voice input. 5.10 Key code listings (short excerpts only).

## Chapter 6 - Results and evaluation
Dataset: 2,352 messages (1,190 scam, 1,162 safe), 17 scam types, 16 safe types, four language styles. Train 1,792 / test 560,
split **by template** so the test set contains unseen wordings.

| Model | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| Naive Bayes (selected) | 0.957 | 0.964 | 0.950 | 0.957 |
| Logistic Regression | 0.938 | 0.907 | 0.975 | 0.940 |
| Random Forest | 0.948 | 0.950 | 0.946 | 0.948 |

Confusion matrix (Naive Bayes): 270 true safe, 10 false alarms, 14 missed scams, 266 caught scams **[fig: ml/artifacts/confusion_matrix.png]**.
Per-language accuracy on unseen wordings: English 100%, Marathi 100%, Hinglish 99%, **Hindi 79.5%**. Discuss why Hindi is lower: only
one wording per scam type in the synthetic data, so two held-out Hindi templates were never seen in any form.

Add these sections:
- **Hand-written test set** (`tests/test_analyzer.py`, 19 messages not copied from templates): all scams rated dangerous or doubtful with reasons, no genuine message rated dangerous.
- **Ablation**: ML only vs rules only vs combined (run `analyze_message` with the model removed to get rules-only; compare on your real data).
- **Error analysis**: use `sample_errors` in `metrics.json`. Show false alarms and misses and explain each.
- **Usability test** (strongly recommended): 5-10 real seniors, 5 tasks, record task success, time and comments. This is the strongest evidence for the social-impact claim.
- **Transformer comparison**: run `ml/finetune_transformer.py` on Colab and add the row.

## Chapter 7 - Testing
Unit tests (analyser, URL checker, masking), API tests, security tests (forged token, rate limit, oversized input), accessibility checks
(keyboard navigation, contrast, 200% zoom, screen reader labels), test-case table with ID, input, expected, actual, status.
Run `python -m pytest` and screenshot the passing run (69 tests).

## Chapter 8 - Conclusion and future work
Summary against objectives; limitations (see `LIMITATIONS_AND_FUTURE_WORK.md`); future work.

## References, appendices
Appendix A: user manual with screenshots. B: API reference. C: sample dataset rows. D: full test-case table. E: plagiarism / AI-use declaration as your university requires.

## Demo script (5 minutes)
1. Open the senior app, switch to Hindi, tap an example "Call about a parcel" and press **Is this safe?** to show the verdict, reasons and steps.
2. Paste a genuine bank debit alert to show it is *not* flagged.
3. Paste a message that includes "never share your OTP" to show warnings are not flagged.
4. Check a fake bank link in the Number / link tab.
5. Add a family member, run a dangerous check, then open `/guardian?code=...` and show the alert and the chart.
6. Show `pytest` passing and `ml/artifacts` plots.
