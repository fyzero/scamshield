# Tasks — ScamShield

## Done (prototype)

- [x] Define scam-pattern rule schema (weight, regex, explanation, actions)
- [x] Build static demo UI with large-type, mobile-first layout
- [x] Implement on-device rule engine with evidence highlighting
- [x] Add sample messages for investment / bank / prize / legitimate cases
- [x] Add copyable family summary
- [x] Implement matching FastAPI `/api/analyze` endpoint
- [x] Write Kiro specs (requirements, design, tasks)
- [x] Add MIT license and repository README

## Next

- [ ] Add screenshot upload + PaddleOCR pipeline
- [ ] Add PII masking before any network call
- [ ] Replace rule engine with LLM + retrieval, keeping rule engine as fallback
- [ ] Build evaluation set of 200 real messages; track precision/recall
- [ ] Add Chinese UI copy and voice input (Web Speech API)
- [ ] Ship WeChat Mini Program wrapper
- [ ] Add family circle sharing (server-side, opt-in)
- [ ] Deploy API behind rate limiting and request logging with PII redaction
