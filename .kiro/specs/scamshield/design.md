# Design — ScamShield

## Architecture

```
┌─────────────────────────┐        ┌──────────────────────────┐
│  web/  (App 1)          │        │  api/  (App 2)           │
│  Static HTML/CSS/JS     │        │  FastAPI                 │
│  On-device rule engine  │        │  /api/analyze            │
│  No network, no storage │        │  Same rule set in Python │
└───────────┬─────────────┘        └────────────┬─────────────┘
            │                                   │
            └─────────── shared pattern spec ───┘
                     (weights, regexes, copy)

Production path:
  input → OCR (PaddleOCR) → PII masking → retrieval (ChromaDB)
        → LLM reasoning (GPT-4o, JSON schema) → verdict + evidence
```

## Detection model

Each rule has:
- `id`, `name` — stable identifiers used by both apps.
- `weight` — base contribution to the risk score (0–100).
- `patterns` — regex list covering English and Chinese phrasings.
- `explanation` — plain-language description of the trick.
- `actions` — ordered next steps.

Score = sum of matched rule weights (extra hits capped at +8 per rule) + 16 for suspicious TLD/shortener links + 10 for urgency language, capped at 100.

Thresholds: `>= 55` High, `>= 25` Medium, else Low.

## Safety and trust

- **Explain, don't just flag.** Every verdict cites the exact phrases that triggered it.
- **False positives matter.** A low-confidence result must say so and defer to a human.
- **No dark patterns.** No "upgrade to see result", no fear-based copy.
- **Privacy by default.** Demo runs fully client-side; production masks PII before upload and never stores raw images.

## Failure modes

| Failure | Behavior |
|---|---|
| Empty input | Inline validation, no analysis |
| Unknown pattern | "No known pattern" + verify-through-official-channel guidance |
| Conflicting patterns | Show the highest-weight pattern first, list others below |
| API unavailable | Web demo still works (rule engine is local) |

## Future work

- WeChat Mini Program for zero-install access.
- Family circle notifications for high-risk messages.
- Community-reported pattern intake with moderation.
- LLM explanation layer with retrieval-augmented evidence and evaluation set.
