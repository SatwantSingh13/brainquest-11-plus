# Staged delivery / outstanding work
## Stage 1 — delivered and tested in preview
1. React foundation plus colourful interactive responsive dashboard, original owl mascot, working navigation.
2. Deterministic 3,000 candidate question generator, structural validation, draft JSON export, 15 days of exact-content distinct mock allocations. Human review and semantic near-duplicate detection pending.
3. Local practice feedback, 10/20/30/50 selection, subject/topical/difficulty filters, adaptive weighting, incorrect answer review, 100-question mocks, section countdown and local recovery, flag and submit.
4. Browser-local rewards and calculated analytics, parent preview, admin import, deletion/export.
5. Backend domain model and API starter, Compose/Nginx, ER diagram, schema/test sources.
## Stage 2 — required before secure production
- Install .NET 10 SDK; restore, build and run xUnit; generate/verify EF migrations; test against PostgreSQL.
- Add validated registration/login UX, email verification, role seeding, separate child restricted authorization credentials, parent profile switching; integrate React query/state adapter with server API. Remove client question bank from strict-exam bundles.
- Freeze versioned questions and mock allocations server side; build full server exam state machine with separate timed instructions, interrupt/reconnect and persisted background expiry, time allowances, distributed locking and replay-proof answer/submission endpoint. Never leak key pre-submission.
- Harden rewards with serialized idempotency, explicit earning/redemption ledger and concurrency retries; test repeated/cross-device requests.
- Implement admin full question CRUD and template management, safe SVG sanitizer, JSON/CSV import mapping, actual content approval workflow and audit export.
- Expand/curate candidate coverage across all subject curricula, diversify difficulty, independently verify English/reasoning and NVR answers, eliminate semantic near-duplicates, add rich comprehension passages and KaTeX notation. Reserve unique 1500 approved items for mocks, 1500 *other* distinct approved items for practice.
- Complete topic/subtopic detailed mastery, spaced revision, date scheduling/rest adjustments, KPI reporting and exports using server data; test data correctness.
- Security review (authorisation, child access, rates, malicious imports, account removal, privacy/data processing), a DPIA/ICO Children's Code assessment with responsible staff, accessibility review including screen reader, reduced motion and touch.
- Run Playwright (including full timer/refresh, reward, adaptive, imports and mobile); xUnit + integration tests (auth, timer, ledger, concurrency, API, database), release only after passing.
