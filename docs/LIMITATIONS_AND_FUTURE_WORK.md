# Limitations and future work

## Known limitations (say these before the examiner does)

1. **Synthetic training data.** Scores are optimistic. See `DATASET_GUIDE.md`.
2. **Hindi / Marathi depth.** Far fewer wordings than English; Hindi accuracy on unseen wordings was 79.5% versus ~100% for the others.
3. **Keyword rules need maintenance.** Scammers change scripts; the rule list and awareness cards need regular updates.
4. **No automatic SMS / call access.** The user has to paste, share or speak the message. Android allows an SMS-reading app with explicit permission; iOS does not.
5. **No live reputation or domain age.** Offline URL heuristics can miss a well-made fake domain, and can wrongly doubt a rare real one.
6. **Voice in the browser** depends on the browser's speech recognition (best in Chrome on Android); Marathi recognition quality varies.
7. **Call audio is not analysed.** Whisper transcription is wired as an optional endpoint but real-time call monitoring is out of scope.
8. **Community reports can be abused** (false reports). A report threshold exists; production would need moderation and rate limits per user.
9. **Authentication is lightweight.** A private token plus a family code is fine for a prototype; production needs OTP login, HTTPS and consent flows.
10. **Not a guarantee.** It is advice, and always tells the user to confirm with the bank or 1930.

## Future work (pick 2-3 for your "future scope" slide)

- Fine-tune a multilingual transformer (`ml/finetune_transformer.py`, IndicBERT / MuRIL) and compare with TF-IDF.
- Native Android app with SMS and notification access and a call-screening service (with user consent).
- Voice-call scam detection on recorded calls: Whisper transcript, then the same analyser, plus tone and "pressure" cues.
- Live URL reputation (Google Safe Browsing, PhishTank) and WHOIS domain age.
- Active learning loop: the family can mark a verdict "wrong", and those messages feed the next training run.
- Integration with the national cybercrime portal and 1930 for one-tap complaint drafting.
- Image analysis: scam screenshots, QR codes and fake payment screenshots.
- More languages: Tamil, Telugu, Bengali, Gujarati, Kannada.
- WhatsApp or Telegram bot front end so seniors can forward a message to a contact and get a verdict back.
- PostgreSQL, Docker, HTTPS and role-based access for a real deployment.
