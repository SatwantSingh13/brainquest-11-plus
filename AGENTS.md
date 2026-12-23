# BrainQuest project instructions
- Source of truth: README.md, docs/ROADMAP.md, the user's BrainQuest 11+ brief.
- Preserve React TypeScript / Vite and ASP.NET Core / PostgreSQL architecture. Hosted preview is explicitly local-browser data only; do not claim it is production backend.
- Protect children: parent-managed aliases, data minimisation, no advertising, public leaderboards, profiling, or penalising missed days. Do not deploy public authentication until formal security and privacy review.
- All questions must be original or lawfully licensed and provenance recorded. Treat generated questions as drafts until independent review. Do not claim historical exam provenance. Validate answers, diagrams, option permutation and content similarity. Only approved items in production sessions.
- Reward one minute per four distinct eligible correct answers, carrying credits forward. Do not penalise incorrect answers, do not reward repeated correct IDs, and require idempotent server transactions for production.
- Enforce parent ownership and roles on every API route, keep exam keys server-side, use server-authoritative deadlines and durable section locks.
- Preserve the 20/30/25/25 question practice template, configurable timings, 15 days of 100 distinct mock items; practice score not official standardised score.
- Run npm test and npm run build per frontend change, then Playwright on Chromium and mobile. Run dotnet build/test and migration verification in an environment with .NET SDK and Postgres before claiming backend readiness. Record failures/limitations truthfully.

- The supplied content/brainquest release is canonical. Re-run its Python validator and scripts/import-bank-v1.py on content changes; preserve draft/verification status and exact mock/practice allocations. No bulk approval. Audience remains private.
