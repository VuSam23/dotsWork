'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const data=JSON.parse(fs.readFileSync('dist/catalog.js','utf8').replace(/^const HS=/,'').trim().replace(/;$/,''));
const js=fs.readFileSync('dist/app.js','utf8');
const start=js.indexOf('// BEGIN v15 distractor overlay'),end=js.indexOf('// END v15 distractor overlay')+'// END v15 distractor overlay'.length;
const a=js.indexOf('// BEGIN L09 distractors'),b=js.indexOf('// END L09 distractors')+'// END L09 distractors'.length;
assert(a>0 && b>a,'L09 overlay absent');const getOptions=vm.runInNewContext(js.slice(start,end)+'\n'+js.slice(a,b)+'\nexpandedReadingOptions');
const oldOptions=vm.runInNewContext(js.slice(start,end)+'\nreadingOptions');
const cfg=JSON.parse(fs.readFileSync('v15/reading-distractors-l09.json','utf8'));assert.equal(cfg.native_reviewed,false);assert.equal(cfg.overrides.length,20);
assert(js.includes('readingOrder(expandedReadingOptions(pack,qi,r).length')&&js.includes('zh(escapeHTML(expandedReadingOptions(pack,qi,r)[i]))'));
const len=s=>(s.match(/[\u3400-\u9fff]/gu)||[]).length||s.length;
function chance(opts,ci){const lengths=opts.map(len),m=Math.max(...lengths);return lengths[ci]===m?1/lengths.filter(x=>x===m).length:0}
let old=0,next=0,n=0,changed=0,additional=0,old20=0,next20=0,minOld=0,minNext=0,rangeOld=0,rangeNext=0;const shortChance=(opts,ci)=>{const ls=opts.map(len),m=Math.min(...ls);return ls[ci]===m?1/ls.filter(x=>x===m).length:0};const span=opts=>Math.max(...opts.map(len))-Math.min(...opts.map(len));
for(const p of data.contexts.slice(33))for(const [qi,q] of p.reading_questions.entries()){
 const original=q.options_zh,prior=oldOptions(p,qi,q),overlay=getOptions(p,qi,q);
 assert.equal(overlay.length,original.length);assert.equal(overlay[q.answer_index],original[q.answer_index]);assert.equal(new Set(overlay).size,overlay.length);
 old+=chance(prior,q.answer_index);next+=chance(overlay,q.answer_index);n++;
 if(JSON.stringify(overlay)!==JSON.stringify(original))changed++;
 if(JSON.stringify(overlay)!==JSON.stringify(prior)){additional++;assert.deepEqual(JSON.parse(JSON.stringify(prior)),original);old20+=chance(prior,q.answer_index);next20+=chance(overlay,q.answer_index);minOld+=shortChance(prior,q.answer_index);minNext+=shortChance(overlay,q.answer_index);rangeOld+=span(prior);rangeNext+=span(overlay);assert(span(overlay)<=2,p.pack_id+':'+qi)}
}
assert.equal(n,88);assert.equal(changed,30);assert.equal(additional,20);assert(next<old);assert(rangeNext<rangeOld);assert(Math.abs(next20/additional-.2)<.12);assert(Math.abs(minNext/additional-.2)<.12);
for(const r of cfg.overrides){const p=data.contexts.find(p=>p.pack_id===r.pack_id),q=p.reading_questions[r.question];assert.equal(r.correct_index,q.answer_index);assert(r.evidence&&r.reason);assert.deepEqual(JSON.parse(JSON.stringify(getOptions(p,r.question,q))),r.options)}
console.log(`New 20 only: longest ${100*old20/additional}% → ${100*next20/additional}%; shortest ${100*minOld/additional}% → ${100*minNext/additional}%; average length span ${rangeOld/additional} → ${rangeNext/additional}`);
console.log(`PASS 20 new / 30 total overlays, 88 original keys unchanged. Longest-option heuristic ${(100*old/n).toFixed(2)}% → ${(100*next/n).toFixed(2)}% (not learner accuracy).`)
