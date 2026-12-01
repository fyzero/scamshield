# ScamShield

![ScamShield hero](web/hero.png)

**AI anti-fraud sentinel for families.** Paste a suspicious message and get a plain-language explanation of the trick, the exact phrases that gave it away, and one clear next step — so parents and grandparents never have to decide alone.

## Live demo

After enabling GitHub Pages (Settings → Pages → Branch: `gh-pages` / root):

```
https://fyzero.github.io/scamshield/
```

The demo is a self-contained static page — no API key, no backend, works offline.

## Repository layout

```
.
├── .kiro/                  # Kiro specs: requirements, design, tasks
├── web/                    # App 1 — static demo (HTML/CSS/JS, on-device rule engine)
├── api/                    # App 2 — FastAPI service with the same detection rules
├── LICENSE                 # MIT
└── README.md
```

Two separate apps: `web` (client) and `api` (server).

## Run the demo locally

```bash
open web/index.html          # macOS
start web/index.html         # Windows
```

Or serve it:

```bash
python -m http.server 8080 --directory web
```

## Run the API

```bash
cd api
pip install -r requirements.txt
uvicorn main:app --reload --port 8080
```

```bash
curl -X POST http://127.0.0.1:8080/api/analyze \
  -H "Content-Type: application/json" \
  -d "{\"text\":\"URGENT: your account will be frozen, verify at http://secure-verify.xyz\"}"
```

## How it works

1. **Input** — paste text (the full product also accepts chat screenshots via OCR).
2. **Detection** — weighted scam-pattern rules (fake investment, phishing, prize scam, authority impersonation, romance, task scam) plus link and urgency signals.
3. **Explanation** — risk level, the pattern behind the message, highlighted evidence, and recommended actions.
4. **Family summary** — one copyable paragraph an adult child can review before any money moves.

## Built with Kiro

This project is developed spec-first with Kiro:

- **Specs** — `.kiro/specs/scamshield/` holds `requirements.md` (user stories + acceptance criteria), `design.md` (architecture, detection model, failure modes), and `tasks.md` (implementation checklist).
- **Steering** — `.kiro/steering/product.md` and `tech.md` keep every agent response inside the product rules (plain language, no fear-mongering, score bounds, bilingual patterns).
- **Agent hooks** — `.kiro/hooks/quality-gates.json` runs the API test suite on Python saves and asks the agent to review UI copy for jargon on page saves.
- **Custom agent** — `.kiro/agents/scam-pattern-reviewer.json` red-teams new scam patterns for false positives and rewrites explanations at a 6th-grade reading level.
- **MCP** — `.kiro/settings/mcp.json` connects Playwright so the demo can be exercised in a real browser during development.
- **Property-based tests** — `api/tests/test_rules_properties.py` uses Hypothesis to prove score bounds, level consistency, action coverage, and evidence integrity.

The prototype ships a transparent rule engine so it runs anywhere with zero setup. The production path adds LLM reasoning with cited evidence and a continuously updated scam-pattern knowledge base (see `.kiro/specs/scamshield/design.md`).

## License

MIT — see [LICENSE](LICENSE).
