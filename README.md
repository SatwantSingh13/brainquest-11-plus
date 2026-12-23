# BrainQuest 11+ — imported question bank v1

**Current release:** The supplied 3,000-item BrainQuest question bank, 50 passages, 750 visual reasoning items and 15 exact mock allocations are now the canonical website content. See [integration and QA](docs/QUESTION_BANK_V1.md). All records remain draft: 2,100 rule-verified, 900 semantic-review required; zero production-approved. The site is for adult-supervised testing only.
A colourful, original West Midlands-style practice application for ages 9–11. The **hosted private preview is client-only**. It is not a production launch and must not be used to store sensitive child information or as an official exam paper. No analytics are fabricated: preview results derive from completed browser-local sessions.

## Run the React preview
Requirements: Node 22+ and npm. From the repository root:
```sh
npm ci
npm test
npm run dev
npm run build
```
Open the development URL from Vite. On the hosted preview, use the navigation to switch between child, parent and admin previews; these are presentation views, NOT authenticated roles. An active session and local progress survive reload. Mock answers are hidden by the UI until submission, but client source necessarily contains answer keys; strict exams require the API.

## Supplied v1 question bank
```sh
(cd content/brainquest && python3 tools/validate.py)
python3 scripts/import-bank-v1.py
npm test
```
The uploaded release is preserved under content/brainquest. The adapter creates the exact mapped candidate records, passage links, mock and practice allocations; all items remain draft. The supplied validation is rule/structural rather than independent educator approval. Use **Enable supervised preview** to test with an adult, and Question admin to inspect or make local review decisions. Browser metrics use a separate storage namespace from the old bank; the previous preview progress export remains available in parent preferences.

## ASP.NET Core/PostgreSQL foundation
The backend targets .NET 10 and PostgreSQL via EF Core and Identity. This task environment has neither the .NET SDK nor Docker, so backend compile/runtime, migrations, and xUnit tests are **unverified**. The React preview is intentionally not wired to these endpoints. Backend implementation is a starting point, not security-certified or production-ready.

Local developer setup after installing .NET 10 SDK and Docker:
```sh
cp .env.example .env
# Edit .env with a unique password.
docker compose up --build
# http://localhost:8080 (frontend preview; /api/health proxies to the API).
dotnet test backend/BrainQuest.Tests
```
Compose uses `EnsureCreated` for a fresh disposable development database only. For durable deployment first generate an EF Core initial migration with dotnet-ef 10, inspect it, replace the EnsureCreated flag with a controlled migration step, then verify schema and rollback on a staging database. Do not apply migrations to any database created using EnsureCreated without a proper migration/baseline plan. See docs/DEPLOYMENT.md.

## Deliverables and status
- React/TypeScript/Vite, Tailwind CSS, Framer Motion and Recharts: built and tested.
- SVG diagrams and original Questy owl mascot.
- Local nickname, adult-supervised topic/subject/mixed/adaptive/revision practice, 15 daily 100-question mocks, individual section clocks, flagging/navigation, recovery, reasons/explanations, real local reward credits/redemptions, achievements, parent analytics, CSV reports and local draft import/approval.
- Starter ASP.NET API design: Identity, parent-owned child records, draft/approve import, timed sessions, server-side answer keys, credit uniqueness and redemption transactions, report retrieval.
- EF schema model + ER diagram, import contract, API outline, Docker Compose, Nginx, Node tests, Playwright and xUnit test sources.
- Not complete: full production authentication integration, distinct restricted child role/session, production admin provisioning, secure browser-to-backend integration, persistent audited reward earning events, validated migrations, strict cross-section background auto-submission, independently reviewed content and realistic calibrated difficulty, fully verified historical format archive, KaTeX rendering integration, comprehensive security/accessibility/E2E tests and UK privacy compliance assessment. See docs/ROADMAP.md.

## Automated checks
```sh
npm test
npm run build
npx playwright install chromium
npx playwright test
```
Node core tests/build passed during implementation. Browser QA manually verified dashboard, correct-answer feedback, practice results, timed mock, section timer and saved selection after reload. Playwright test source supplied; the full automated browser suite and .NET tests have not been run. Review logs and rerun all tests before deployment.
