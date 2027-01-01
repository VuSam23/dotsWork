'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto'),cp=require('node:child_process');
const read=f=>fs.readFileSync(f,'utf8'),catalog=t=>JSON.parse(t.replace(/^const HS=/,'').trim().replace(/;$/,''));
const previous=catalog(cp.execFileSync('git',['show','d01fd258b95b3c855c88738026f1735b39f2ba96:dist/catalog.js'],{encoding:'utf8',maxBuffer:20*1024*1024})),next=catalog(read('dist/catalog.js'));
assert.deepEqual(next.contexts.slice(0,33),previous.contexts);assert.equal(next.contexts.length,77);
const before=structuredClone(previous),after=structuredClone(next);delete before.contexts;delete after.contexts;delete before.v11.summary;delete after.v11.summary;assert.deepEqual(after,before,'only context and summary may change');
for(const f of ['dist/scheduler.js','dist/vendor-fsrs-6.0.1.js','dist/app.js','dist/lesson.js','dist/hsk/SCT2_all.json','dist/hsk/Listening4_all.json']){
 assert(fs.readFileSync(f).equals(cp.execFileSync('git',['show','d01fd258b95b3c855c88738026f1735b39f2ba96:'+f],{maxBuffer:20*1024*1024})),f+' changed');
}
const wordIds=new Set(next.words.filter(x=>x.hsk30_level===4).map(x=>x.id));
const ids=(ps)=>new Set(ps.flatMap(p=>p.items.flatMap(l=>l.tokens.filter(t=>wordIds.has(t.v_id)).map(t=>t.v_id))));
assert.equal(wordIds.size,1000);assert.equal(ids(previous.contexts).size,567);assert.equal(ids(next.contexts).size,1000);
const storage=new Map(),listeners={};
const e={innerHTML:'',textContent:'',open:false,showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){},matches(){return false}};
const c=vm.createContext({console,assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,document:{querySelector(){return e},querySelectorAll(){return []},addEventListener(k,f){listeners[k]=f}},window:{setInterval(){},addEventListener(){}},localStorage:{getItem(k){return storage.get(k)||null},setItem(k,v){storage.set(k,v)}},location:{hash:''},lucide:{...require('../dist/icons.js'),createElement(n){assert(n);return{outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}});
const run=s=>vm.runInContext(s,c),act=(action,v='')=>listeners.click({target:{closest(){return{dataset:{action,v},closest(){return null}}}}}),change=(id,value)=>listeners.change({target:{id,value,matches(){return false}}}),input=(id,value)=>listeners.input({target:{id,value}});
(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(read('dist/'+f+'.js'));await run('Engine.ready');for(const f of ['book','library','app'])run(read('dist/'+f+'.js'));
 const start=run('JSON.stringify(state)');assert.equal(run('talkPacks.length'),78);
 let checked=0,correct=0,wrong=0,rendered=0;
 for(let i=1;i<=77;i++){
  change('contextPack',String(i));const id=run('currentPack().pack_id');const draft='Nháp '+id+' 中文';
  input('contextRewriteDraft',draft);
  for(let j=0;j<run('currentPack().items.length');j++){act('talkline',String(j));for(let s=0;s<4;s++){act('step',String(s));assert(run('conversation().includes("Đầu ra thực chiến")'));rendered++}}
  assert.equal(run('contextDraft('+JSON.stringify(id)+')'),draft);
  if(i>33){
   const q=JSON.parse(run('JSON.stringify(currentPack().reading_questions)'));assert.equal(q.length,2);
   for(let j=0;j<q.length;j++){
    assert.equal(q[j].options_zh.length,5);assert.equal(new Set(q[j].options_zh).size,5);checked++;
    act('readingoption',j+':'+q[j].answer_index);assert(run('contextExercises(currentPack()).includes("Đúng ·")'));correct++;
    act('readingoption',j+':'+((q[j].answer_index+1)%5));assert(run('contextExercises(currentPack()).includes("Chưa đúng ·")'));wrong++;
   }
  }
  change('contextPack',String(i===77?1:i+1));change('contextPack',String(i));assert.equal(run('contextDraft('+JSON.stringify(id)+')'),draft);
 }
 assert.equal(checked,88);assert.equal(correct,88);assert.equal(wrong,88);assert.equal(run('JSON.stringify(state)'),start);assert.equal(run('state.migration.per_review_log.length'),0);
 run('localActivity=JSON.parse(localStorage.getItem(activityStorageKey))');assert.equal(run('Object.keys(localActivity.drafts).length'),77);
 console.log('PASS 77 old+new packs, '+rendered+' line/stage renders; '+checked+' 5-choice questions, all correct & wrong routes, 77 drafts after switching and rehydration; unchanged in-memory FSRS, 0 logs. Source IDs and legacy content identical.');
})().catch(e=>{console.error(e);process.exitCode=1});
