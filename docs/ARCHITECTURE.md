# Architecture

Diagrams are in Mermaid. They render on GitHub, in VS Code (Markdown Preview Mermaid extension) and at mermaid.live,
so you can export them as images for your report.

## 1. System overview

```mermaid
flowchart LR
  subgraph Client["Browser (PWA-style web app)"]
    S["Senior app<br/>paste / speak / check"]
    G["Family dashboard"]
  end
  subgraph Server["Flask server"]
    API["REST API<br/>app.py"]
    AN["Analyzer<br/>analyzer.py"]
    URL["URL checker<br/>url_checker.py"]
    NOTI["Notifier<br/>notifier.py"]
  end
  ML[("TF-IDF model<br/>model.joblib")]
  DB[("SQLite<br/>profiles, checks,<br/>reports, alerts")]
  EXT["SMTP / Twilio<br/>(optional)"]

  S -->|/api/check, /api/lookup, /api/report| API
  G -->|/api/guardian/summary| API
  API --> AN --> ML
  AN --> URL
  AN -->|report counts| DB
  API --> DB
  API --> NOTI --> EXT
  NOTI --> DB
```

## 2. What happens when a senior presses "Is this safe?"

```mermaid
sequenceDiagram
  actor Senior
  participant UI as Browser
  participant API as Flask API
  participant AN as Analyzer
  participant DB as SQLite
  participant N as Notifier
  actor Family

  Senior->>UI: paste or speak message, press button
  UI->>API: POST /api/check {text, lang} + X-Profile-Token
  API->>AN: analyze_message(text, lang, report_lookup)
  AN->>AN: mask volatile tokens, ML probability
  AN->>AN: rule signals + reasons (en/hi/mr)
  AN->>DB: report counts for phones, UPI IDs, links
  AN-->>API: risk, level, reasons, advice, link checks
  API->>DB: save masked excerpt + verdict
  alt level = Dangerous and profile exists
    API->>N: alert_guardian()
    N->>Family: email / SMS (or log in demo mode)
    N->>DB: store alert
  end
  API-->>UI: JSON result
  UI-->>Senior: verdict band, meter, reasons, what to do
```

## 3. Decision logic

```mermaid
flowchart TD
  T[Message text] --> W{Sentence is a fraud warning?<br/>"never share your OTP"}
  W -- yes --> RM[Remove it before rule matching]
  W -- no --> K[Keep]
  RM --> R
  K --> R[Rule signals: OTP, urgency, threat, KYC,<br/>authority, secrecy, fee, prize, UPI, returns,<br/>remote access, task job, safe account, family emergency]
  T --> M[ML probability]
  T --> E[Extract links, phones, UPI IDs]
  E --> L[URL heuristics + community reports]
  L --> R
  R --> C[noisy-OR of rule weights = rule score]
  M --> F["risk = 1-(1-0.9*ml)(1-0.9*rule)"]
  C --> F
  F --> CR{critical signal?}
  CR -- yes --> FL[risk = max(risk, 0.80)]
  CR -- no --> TH
  FL --> TH{risk}
  TH -- ">= 0.65" --> D[Dangerous + alert family]
  TH -- "0.35 - 0.65" --> Q[Doubtful]
  TH -- "< 0.35" --> OK[Looks safe]
```

## 4. Database (ER diagram)

```mermaid
erDiagram
  PROFILES ||--o{ CHECKS : makes
  PROFILES ||--o{ ALERTS : receives
  CHECKS   ||--o| ALERTS : triggers
  PROFILES {
    int id PK
    text name
    text lang
    text guardian_name
    text guardian_email
    text guardian_phone
    text token UK "private, used by the senior's device"
    text pair_code UK "shared with family, read-only access"
    text created_at
  }
  CHECKS {
    int id PK
    int profile_id FK
    text created_at
    text kind "message | lookup"
    text excerpt "masked and truncated"
    real risk
    text level "safe | doubtful | scam"
    text category
    text reasons "JSON list of reason ids"
    int alerted
  }
  ALERTS {
    int id PK
    int profile_id FK
    int check_id FK
    text created_at
    text channel "email | sms | log"
    text status "sent | failed | logged"
    text message
  }
  REPORTS {
    int id PK
    text kind "phone | upi | url"
    text value "normalised"
    int count
    text first_at
    text last_at
  }
```

`REPORTS` is global (community-wide) and not tied to a profile.

## 5. Design decisions worth defending in the viva

| Decision | Reason |
|---|---|
| Rules **and** ML | Rules explain and catch brand-new patterns; ML generalises over wording. Either alone is weaker. |
| Template-disjoint test split | A random split would put near-copies of each template in both train and test and inflate scores. |
| Mask volatile tokens before TF-IDF | The model should learn *patterns* ("asks for OTP"), not specific amounts or phone numbers. |
| Strip fraud-warning sentences before rules | Genuine bank texts say "never share your OTP"; naive keyword matching would flag them. |
| Alert only on *Dangerous* | Too many alerts make family ignore them. |
| Store masked excerpts only | Messages can hold OTPs and account numbers; the dashboard needs context, not secrets. |
| SQLite + Flask | Zero setup for a demo. The schema ports to PostgreSQL unchanged. |
| Verdict uses icon shape + words + colour | About 1 in 12 men are colour-blind and many seniors have low vision. |
