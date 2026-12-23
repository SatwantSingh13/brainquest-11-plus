# BrainQuest 11+ — original question bank v1
Prepared 22 December 2026 for Codex integration. **Draft educational content**, not official past papers.

## Contents
- 3,000 multiple-choice items (750 each MAT, ENG, VR, NVR); 5 options, zero-based answer key, explanation, subject/topic/subtopic, suggested time and provisional difficulty.
- 50 original short reading passages (300 linked retrieval/purpose questions).
- 750 NVR items, each with a stem SVG and five option SVGs, 4,500 SVG documents embedded in JSON.
- 15 draft non-overlapping 100-question mock templates; 1,500 reserved questions and 1,500 separate practice questions.
- PostgreSQL seed SQL (standalone isolated schema), per-subject and combined JSON, validation CSV and JSON, topic counts, historical research and source register, deterministic generation and QA scripts.

## Quick start
Extract this ZIP into your Codex project. From the brainquest directory:
```sh
python3 tools/validate.py
# Optional regeneration (deterministic; overwrites data exports):
python3 tools/generate.py
python3 tools/validate.py
python3 tools/export_sql.py
# Test the seed against a NEW disposable PostgreSQL database:
psql -v ON_ERROR_STOP=1 -d brainquest_dev -f question_bank.sql
```
Python 3.10+ standard library. PostgreSQL 14+ recommended. SQL creates schema brainquest_seed and intentionally fails if it already exists. Don't run repeatedly against an existing schema. Import from it into the application's own EF Core schema, or import JSON directly. Do not execute both JSON and SQL imports into the same app tables. PostgreSQL was not installed in the generation environment, so the seed transaction has not been executed against a real database.

## Important quality gate
All 3,000 records have validation_status=draft and review_status=pending. The validation report distinguishes 2,100 rule-verified answers and 900 semantic-review-required answers. Rule-verified does **not** mean educator approved. Review all questions and passage suitability before child-facing publication. Review explanations, plausible distractors, wording, diagram legibility, timing and subject/difficulty alignment. Never bulk-approve solely on the automated report. Practice templates also remain draft, and should become available only when their complete question set has been approved.

English passages are short, generated from 50 distinct authored scenarios; they are not full-length literary extracts and mainly assess retrieval and basic inference. Some generated questions share structural templates, especially visual and mathematical items; exact item duplication checks passed, not a psychometric near-duplicate or semantic-similarity audit. Difficulty tags vary by family and parameter selection or are provisional labels; they have not been calibrated on children. No claim of comprehensive 11+ topic typology or exact difficulty. Year-specific research gaps are documented.

## Integration contract
- Canonical combined source: data/questions.json, or import the four per-subject files (not both). IDs are stable for this generated release; do not reuse IDs for revised content without versioning. reading_passage_id refers to data/reading_passages.json.
- options is ordered; correct_option_index (0–4) selects the correct option. The answer field must match that string; option_diagrams_svg aligns exactly with options. If shuffling at runtime, permute all option properties together, store the permutation per attempt, and score against stored option identity.
- SVG markup is restricted to shapes and text in this generation; still sanitise on upload/render, prohibit scripts/navigation/external URLs. Give diagrams accessible text alternatives, option labels, keyboard focus. SVGs and their options are not separate files.
- For child-facing API never send answer, correct_option_index, explanation, rule parameters, validation metadata, or other answers before submission in mock mode. Option label text is a description, not a key.
- The source_id BQ-ORIGINAL-2026 identifies original generation, not a historical exam. Research sources are format references only.
- Join data/validation_report.csv by question_id for automated check results; SQL includes this status in automatic_answer_check.
- Use exam_templates.json to build a mock: ordered section question IDs, server-authoritative deadlines, instructions and break. All 15 mocks have 100 answering minutes plus 10 instructions minutes, plus optional 10 break minutes. Group six questions for each shared reading passage; keep linked passage visible.
- Use practice_question_ids.json as initial adaptive pool. Select by subject/topic/subtopic/difficulty, and exclude reserved mock questions until their mock is completed. Ensure only approved content is served.
- Reward eligibility should count first correct eligible attempts once per child and question/version, with four credits converting to one reward minute, remainder carried forward. Parent manages redemptions; do not tie normal breaks to earned rewards.
- Track first-attempt accuracy, attempted/assigned completion, time taken, skips, timeouts and improvement by subject/topic. Suggested practice accuracy bands <65%, 65–79%, >=80%; fewer than ten attempts = insufficient data.
- The weighted practice percentage is 0.5 × combined English/VR accuracy over assigned questions + 0.25 × maths score + 0.25 × NVR score. Do not call this an official age-standardised score or admissions prediction.

## Validation
Run tools/validate.py after any generation/import changes. Reports include exact item duplicates, answer indexes, independent maths/letter/visual checks, SVG parse and semantic checks, mock allocation and topic counts. It deliberately fails on non-draft status for this release snapshot. A production import validator must separately support reviewed content and recorded reviewer identity. See research/format_research.md and research/sources.csv.
