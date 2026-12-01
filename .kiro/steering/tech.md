---
inclusion: fileMatch
fileMatchPattern: "**/*.{py,html,js,json,md}"
---

# Tech steering — ScamShield

## Stack

- `web/` — dependency-free HTML/CSS/JS. No build step. Must run offline from `file://`.
- `api/` — Python 3.11+, FastAPI, Pydantic v2. Keep the service importable without network access.
- Detection rules are **data**, not code: each rule has `id`, `name`, `weight`, `patterns`, `explanation`, `actions`.

## Rule invariants

- Risk score is clamped to **0–100**.
- Thresholds are fixed: `>= 55` high, `>= 25` medium, otherwise low.
- Every high-risk verdict must include at least one concrete action.
- Every evidence string must be an actual substring of the user input (no paraphrasing).
- Patterns must cover both English and Chinese phrasings where the scam exists in both languages.

## Code conventions

- Python: type hints on public functions; no bare `except`.
- JS: ES5-compatible syntax for maximum browser support; no external dependencies.
- Never log raw user messages. Mask PII before persistence or network calls.
- New rules require: a property test in `api/tests/`, a sample message in the web demo, and an entry in `.kiro/specs/scamshield/design.md`.

## Testing

- `python -m pytest -q api/tests` must stay green.
- Property-based tests (Hypothesis) guard score bounds, level consistency, and evidence integrity.
