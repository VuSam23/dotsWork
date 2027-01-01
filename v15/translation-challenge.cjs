'use strict';const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const drills=JSON.parse(fs.readFileSync('v13/writing.json','utf8')),set=JSON.parse(fs.readFileSync('v15/translation-challenge.json','utf8'));
const app=fs.readFileSync('dist/app.js','utf8'),html=fs.readFileSync('dist/luyen-noi-viet.html','utf8');
const main=vm.runInNewContext(app.slice(app.indexOf('const frames='),app.indexOf('function selectDrill('))+'\nevaluateDrill');
const lab=vm.runInNewContext(html.slice(html.indexOf('const norm='),html.indexOf('let mode='))+'\nevaluate');
let stats={negative:0,negativeAccepted:0,negativeSpecific:0,positive:0,positiveAccepted:0,positiveReview:0};const detail=[];const seen=new Set();
for(const [kind,cases] of [['negative',set.negative],['positive',set.positive]])for(const [i,text] of cases){const d={...drills[i-1],kind:'audit_probe'},a=main(d,text),b=lab(d,text),accepted=['correct','variant'].includes(a.status);assert.equal(a.status,b.status,`${i} engine parity: ${text}`);stats[kind]++;if(kind==='negative'){seen.add(i);assert(!accepted,`${i} false positive: ${text}`);stats.negativeSpecific+=Number(a.status==='incorrect');}else{assert(!['incorrect','empty'].includes(a.status),`${i} false negative: ${text}`);stats.positiveAccepted+=Number(accepted);stats.positiveReview+=Number(a.status==='review')}detail.push({id:d.id,kind,text,status:a.status});}
assert.equal(seen.size,46);const prior=JSON.parse(fs.readFileSync('v13/probe_results.json','utf8'));
const norm=s=>String(s||'').normalize('NFKC').toLowerCase().replace(/[\s，,。.!！?？；;：:、]/gu,'');
for(const row of detail){const d=drills.find(x=>x.id===row.id),old=[...d.accepted_zh,...Object.keys(d.feedback_by_answer||{}),...prior.original_46.filter(x=>x.id===row.id).map(x=>x.attempt),...prior.independent_challenge.filter(x=>x.id===row.id).map(x=>x.attempt)];row.exactPrior=old.some(x=>norm(x)===norm(row.text));}
console.log(JSON.stringify({stats,novel:detail.filter(x=>!x.exactPrior).length,detail},null,2));
if(process.env.REQUIRE_CLOSED_NEW==='1')assert(stats.positiveAccepted>=30,'bounded correct variants still mostly review');
