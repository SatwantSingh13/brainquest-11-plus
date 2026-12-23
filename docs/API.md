# Draft REST API contract
Use same-origin HTTPS behind Nginx in production. ASP.NET Core Identity endpoint mapping is under /api/auth. All /api routes except /api/health and Identity public routes require authentication. No correct key may be sent in an active mock. Use client requests with an authorized bearer token from Identity (review token lifetime/session handling before deployment).

| Method | Path | Payload / behaviour |
|---|---|---|
| GET | /api/health | Service check |
| POST | /api/auth/register | Identity register |
| POST | /api/auth/login | Identity login |
| GET | /api/children | List owned profiles |
| POST | /api/children | ChildInput: nickname, startDate, extraMinutes, dailyRedemptionLimit |
| PUT/DELETE | /api/children/{childId} | Update / delete owned profile |
| GET | /api/children/{childId}/wallet | Earned, spent, available, carry credits |
| POST | /api/children/{childId}/wallet/redeem | Unique UUID id, positive minutes; atomic balance check |
| POST | /api/children/{childId}/sessions | mode: practice/mock; subject, topic, length; day 1–15 for mock |
| GET | /api/children/{childId}/sessions/{sessionId} | Recover and enforce deadline; current section only |
| PUT | /api/children/{childId}/sessions/{sessionId}/answer | itemId, nullable answer 0–3, flagged, seconds |
| POST | /api/children/{childId}/sessions/{sessionId}/submit | Close current section |
| GET | /api/children/{childId}/sessions/{sessionId}/results | Only after completed session |
| GET | /api/children/{childId}/report | Completed answer records |
| GET | /api/admin/questions | Administrator only; skip/take |
| POST | /api/admin/questions/import | Administrator only; array, imports to draft |
| PUT | /api/admin/questions/{id}/status/{status} | Administrator only; draft, approved, rejected |

Current API is unverified foundation. In production proper OpenAPI generation, admin bootstrapping outside public registration, separate parent/child capabilities, server timings for all response measures, versioned template/plan endpoints, replay-safe section transition requests, concurrency and account GDPR deletion/export need completion. Do not expose implementation on a public Internet host yet.
