#!/usr/bin/env python3
"""Independent answer checks and structural QA. Does not certify educational quality."""
import json,csv,hashlib,re
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data'
def load(n):return json.loads((D/n).read_text())
Q=load('questions.json'); P=load('reading_passages.json'); M=load('exam_templates.json')
alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def shift(w,n):return ''.join(chr(65+(ord(c)-65+n)%26) for c in w)
def verify(q):
    p=q['verification_parameters']; r=q['verification_rule']; a=q['answer']
    if r is None:return 'human_review_required'
    if r=='visual_rule':
        k=p['family']; ss=p['states']; last=ss[-1].copy(); first=ss[0]
        if k==0:last[2]=(last[2]+90)%360
        elif k==1:last[3]=(last[3]+1)%4
        elif k==2:last[1]={'white':'black','black':'grey','grey':'white'}[last[1]]
        elif k==3:last[0]=ss[-2][0]
        elif k==4:last[4]=last[4]%4+1
        elif k==5:last[0]=ss[-2][0];last[1]={'white':'black','black':'grey','grey':'white'}[last[1]]
        elif k==6:last[2]=(last[2]-90)%360;last[3]=(last[3]+1)%4
        elif k==7:last[3]=(-last[3])%4
        elif k==8:last[4]=last[4]%4+1
        elif k==9:last[0]=ss[-2][0];last[3]=(last[3]+1)%4;last[4]=last[4]%4+1
        assert sum(v==last for v in p['options'].values())==1,q['id']
        assert p['options'][a]==last,(q['id'],last,p['options'][a])
        # Check actual diagram markup for each state against semantic shape/count/fill/rotation/marker.
        # Element counts and coordinates are independent of generator code.
        ns='{http://www.w3.org/2000/svg}'
        def check_g(g,st):
            sh,fi,ro,ma,ct=st
            children=g.findall(ns+'g');assert len(children)==ct
            expected_fill={'white':'#ffffff','black':'#202938','grey':'#a6adb7'}[fi]
            for el in children:
                assert el.attrib['fill']==expected_fill and f'rotate({ro})' in el.attrib['transform']
                shape=list(el)[0]; tag=shape.tag.removeprefix(ns)
                if sh=='circle':assert tag=='circle' and shape.attrib['r']=='15'
                elif sh=='square':assert tag=='rect'
                else:
                    assert tag=='path'
                    assert shape.attrib['d'].startswith({'triangle':'M0 -17 L17','diamond':'M0 -18 L18','arrow':'M0 -19 L15','pentagon':'M0 -18 L17'}[sh])
            dot=g.find(ns+'circle'); xy=[(0,-25),(22,0),(0,25),(-22,0)][ma]
            assert (int(dot.attrib['cx']),int(dot.attrib['cy']))==xy
        gs=ET.fromstring(q['diagram_svg']).findall(ns+'g')
        assert len(gs)==len(ss)
        for g,st in zip(gs,ss):check_g(g,st)
        for label,svg in zip(q['options'],q['option_diagrams_svg']):
            check_g(ET.fromstring(svg).find(ns+'g'),p['options'][label])
        return 'rule_verified'
    mathrules={
        'order':lambda p:p[0]+p[1]*p[2],
        'product_minus':lambda p:p[0]*p[1]-p[2],
        'fraction_add':lambda p:F(p[0],p[2])+F(p[1],p[2]),
        'fraction_of':lambda p:F(p[0],p[1])*p[2],
        'percent':lambda p:F(p[0],100)*p[1],
        'ratio':lambda p:F(p[0],p[0]+p[1])*p[2],
        'linear':lambda p:F(p[2]-p[1],p[0]),
        'perimeter':lambda p:sum(p)*2,
        'area':lambda p:p[0]*p[1],
        'volume':lambda p:p[0]*1000+p[1],
        'change':lambda p:p[2]-p[0]*p[1],
        'sum':lambda p:sum(p),
        'angle':lambda p:180-sum(p),
        'range':lambda p:max(p)-min(p)}
    if r in mathrules:
        v=mathrules[r](p);assert F(a)==v,(q['id'],a,v)
        assert sum(F(o)==v for o in q['options'])==1,q['id']
    elif r=='clock':
        v=p[0]*60+p[1]+p[2];h,m=divmod(v,60);assert a==f'{h:02}:{m:02}'
    else:
        v={'shift':lambda:shift(p[0],p[1]),'letter_seq':lambda:alphabet[(p[0]+4*p[1])%26],
           'pair_seq':lambda:alphabet[(p[0]+4*p[2])%26]+alphabet[(p[1]-4*p[2])%26],
           'reverse':lambda:p[0][::-1],'sort_letters':lambda:''.join(sorted(p[0])),
           'letter_sum':lambda:str(sum(ord(c)-64 for c in p[0])),
           'extract':lambda:p[0][p[1]:p[1]+2],'middle_word':lambda:sorted(p)[2],
           'mirror':lambda:''.join(chr(155-ord(c)) for c in p[0])}[r]()
        assert a==v,(q['id'],a,v)
    return 'rule_verified'
ids={q['id']:q for q in Q}; ps={p['id']:p for p in P}
assert len(ids)==len(Q)==3000 and len(ps)==len(P)==50
assert Counter(q['subject_code'] for q in Q)==dict.fromkeys(['MAT','ENG','VR','NVR'],750)
assert all(len(p['text'].split())==p['word_count'] for p in P)
seen=set(); status=Counter(); details=[]; difficulty=defaultdict(Counter); topics=Counter()
safe_tags={'svg','g','rect','circle','path','text'}
def safe_svg(s):
    el=ET.fromstring(s)
    assert el.tag.endswith('}svg')
    for child in el.iter():
        assert child.tag.split('}')[-1] in safe_tags
        assert not any(k.lower().startswith('on') or 'href' in k.lower() for k in child.attrib)
        assert all('url(' not in v.lower() for v in child.attrib.values())
for q in Q:
    assert q['question'] and q['explanation'] and q['expected_time_seconds']>0
    assert len(q['options'])==len(set(q['options']))==5 and 0<=q['correct_option_index']<5
    assert q['options'][q['correct_option_index']]==q['answer']
    assert q['validation_status']=='draft' and q['review_status']=='pending'
    assert q['source_type']=='original'
    key=(q['subject_code'],q['question'],q['reading_passage_id'],q['diagram_svg'],tuple(sorted(q['options'])) if q['question']=='Select the correctly spelt word.' else None)
    assert key not in seen,q['id'];seen.add(key)
    if q['reading_passage_id']:assert q['reading_passage_id'] in ps
    if q['subject_code']=='NVR':
        assert q['diagram_svg'] and len(q['option_diagrams_svg'])==5 and len(set(q['option_diagrams_svg']))==5
        for diagram in [q['diagram_svg']]+q['option_diagrams_svg']:safe_svg(diagram)
    else:assert not q['diagram_svg']
    result=verify(q);status[(q['subject_code'],result)]+=1
    difficulty[q['subject_code']][q['difficulty']]+=1;topics[(q['subject_code'],q['topic'],q['subtopic'])]+=1
    details.append([q['id'],q['subject_code'],q['topic'],q['subtopic'],q['difficulty'],'pass',result,'pending','draft'])
reserved=set();mock_rows=[]
for day,m in enumerate(M,1):
    assert day==m['day'] and m['status']=='draft'
    assert [s['subject_code'] for s in m['sections']]==['ENG','VR','MAT','NVR']
    assert [len(s['question_ids']) for s in m['sections']]==[20,30,25,25]
    assert [s['duration_seconds'] for s in m['sections']]==[1200,1800,1800,1200]
    for sec in m['sections']:
        qs=sec['question_ids'];assert not reserved.intersection(qs) and len(qs)==len(set(qs))
        assert all(ids[x]['subject_code']==sec['subject_code'] for x in qs)
        if sec['subject_code']=='ENG':
            g=Counter(ids[x]['reading_passage_id'] for x in qs if ids[x]['reading_passage_id'])
            assert len(g)==2 and set(g.values())=={6}
        reserved.update(qs)
    mock_rows.append([m['id'],day,100,len(set(x for s in m['sections'] for x in s['question_ids'])),100,110,120,'pass'])
assert len(M)==15 and len(reserved)==1500
practice=load('practice_question_ids.json');assert len(practice)==1500 and len(set(practice))==1500 and set(practice)==set(ids)-reserved
for code,f in [('MAT','mathematics'),('ENG','english'),('VR','verbal_reasoning'),('NVR','non_verbal_reasoning')]:
    assert load(f+'.json')==[q for q in Q if q['subject_code']==code]
def write_csv(name,header,rows):
    with (D/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
write_csv('validation_report.csv',['question_id','subject','topic','subtopic','difficulty','structural_result','answer_check','human_review','publication_status'],details)
write_csv('mock_validation.csv',['mock_id','day','questions','unique_questions','answering_minutes','including_instructions_minutes','including_break_minutes','allocation_result'],mock_rows)
write_csv('topic_counts.csv',['subject','topic','subtopic','count'],[(*k,v) for k,v in sorted(topics.items())])
report={'questions':len(Q),'passages':len(P),'structural_checks_passed':len(Q),'rule_verified':sum(v for (c,s),v in status.items() if s=='rule_verified'),'semantic_review_required':sum(v for (c,s),v in status.items() if s=='human_review_required'),'publication_approved':0,'subjects':{c:{'difficulty':dict(difficulty[c]),'answer_checks':{s:v for (c2,s),v in status.items() if c2==c}} for c in difficulty},'mocks':len(M),'reserved_unique_questions':len(reserved),'separate_practice_questions':len(practice),'svg_documents_checked':4500,'exact_item_duplicates':0,'notes':['All questions draft; pedagogical review pending.','Rule verification checks answers and SVG semantics, not empirical difficulty or equivalence to official tests.','Template variants and similar skills are intentional. No claim of near-duplicate elimination or independent educator review.','PostgreSQL execution not tested in this environment.']}
(D/'validation_summary.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
