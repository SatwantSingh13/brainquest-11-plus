#!/usr/bin/env python3
"""Produce a PostgreSQL standalone seed transaction from the validated JSON package."""
import json,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'data'
def j(n):return json.loads((D/n).read_text())
def literal(obj):
    s=json.dumps(obj,ensure_ascii=False,separators=(',',':'))
    assert '$bqseed$' not in s
    return '$bqseed$'+s+'$bqseed$::jsonb'
q=j('questions.json')
with (D/'validation_report.csv').open() as f: checks={r['question_id']:r['answer_check'] for r in csv.DictReader(f)}
for x in q:x['automatic_answer_check']=checks[x['id']]
sql="""-- BrainQuest 11+ draft content bank, version 1.
-- Requires PostgreSQL 14+; creates NEW isolated schema. No production application tables touched.
-- Run with psql -v ON_ERROR_STOP=1 -f question_bank.sql
BEGIN;
CREATE SCHEMA brainquest_seed;
SET LOCAL search_path = brainquest_seed, public;
CREATE TABLE subjects (
 code text PRIMARY KEY, name text NOT NULL
);
INSERT INTO subjects VALUES ('MAT','Mathematics'),('ENG','English'),('VR','Verbal Reasoning'),('NVR','Non-verbal and Spatial Reasoning');
CREATE TABLE sources (
 id text PRIMARY KEY, source_type text NOT NULL, description text NOT NULL, license_status text NOT NULL
);
INSERT INTO sources VALUES ('BQ-ORIGINAL-2026','original','Original generated and authored practice items; no official question copying','original_generated_not_third_party');
CREATE TABLE topics (
 subject_code text REFERENCES subjects(code), topic text, subtopic text,
 PRIMARY KEY(subject_code,topic,subtopic)
);
CREATE TABLE reading_passages (
 id text PRIMARY KEY, title text NOT NULL, passage_text text NOT NULL,
 word_count integer NOT NULL CHECK(word_count>0), review_status text NOT NULL CHECK(review_status IN ('pending','approved','rejected')), payload jsonb NOT NULL
);
CREATE TABLE questions (
 id text PRIMARY KEY, subject_code text NOT NULL REFERENCES subjects(code),
 topic text NOT NULL, subtopic text NOT NULL, difficulty text NOT NULL CHECK(difficulty IN ('easy','medium','hard')),
 question_type text NOT NULL, question_text text NOT NULL, answer text NOT NULL,
 correct_option_index integer NOT NULL CHECK(correct_option_index BETWEEN 0 AND 4),
 explanation text NOT NULL, expected_time_seconds integer NOT NULL CHECK(expected_time_seconds>0),
 reading_passage_id text REFERENCES reading_passages(id), diagram_svg text,
 source_id text NOT NULL REFERENCES sources(id), content_version integer NOT NULL CHECK(content_version>0),
 validation_status text NOT NULL CHECK(validation_status IN ('draft','approved','rejected')),
 review_status text NOT NULL CHECK(review_status IN ('pending','approved','rejected')),
 automatic_answer_check text NOT NULL CHECK(automatic_answer_check IN ('rule_verified','human_review_required')),
 payload jsonb NOT NULL, FOREIGN KEY(subject_code,topic,subtopic) REFERENCES topics(subject_code,topic,subtopic)
);
CREATE TABLE question_options (
 question_id text REFERENCES questions(id), option_index integer CHECK(option_index BETWEEN 0 AND 4),
 option_text text NOT NULL, diagram_svg text, PRIMARY KEY(question_id,option_index), UNIQUE(question_id,option_text)
);
CREATE TABLE mock_exams (
 id text PRIMARY KEY, day integer UNIQUE NOT NULL CHECK(day BETWEEN 1 AND 15), title text NOT NULL,
 status text NOT NULL CHECK(status IN ('draft','approved','rejected')), instructions_seconds_per_paper integer NOT NULL,
 break_seconds integer NOT NULL, payload jsonb NOT NULL
);
CREATE TABLE mock_sections (
 mock_id text REFERENCES mock_exams(id), section_index integer CHECK(section_index BETWEEN 1 AND 4),
 paper integer NOT NULL CHECK(paper IN (1,2)), subject_code text REFERENCES subjects(code),
 duration_seconds integer NOT NULL CHECK(duration_seconds>0), PRIMARY KEY(mock_id,section_index)
);
CREATE TABLE mock_questions (
 mock_id text, section_index integer, position integer CHECK(position>0),
 question_id text NOT NULL UNIQUE REFERENCES questions(id),
 PRIMARY KEY(mock_id,section_index,position), FOREIGN KEY(mock_id,section_index) REFERENCES mock_sections(mock_id,section_index)
);
CREATE TABLE practice_questions (question_id text PRIMARY KEY REFERENCES questions(id));
CREATE INDEX questions_filter_idx ON questions(subject_code,topic,subtopic,difficulty,validation_status);
CREATE INDEX questions_passage_idx ON questions(reading_passage_id);
"""
sql+="CREATE TEMP TABLE bq_q ON COMMIT DROP AS SELECT v AS x FROM jsonb_array_elements("+literal(q)+") AS j(v);\n"
sql+="CREATE TEMP TABLE bq_p ON COMMIT DROP AS SELECT v AS x FROM jsonb_array_elements("+literal(j('reading_passages.json'))+") AS j(v);\n"
sql+="CREATE TEMP TABLE bq_m ON COMMIT DROP AS SELECT v AS x FROM jsonb_array_elements("+literal(j('exam_templates.json'))+") AS j(v);\n"
sql+="""
INSERT INTO topics SELECT DISTINCT x->>'subject_code',x->>'topic',x->>'subtopic' FROM bq_q;
INSERT INTO reading_passages SELECT x->>'id',x->>'title',x->>'text',(x->>'word_count')::integer,x->>'review_status',x FROM bq_p;
INSERT INTO questions SELECT x->>'id',x->>'subject_code',x->>'topic',x->>'subtopic',x->>'difficulty',x->>'question_type',x->>'question',x->>'answer',
 (x->>'correct_option_index')::integer,x->>'explanation',(x->>'expected_time_seconds')::integer,x->>'reading_passage_id',x->>'diagram_svg',
 x->>'source_id',(x->>'content_version')::integer,x->>'validation_status',x->>'review_status',x->>'automatic_answer_check',x FROM bq_q;
INSERT INTO question_options
 SELECT x->>'id',(o.ordinality-1)::integer,o.value #>> '{}',x->'option_diagrams_svg'->>((o.ordinality-1)::integer)
 FROM bq_q CROSS JOIN LATERAL jsonb_array_elements(x->'options') WITH ORDINALITY AS o(value,ordinality);
INSERT INTO mock_exams SELECT x->>'id',(x->>'day')::integer,x->>'title',x->>'status',(x->>'instructions_seconds_per_paper')::integer,(x->>'break_seconds')::integer,x FROM bq_m;
INSERT INTO mock_sections
 SELECT x->>'id',s.ordinality::integer,(s.value->>'paper')::integer,s.value->>'subject_code',(s.value->>'duration_seconds')::integer
 FROM bq_m CROSS JOIN LATERAL jsonb_array_elements(x->'sections') WITH ORDINALITY AS s(value,ordinality);
INSERT INTO mock_questions
 SELECT x->>'id',s.ordinality::integer,q.ordinality::integer,q.value #>> '{}'
 FROM bq_m CROSS JOIN LATERAL jsonb_array_elements(x->'sections') WITH ORDINALITY AS s(value,ordinality)
 CROSS JOIN LATERAL jsonb_array_elements(s.value->'question_ids') WITH ORDINALITY AS q(value,ordinality);
INSERT INTO practice_questions SELECT id FROM questions WHERE NOT EXISTS(SELECT 1 FROM mock_questions WHERE question_id=id);
DO $verify$
BEGIN
 IF (SELECT count(*) FROM questions) <> 3000 OR (SELECT count(*) FROM question_options) <> 15000
 OR (SELECT count(*) FROM reading_passages) <> 50 OR (SELECT count(*) FROM mock_exams) <> 15
 OR (SELECT count(*) FROM mock_questions) <> 1500 OR (SELECT count(*) FROM practice_questions) <> 1500
 THEN RAISE EXCEPTION 'Seed count check failed'; END IF;
 IF EXISTS(SELECT 1 FROM questions q LEFT JOIN question_options o ON q.id=o.question_id AND q.correct_option_index=o.option_index WHERE o.option_text IS DISTINCT FROM q.answer)
 THEN RAISE EXCEPTION 'Answer key mismatch'; END IF;
 IF EXISTS(SELECT 1 FROM mock_questions m JOIN mock_sections s USING(mock_id,section_index) JOIN questions q ON q.id=m.question_id WHERE s.subject_code<>q.subject_code)
 THEN RAISE EXCEPTION 'Mock subject mismatch'; END IF;
 IF EXISTS(SELECT 1 FROM practice_questions JOIN mock_questions USING(question_id))
 THEN RAISE EXCEPTION 'Practice and mocks overlap'; END IF;
END;
$verify$;
COMMIT;
"""
(ROOT/'question_bank.sql').write_text(sql,encoding='utf8')
print('SQL generated:',len(sql.encode()),'bytes')
