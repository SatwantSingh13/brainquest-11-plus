// Supplied BrainQuest 11+ question bank v1, adapted without changing answers or allocations.
import records from '../data/question-bank-v1.json' with {type:'json'};
import mockPlan from '../data/mock-plan-v1.json' with {type:'json'};
import practiceIds from '../data/practice-ids-v1.json' with {type:'json'};
import summary from '../data/bank-validation-v1.json' with {type:'json'};
export const SUBJECTS=['English','Verbal Reasoning','Mathematics','Non-verbal Reasoning'];
export const SECTIONS=[{subject:SUBJECTS[0],count:20,minutes:20,paper:1},{subject:SUBJECTS[1],count:30,minutes:30,paper:1},{subject:SUBJECTS[2],count:25,minutes:30,paper:2},{subject:SUBJECTS[3],count:25,minutes:20,paper:2}];
export const validationSummary=summary;
export function shuffle(items,seed=123456){let a=[...items],s=(seed>>>0)||1;for(let i=a.length-1;i>0;i--){s=(Math.imul(1664525,s)+1013904223)>>>0;let j=s%(i+1);[a[i],a[j]]=[a[j],a[i]]}return a}
export const bank=records.map(q=>({...q,validation:String(q.validation),passage:q.passage||undefined,passageId:q.passageId||undefined,passageTitle:q.passageTitle||undefined,diagram:q.diagram||undefined,optionDiagrams:q.optionDiagrams||undefined}));
export function validate(q){return Boolean(typeof q?.id==='string' && SUBJECTS.includes(q.subject)&&['Easy','Medium','Hard'].includes(q.difficulty)&&typeof q.question==='string'&&q.question.trim()&&Array.isArray(q.options)&&[4,5].includes(q.options.length)&&new Set(q.options).size===q.options.length&&q.options.every(x=>typeof x==='string'&&x.trim())&&Number.isInteger(q.correct)&&q.correct>=0&&q.correct<q.options.length&&typeof q.explanation==='string'&&q.explanation.trim()&&typeof q.topic==='string'&&q.topic.trim()&&typeof q.subtopic==='string'&&(!q.optionDiagrams||Array.isArray(q.optionDiagrams)&&q.optionDiagrams.length===q.options.length)&&!/script|onload|javascript:|foreignObject/i.test((q.diagram||'')+(q.optionDiagrams||[]).join('')))}
export const previewBank=bank.filter(validate);
export function fingerprint(q){return JSON.stringify([q.question,q.passageId||'',q.diagram||'',q.optionDiagrams?.slice().sort()||[],q.options.slice().sort()])}
export const plan=mockPlan;
export const reserved=new Set(plan.flat(2));
export const practiceBank=practiceIds.map(id=>previewBank.find(q=>q.id===id)).filter(Boolean);
export function groupPassages(items){let seen=new Set();return items.flatMap(q=>{if(!q.passageId)return [q];if(seen.has(q.passageId))return [];seen.add(q.passageId);return items.filter(x=>x.passageId===q.passageId)})}
export function canPreview(status,decision,supervised){return supervised&&decision!=='rejected'&&(status==='draft'||status==='approved')}
export function mastery(attempts,topic){let first=new Map();for(const a of attempts)if(!first.has(a.id))first.set(a.id,a);const list=[...first.values()].filter(a=>!topic||a.topic===topic).slice(-50), n=list.length, accuracy=n?Math.round(list.filter(x=>x.correct).length/n*100):0;return {n,accuracy,status:n<10?'Insufficient evidence':accuracy<65?'Needs practice':accuracy<80?'Developing':'Strong'}}
export function adaptive(pool,attempts,length,seed=Date.now()){let seen=new Set(attempts.map(a=>a.id));let weak=[],dev=[],strong=[],unknown=[];for(const q of pool){let s=mastery(attempts,q.topic).status;(s==='Needs practice'?weak:s==='Developing'?dev:s==='Strong'?strong:unknown).push(q)}const order=a=>shuffle(a,seed).sort((a,b)=>Number(seen.has(a.id))-Number(seen.has(b.id)));let selected=[...order(weak).slice(0,Math.round(length*.6)),...order(dev).slice(0,Math.round(length*.25)),...order(strong).slice(0,Math.floor(length*.15))];let ids=new Set(selected.map(q=>q.id));return [...selected,...order([...unknown,...weak,...dev,...strong].filter(q=>!ids.has(q.id)))].slice(0,length)}
export function weighted(a){const acc=s=>{let arr=a.filter(x=>s.includes(x.subject));return arr.length?arr.filter(x=>x.correct).length/arr.length:0};return Math.round(100*(.5*acc(SUBJECTS.slice(0,2))+.25*acc([SUBJECTS[2]])+.25*acc([SUBJECTS[3]])))}
export function earnedCredits(attempts){return new Set(attempts.filter(a=>a.correct).map(a=>a.id)).size}
