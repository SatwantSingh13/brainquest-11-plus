"""Build trusted, restricted frontend review data from the supplied canonical release."""
import json,csv,re,hashlib
from pathlib import Path
from collections import Counter
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]
source=root/'content/brainquest/data'
out=root/'data'
def read(n):return json.loads((source/n).read_text(encoding='utf-8'))
def dump(n,v):(out/n).write_text(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
Q=read('questions.json'); P=read('reading_passages.json'); M=read('exam_templates.json'); practice=read('practice_question_ids.json'); summary=read('validation_summary.json')
P={p['id']:p for p in P}
with (source/'validation_report.csv').open(newline='',encoding='utf-8') as f: checks={r['question_id']:r for r in csv.DictReader(f)}
subjects={'ENG':'English','VR':'Verbal Reasoning','MAT':'Mathematics','NVR':'Non-verbal Reasoning'}
tags={'svg','g','rect','circle','path','text'}
num={'x','y','width','height','cx','cy','r','rx','stroke-width','font-size'}
def safe_svg(s):
 if s is None:return None
 assert isinstance(s,str) and len(s)<40000 and not re.search(r'<!|<\?|&|https?://(?!www\.w3\.org/2000/svg")',s,re.I)
 rootel=ET.fromstring(s); ns='{http://www.w3.org/2000/svg}'
 assert rootel.tag==ns+'svg'
 for el in rootel.iter():
  assert el.tag.startswith(ns) and el.tag[len(ns):] in tags
  for k,v in el.attrib.items():
   if k in num: assert re.fullmatch(r'-?[0-9]+(?:\.[0-9]+)?',v)
   elif k in ('fill','stroke'): assert re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?',v)
   elif k=='viewBox': assert re.fullmatch(r'[0-9. -]+',v)
   elif k=='transform': assert re.fullmatch(r'(?:translate|scale|rotate)\([-0-9. ,]+\)(?:\s+(?:translate|scale|rotate)\([-0-9. ,]+\))*',v)
   elif k=='d': assert re.fullmatch(r'[MmLlHhVvCcSsQqTtAaZz0-9., -]+',v)
   elif k=='role': assert v=='img'
   elif k=='text-anchor': assert v in ('start','middle','end')
   else: raise ValueError('Unexpected SVG attribute: '+k)
  assert el.text is None or not re.search(r'[<>]',el.text)
 return s
assert len(Q)==3000 and len(P)==50 and len(M)==15 and len(practice)==1500
records=[]
for q in Q:
 assert q['validation_status']=='draft' and q['review_status']=='pending'
 assert len(q['options'])==len(set(q['options']))==5 and q['options'][q['correct_option_index']]==q['answer']
 p=P.get(q['reading_passage_id'])
 assert q['reading_passage_id'] is None or p
 rec=dict(id=q['id'],subject=subjects[q['subject_code']],topic=q['topic'],subtopic=q['subtopic'],difficulty=q['difficulty'].capitalize(),type='multiple-choice',question=q['question'],options=q['options'],correct=q['correct_option_index'],explanation=q['explanation'],hint=q['topic'],expectedSeconds=q['expected_time_seconds'],passage=p['text'] if p else None,passageId=p['id'] if p else None,passageTitle=p['title'] if p else None,diagram=safe_svg(q['diagram_svg']),optionDiagrams=[safe_svg(s) for s in q['option_diagrams_svg']] if q['option_diagrams_svg'] else None,source=q['source_id'],licence=q['license_status'],validation='draft',approvalScope='No production approval; adult-supervised preview only',reviewStatus=q['review_status'],answerCheck=checks[q['id']]['answer_check'],version=q['content_version'])
 records.append(rec)
idmap={q['id']:q for q in records}
assert len(idmap)==3000
assert Counter(q['subject'] for q in records)==dict.fromkeys(subjects.values(),750)
plan=[]
for m in M:
 assert m['status']=='draft'
 assert [len(s['question_ids']) for s in m['sections']]==[20,30,25,25]
 assert [s['duration_seconds'] for s in m['sections']]==[1200,1800,1800,1200]
 for sec in m['sections']:assert all(idmap[x]['subject']==subjects[sec['subject_code']] for x in sec['question_ids'])
 plan.append([s['question_ids'] for s in m['sections']])
reserved=[id for d in plan for sec in d for id in sec]
assert len(reserved)==len(set(reserved))==1500 and len(set(practice))==1500 and set(reserved).isdisjoint(practice) and set(reserved)|set(practice)==set(idmap)
allocations={id:(day,sec,order) for day,dayplan in enumerate(plan,1) for sec,section in enumerate(dayplan) for order,id in enumerate(section)}
for q in records:
    slot=allocations.get(q['id'])
    q.update(reservedDay=slot[0] if slot else None,reservedSection=slot[1] if slot else None,reservedOrder=slot[2] if slot else None)
dump('question-bank-v1.json',records)
dump('mock-plan-v1.json',plan)
dump('practice-ids-v1.json',practice)
dump('bank-validation-v1.json',summary)
print('Imported 3000 draft items; 1500 reserved and 1500 practice; 4500 safe SVGs; all source IDs preserved.')
