# Codex instructions — import BrainQuest 11+ content

Use the supplied v1 ZIP as the content source for the BrainQuest app. Do not invent a fake question bank or call an LLM live to make questions.
1. Inspect README.md, research/format_research.md, data/validation_summary.json and question payloads.
2. Run python3 tools/validate.py. Use either questions.json OR per-subject exports. Import passage records before questions and question records before mocks.
3. Map subject, topic, subtopic, difficulty, ID, options/zero-based index, explanation, time, SVG and provenance to EF Core tables. Record question version and review status. Persist automatic checks separately from reviewer approval.
4. Test question_bank.sql on a disposable PostgreSQL database with psql ON_ERROR_STOP; alternatively build transactional JSON importer with unique IDs. Check 3000/50/15000/15/1500 counts. Test rollback and duplicate import, read-only review workbench, option rendering, answer permutation and section timings. Do not overwrite approved content.
5. Implement admin quality review: filter by subject/topic or check status, render passage and full diagrams, inspect answer and explanation, approve/reject/edit with reviewer and timestamp. Keep unapproved templates unavailable to children. Allow parent-supervised preview to inspect drafts.
6. Use data/exam_templates.json to configure 15 daily mocks, and separate practice IDs for topic/subject/mixed/adaptive selection. Ensure no pre-exam exposure to reserved items; after a mock is completed allow review of that mock.
7. Implement reward wallet and KPI logic as described in README. Display provisional difficulty and practice scores; no age-standardised score claim.
8. Run end-to-end tests using an isolated test child, including disabled drafts, passage grouping, strict server-side timer, no answer leaks, reward idempotency and access control. Document remaining human content-review requirements.
