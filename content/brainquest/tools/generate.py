#!/usr/bin/env python3
"""Deterministic original BrainQuest content generator. Python 3.10+, standard library."""
import random, json, math, string, csv
from pathlib import Path
from fractions import Fraction
from collections import Counter, defaultdict, deque
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'; DATA.mkdir(exist_ok=True)
R=random.Random(11062026)
Q=[]; P=[]; seen=set()
SUB={'MAT':'Mathematics','ENG':'English','VR':'Verbal Reasoning','NVR':'Non-verbal and Spatial Reasoning'}
def dump(name,obj):
    (DATA/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def fmt(v): return str(v)
def tier(i): return ['easy','medium','medium','hard'][i%4]
def number_opts(a, alternatives=()):
    a=Fraction(a); values=[a]
    for x in list(alternatives)+[a+1,a-1,a+2,a+3,a+5,a+10,a*2]:
        x=Fraction(x)
        if x>=0 and x not in values: values.append(x)
        if len(values)==5: break
    return [fmt(x) for x in values]
def add(code,topic,sub,diff,stem,ans,opts,ex,seconds,rule=None,params=None,passage=None,diagram=None,option_diagrams=None):
    opts=list(map(str,opts)); ans=str(ans)
    assert len(opts)==5 and len(set(opts))==5 and ans in opts,(stem,opts,ans)
    ident=f'{code}-{sum(x["subject_code"]==code for x in Q)+1:04d}'
    # shuffle paired option diagrams together
    ix=list(range(5)); R.shuffle(ix)
    record=dict(id=ident,subject_code=code,subject=SUB[code],topic=topic,subtopic=sub,difficulty=diff,
        question_type='visual_multiple_choice' if diagram else 'multiple_choice',question=stem,
        options=[opts[j] for j in ix],correct_option_index=ix.index(opts.index(ans)),answer=ans,explanation=ex,
        expected_time_seconds=seconds,reading_passage_id=passage,diagram_svg=diagram,
        option_diagrams_svg=[option_diagrams[j] for j in ix] if option_diagrams else None,
        source_type='original',source_id='BQ-ORIGINAL-2026',license_status='original_generated_not_third_party',content_version=1,
        validation_status='draft',verification_method='deterministic_rule' if rule else 'human_semantic_review_required',
        review_status='pending',verification_rule=rule,verification_parameters=params or {})
    key=(code,stem,passage,diagram,tuple(sorted(opts)) if stem=='Select the correctly spelt word.' else None)
    if key in seen: return False
    seen.add(key); Q.append(record);return True
def family(n, fn):
    count=0; tries=0
    while count<n:
        tries+=1
        if tries>10000: raise RuntimeError(fn)
        if fn(count):count+=1
def mathgen(k,i):
    d=tier(i); m={'easy':1,'medium':2,'hard':3}[d]
    a=R.randint(12,40*m); b=R.randint(3,14*m); c=R.randint(2,12*m)
    if k==0:
        s=f'Calculate {a} + {b} × {c}.'; v=a+b*c; ex=f'Multiply first: {b} × {c} = {b*c}. Add {a} to get {v}.'; t='Arithmetic'; rule='order'; p=[a,b,c]
    elif k==1:
        s=f'A school buys {a} boxes of pencils with {b} pencils in each. It gives away {c} pencils. How many remain?'; v=a*b-c; ex=f'{a} × {b} = {a*b}; subtract {c} to get {v}.';t='Arithmetic';rule='product_minus';p=[a,b,c]
    elif k==2:
        den=R.choice([4,5,6,8,10,12]); x=R.randint(1,den-1); y=R.randint(1,den-1); s=f'Calculate {x}/{den} + {y}/{den}. Give your answer in simplest form.';v=Fraction(x+y,den);ex=f'Add the numerators: ({x}+{y})/{den} = {v} in simplest form.';t='Fractions';rule='fraction_add';p=[x,y,den]
    elif k==3:
        den=R.choice([2,3,4,5,6,8,10,12]); x=R.randint(1,den-1); total=den*a;s=f'What is {x}/{den} of {total}?';v=x*a;ex=f'Divide {total} by {den} to get {a}, then multiply by {x} to get {v}.';t='Fractions';rule='fraction_of';p=[x,den,total]
    elif k==4:
        x=R.choice([5,10,15,20,25,30,35,40,45,60,75,80]);total=20*a;s=f'What is {x}% of {total}?';v=Fraction(x*total,100);ex=f'{x}/100 × {total} = {v}.';t='Percentages';rule='percent';p=[x,total]
    elif k==5:
        x=R.randint(1,8);y=R.randint(1,9); total=(x+y)*a;s=f'Red and blue counters are in the ratio {x}:{y}. There are {total} counters altogether. How many are red?';v=x*a;ex=f'{x}+{y}={x+y} parts. Each part is {total} ÷ {x+y} = {a}. Red has {x} parts: {v}.';t='Ratio';rule='ratio';p=[x,y,total]
    elif k==6:
        x=R.randint(2,12); n=a*x+b;s=f'Solve {x}n + {b} = {n}.';v=a;ex=f'Subtract {b}: {n-b}. Divide by {x}: n = {a}.';t='Algebra';rule='linear';p=[x,b,n]
    elif k==7:
        s=f'A rectangle is {a} cm long and {b} cm wide. What is its perimeter in cm?';v=2*(a+b);ex=f'Add all four sides: 2 × ({a}+{b}) = {v} cm.';t='Geometry';rule='perimeter';p=[a,b]
    elif k==8:
        s=f'A rectangular garden measures {a} m by {b} m. What is its area in square metres?';v=a*b;ex=f'Area = length × width = {a} × {b} = {v} m².';t='Geometry';rule='area';p=[a,b]
    elif k==9:
        s=f'A jug contains {a} litres and {b*10} millilitres of water. How many millilitres is that altogether?';v=1000*a+b*10;ex=f'{a} L = {1000*a} ml. Add {b*10} ml = {v} ml.';t='Measurement';rule='volume';p=[a,b*10]
    elif k==10:
        h=R.randint(7,17); minute=R.randrange(0,60,5); elapsed=a+b;s=f'A journey begins at {h:02d}:{minute:02d} and lasts {elapsed} minutes. At what time does it finish (24-hour clock)?';v=h*60+minute+elapsed
        op=[v,v+5,v-5,v+10,v-10]; f=lambda z:f'{z//60:02d}:{z%60:02d}'
        return add('MAT','Time','Elapsed time',d,s,f(v),list(map(f,op)),f'Add {elapsed} minutes to {h:02d}:{minute:02d}; the finish time is {f(v)}.',60,'clock',[h,minute,elapsed])
    elif k==11:
        price=R.randrange(15,100,5); total=price*b; payment=((total+99)//100+1)*100;s=f'{b} notebooks cost {price}p each. You pay {payment}p. How much change do you receive, in pence?';v=payment-total;ex=f'{b} × {price}p = {total}p. Change = {payment} − {total} = {v}p.';t='Money';rule='change';p=[b,price,payment]
    elif k==12:
        values=[a,b,c,a+b+c];s=f'Four teams score {", ".join(map(str,values))} points. What is their total score?';v=sum(values);ex=f'Add the four scores: {" + ".join(map(str,values))} = {v}.';t='Data interpretation';rule='sum';p=values
    elif k==13:
        x=R.randint(15,75);y=R.randint(20,85);s=f'Two angles of a triangle are {x}° and {y}°. Find the third angle in degrees.';v=180-x-y;ex=f'Triangle angles total 180°. Subtract {x} and {y}: {v}°.';t='Geometry';rule='angle';p=[x,y]
    else:
        x=R.randint(10,80); y=R.randint(10,80); z=R.randint(10,80);s=f'Three readings are {x}, {y} and {z}. A fourth is {x+y+z}. What is the range of the four readings?';v=max(x+y+z,x,y,z)-min(x,y,z);ex=f'Range = largest minus smallest: {x+y+z} − {min(x,y,z)} = {v}.';t='Data interpretation';rule='range';p=[x,y,z,x+y+z]
    return add('MAT',t,rule.replace('_',' ').title(),d,s,v,number_opts(v,[v+b,v-b,v*2,v/2]),ex,40+10*m,rule,p)
for k in range(15):family(50,lambda i,k=k:mathgen(k,i))

# original English passages and lexical material in curated source file
from language_content import make_english, make_verbal
make_english(add,family,R,tier,P)
make_verbal(add,family,R,tier)

# Visual diagrams: state = shape, fill, rotation, marker position, count.
# Marker uses a fixed compass position; rotations only used with asymmetric arrow.
SHAPES=['circle','square','triangle','diamond','arrow','pentagon']
FILLS=['white','black','grey']
def glyph(st,x,y,scale=1):
    shape,fill,rot,mark,count=st
    color={'white':'#ffffff','black':'#202938','grey':'#a6adb7'}[fill]
    body={'circle':'<circle cx="0" cy="0" r="15"/>','square':'<rect x="-14" y="-14" width="28" height="28"/>','triangle':'<path d="M0 -17 L17 14 L-17 14 Z"/>','diamond':'<path d="M0 -18 L18 0 L0 18 L-18 0 Z"/>','arrow':'<path d="M0 -19 L15 -3 L6 -3 L6 15 L-6 15 L-6 -3 L-15 -3 Z"/>','pentagon':'<path d="M0 -18 L17 -5 L10 15 L-10 15 L-17 -5 Z"/>'}[shape]
    parts=[]
    for j in range(count):
        offset=(j-(count-1)/2)*20
        parts.append(f'<g transform="translate({offset} 0) scale({0.48 if count>1 else 1}) rotate({rot})" fill="{color}" stroke="#202938" stroke-width="2.2">{body}</g>')
    if mark>=0:
        mx,my=[(0,-25),(22,0),(0,25),(-22,0)][mark]
        parts.append(f'<circle cx="{mx}" cy="{my}" r="3.5" fill="#202938"/>')
    return f'<g transform="translate({x} {y}) scale({scale})">{"".join(parts)}</g>'
def svg(states, matrix=False):
    w=200 if matrix else len(states)*100
    parts=[]
    for i,st in enumerate(states):
        x=(i%2 if matrix else i)*100+50
        y=(i//2)*82 if matrix else 0
        parts.append(f'<rect x="{x-47}" y="{y+3}" width="94" height="76" rx="5" fill="#fff" stroke="#818b9b"/>')
        parts.append(glyph(st,x,y+41) if st else f'<text x="{x}" y="{y+51}" font-size="28" text-anchor="middle" fill="#202938">?</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {164 if matrix else 82}" role="img">{"".join(parts)}</svg>'
def state(shape,fill='white',rot=0,mark=-1,count=1):return (shape,fill,rot,mark,count)
def mutate(st,idx,val): a=list(st);a[idx]=val;return tuple(a)
def visual(k,i):
    d=tier(i); a=R.choice(SHAPES); b=R.choice([z for z in SHAPES if z!=a]); fill=R.choice(FILLS); m=R.randrange(4); r=R.choice([0,90,180,270]); n=R.randint(1,4)
    base=state(a,fill,0,m,n)
    if k==0:
        st=[state('arrow',fill,(r+j*90)%360,m,n) for j in range(5)]; idx=2; expl='The arrows turn 90° clockwise at each step.';topic='Rotations';stem='Which tile comes next?'
    elif k==1:
        st=[state(a,fill,0,(m+j)%4,n) for j in range(5)];idx=3;expl='The marker moves one position clockwise each time.';topic='Position sequences';stem='Which tile comes next?'
    elif k==2:
        st=[state(a,FILLS[(FILLS.index(fill)+j)%3],0,m,n) for j in range(5)];idx=1;expl='The fill cycles through white, black and grey, then repeats.';topic='Shading patterns';stem='Which tile comes next?'
    elif k==3:
        st=[state(a if j%2==0 else b,fill,0,m,n) for j in range(5)];idx=0;expl='The two shapes alternate.';topic='Shape patterns';stem='Which tile comes next?'
    elif k==4:
        st=[state(a,fill,0,m,(n-1+j)%4+1) for j in range(5)];idx=4;expl='The number of shapes increases by one, returning to one after four.';topic='Counting patterns';stem='Which tile comes next?'
    elif k==5:
        st=[state(a if j%2==0 else b,FILLS[(FILLS.index(fill)+j)%3],0,m,n) for j in range(5)];idx=0;expl='Shapes alternate and shading cycles through three fills independently.';topic='Combined patterns';stem='Which tile comes next?'
    elif k==6:
        st=[state('arrow',fill,(r-j*90)%360,(m+j)%4,n) for j in range(5)];idx=2;expl='The arrows turn anticlockwise while the marker moves clockwise.';topic='Combined rotations';stem='Which tile comes next?'
    elif k==7:
        st=[state(a,fill,0,m,n),state(a,fill,0,(-m)%4,n),state(b,fill,0,(m+1)%4,n),state(b,fill,0,(-(m+1))%4,n)];idx=3;expl='Reflect the marker across the vertical centre line: left and right swap, top and bottom stay fixed.';topic='Reflections';stem='The first tile becomes the second by reflection in a vertical mirror. Apply the same rule to the third tile.'
    elif k==8:
        st=[state(a,fill,0,m,n),state(a,fill,0,m,n%4+1),state(b,fill,0,m,(n+1)%4+1),state(b,fill,0,m,(n+2)%4+1)];idx=4;expl='Increase the number of shapes by one, cycling from four back to one.';topic='Visual matrices';stem='Complete the bottom-right tile. Apply the same counting change across both rows.'
    else:
        st=[state(a if j%2==0 else b,fill,0,(m+j)%4,(n+j-1)%4+1) for j in range(5)];idx=3;expl='The shape alternates, the dot moves clockwise and the count increases cyclically.';topic='Multiple attributes';stem='Which tile comes next?'
    ans=st[-1]; choices=[ans]
    # plausible alternatives: change one feature, no visually equivalent rotations for symmetric shapes
    fields=[(0,SHAPES),(1,FILLS),(3,range(4)),(4,range(1,5))]
    if ans[0]=='arrow':fields.append((2,[0,90,180,270]))
    possible=[mutate(ans,j,v) for j,vals in fields for v in vals if v!=ans[j] and not (j==0 and ans[2]!=0 and v!='arrow')]
    R.shuffle(possible)
    for alt in possible:
        if alt not in choices:choices.append(alt)
        if len(choices)==5:break
    labels=[f'{z[4]} {z[1]} {z[0]}'+('s' if z[4]!=1 else '')+(f', angle {z[2]}°' if z[0]=='arrow' else '')+f', dot {["top","right","bottom","left"][z[3]]}' for z in choices]
    return add('NVR',topic,topic,d,stem,labels[0],labels,expl,40+(i%4)*5,'visual_rule',{'family':k,'states':[list(s) for s in st[:-1]],'options':dict(zip(labels,map(list,choices)))},diagram=svg(st[:-1]+[None],matrix=k==8),option_diagrams=[svg([s]) for s in choices])
for k in range(10):family(75,lambda i,k=k:visual(k,i))
assert Counter(q['subject_code'] for q in Q)=={'MAT':750,'ENG':750,'VR':750,'NVR':750},Counter(q['subject_code'] for q in Q)
for code,name in [('MAT','mathematics'),('ENG','english'),('VR','verbal_reasoning'),('NVR','non_verbal_reasoning')]:
    dump(name+'.json',[q for q in Q if q['subject_code']==code])
dump('reading_passages.json',P);dump('questions.json',Q)
# Mock allocation round-robins per topic; comprehension passages stay together.
groups=defaultdict(list)
for q in Q:
    if q['reading_passage_id']:groups[q['reading_passage_id']].append(q)
pids=list(groups);R.shuffle(pids)
def pool(code):
    by=defaultdict(list)
    for q in Q:
        if q['subject_code']==code and not q['reading_passage_id']:by[q['subtopic']].append(q)
    for a in by.values():R.shuffle(a)
    queues=[deque(a) for a in by.values()]
    out=[]
    while any(queues):
        for a in queues:
            if a:out.append(a.popleft())
    return deque(out)
pools={c:pool(c) for c in SUB}
mocks=[]
for day in range(1,16):
    eng=[q for p in pids[2*(day-1):2*day] for q in groups[p]]+[pools['ENG'].popleft() for _ in range(8)]
    def section(code,qs,mins,paper):
        return dict(subject_code=code,paper=paper,duration_seconds=mins*60,question_ids=[q['id'] for q in qs])
    sections=[section('ENG',eng,20,1),section('VR',[pools['VR'].popleft() for _ in range(30)],30,1),section('MAT',[pools['MAT'].popleft() for _ in range(25)],30,2),section('NVR',[pools['NVR'].popleft() for _ in range(25)],20,2)]
    mocks.append(dict(id=f'BQ-MOCK-{day:02}',day=day,title=f'Day {day} — '+('Baseline' if day==1 else 'Final assessment' if day==15 else 'Practice mock'),status='draft',format='Original West Midlands-inspired practice; not official',instructions_seconds_per_paper=300,break_seconds=600,sections=sections))
dump('exam_templates.json',mocks)
reserved={x for m in mocks for s in m['sections'] for x in s['question_ids']}
dump('practice_question_ids.json',[q['id'] for q in Q if q['id'] not in reserved])
print('Generated',len(Q),'questions;',len(P),'passages;',len(mocks),'mocks;',len(reserved),'reserved; practice',len(Q)-len(reserved))
