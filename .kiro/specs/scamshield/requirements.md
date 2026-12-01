# Requirements — ScamShield

## Goal

Give non-technical family members (especially people 55+) a trustworthy second opinion on suspicious messages, in under 30 seconds, without jargon.

## User stories

### US-1 — Paste and analyze
**As** an older adult who received a suspicious message,
**I want** to paste it and get a clear risk verdict,
**so that** I know whether to act.

Acceptance criteria:
- WHEN the user pastes text and taps Analyze, THEN a risk level (High / Medium / Low) appears within 1 second in the demo build.
- WHEN a scam pattern matches, THEN the report names the pattern and explains it in plain language.
- WHEN the message contains risky links or urgency language, THEN those phrases are highlighted as evidence.

### US-2 — Know what to do
**As** a worried recipient,
**I want** one concrete next step,
**so that** I don't freeze or make the wrong move.

Acceptance criteria:
- WHEN the risk level is High, THEN the report lists at least three concrete actions (do not transfer, verify via official channel, call 96110).
- WHEN the user is unsure, THEN a fallback "ask a human / call the hotline" path is always visible.

### US-3 — Decide as a family
**As** an adult child,
**I want** a shareable summary of the analysis,
**so that** I can weigh in before money moves.

Acceptance criteria:
- WHEN analysis completes, THEN a one-paragraph family summary can be copied with one tap.
- WHEN the summary is shared, THEN it contains the risk level, pattern, evidence, and next step.

### US-4 — Privacy
**As** a user,
**I want** my message not to be stored,
**so that** my personal data stays mine.

Acceptance criteria:
- WHEN the demo analyzes a message, THEN no network request is made and nothing is persisted.
- WHEN the production build uploads screenshots, THEN phone numbers, ID numbers, and card numbers are masked client-side first.

## Non-goals (prototype)

- Real-time monitoring of incoming SMS.
- Legal or financial advice.
- Multi-language UI beyond English + Chinese pattern matching.
