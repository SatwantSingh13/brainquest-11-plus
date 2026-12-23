# Architecture and ER diagram

## Decisions
- Hosted preview: React, Vite, Tailwind, Framer Motion, Recharts. LocalStorage is the preview persistence adapter (not the production database), and timestamps use browser time. The SPA has clear development-preview labels.
- Production foundation: ASP.NET Core Identity with EF Core PostgreSQL, separate API; Nginx reverse proxy, Docker Compose. Auth endpoints use Identity user management; protected API requires authentication and child ownership. Dedicated restricted child role, account verification, admin provisioning and anti-CSRF decisions are future integration work.
- Store shuffled option order and correct index on server session item. Return only the current section and never include key during exam. Practice feedback after a submitted answer, results after final completion.
- A distinct credit key (childId,questionId) prevents rewards on repeat correct questions. Parent redemption has a client idempotency ID and serializable transaction. Production needs concurrency retries, immutable versioned question snapshots and transactional earning-ledger entries. Logs must not include answers or personal data.
- Question content lifecycle: candidate generator -> structural checks -> draft -> independent content review -> approved or rejected. SVG must be sanitised; current API rejects imported raw SVG until a safe allowlist sanitizer is added.
- Preview plan reserves 1,500 distinct question IDs/content fingerprints across 15 × 100 mock questions. Production plan needs a versioned allocation table to freeze day selections regardless of bank updates, reserve unseen additional questions, stratify difficulty, and check near-duplicate semantic content.

```mermaid
erDiagram
 ASPNET_USERS ||--o{ CHILD_PROFILE : owns
 CHILD_PROFILE ||--o{ SESSION : attempts
 SESSION ||--|{ SESSION_ITEM : includes
 QUESTION ||--o{ SESSION_ITEM : referenced_by
 CHILD_PROFILE ||--o{ CREDIT : earns
 QUESTION ||--o{ CREDIT : earned_once
 CHILD_PROFILE ||--o{ REWARD_TRANSACTION : records
 ASPNET_USERS ||--o{ AUDIT_EVENT : acts
 EXAM_TEMPLATE {
 uuid id PK
 string name
 json configuration
 int version
 }
 CHILD_PROFILE {
 uuid id PK
 string parent_id FK
 string nickname
 date start_date
 int extra_minutes
 int daily_redemption_limit
 }
 QUESTION {
 string id PK
 string subject
 string topic
 string subtopic
 string difficulty
 string validation
 int version
 string source
 string licence
 }
 SESSION {
 uuid id PK
 uuid child_id FK
 int section
 int day
 datetime deadline
 datetime finished_at
 }
 SESSION_ITEM {
 uuid id PK
 uuid session_id FK
 string question_id FK
 int correct_index
 int answer
 bool closed
 bool flagged
 }
 CREDIT {
 uuid child_id PK
 string question_id PK
 uuid session_id
 }
 REWARD_TRANSACTION {
 uuid id PK
 uuid child_id FK
 int minutes
 string kind
 }
 AUDIT_EVENT {
 long id PK
 string user_id
 string action
 string resource
 }
```

## Current local preview vs foundation
Local preview is browser-scoped and one nickname; admin and parent screens are role previews. No data sync across devices. Backend has isolated API implementation, not connected, not compiled/tested here. A full production app cannot be hosted as ASP.NET Core on the static preview host. Deploy on a server that runs .NET/PostgreSQL after staged integration.
