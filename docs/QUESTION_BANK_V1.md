# Supplied BrainQuest 11+ question bank v1

The uploaded `BrainQuest_11Plus_Question_Bank_v1.zip` replaces the old deterministic sample generator as the canonical source for the website. The original release (including PostgreSQL seed SQL, Python generator/validator, JSON, passages, mock templates, checksums, research and validation report) is preserved in `content/brainquest/`.

## Reproducible build

```sh
(cd content/brainquest && sha256sum -c SHA256SUMS.txt && python3 tools/validate.py)
python3 scripts/import-bank-v1.py
npm test
npm run build
```

The original release checksums were verified and its independent Python validator rerun. All 3,000 questions remain draft; 2,100 rule-verified answer keys and 900 need semantic review. No production approvals. The Python adapter additionally uses strict XML element/attribute allowlists for every bundled SVG, and the browser renders the diagrams as inert image elements. It preserves canonical IDs, question text, all five option positions and correct indices, passages, explanation, version, provenance and checks.

The mock order and subject distribution are taken directly from the supplied templates. All fifteen mocks contain exactly 100 unique questions; none of the 1,500 mock IDs occur in the 1,500 additional practice IDs. Every mock has the specified 20 English/30 VR/25 Maths/25 NVR split, 100 answering minutes + 10 instructions + an optional 10-minute rest. The preview uses an opt-in adult-supervised gate; this is not authenticated parental control. Local review acceptance or rejection and reviewer nickname/time are exported separately, not promoted to production approval. The site remains owner-private. Old browser-local progress is kept under its existing keys, and the new bank starts separate metrics. A previous preview progress export is available from parent preferences when old data exists.

## Database foundation

The mapped `data/question-bank-v1.json` is a draft-only payload for the API's admin import endpoint; it adds mock day, section and positional allocation. Use EITHER this app-specific JSON importer OR the original SQL seed via a separately reviewed migration, not both. Original SQL uses the isolated brainquest_seed schema, not the app EF Core schema. The .NET source now accepts four or five answer options, checks diagrams against a restrictive SVG allowlist, records answer-check and review metadata separately, and selects approved reserved questions in their canonical order, excluding reserved IDs from ordinary practice. This backend foundation has not been compiled or exercised in the current environment, and the preview is browser-local. Before a public release, test the SQL/import transaction in PostgreSQL, apply migrations, perform a real content review, secure parent/child/admin credentials, test timing and access control, ensure question answers are delivered only after submission via server endpoints and validate the production review workflow.
