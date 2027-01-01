'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),crypto=require('node:crypto'),path=require('node:path'),cp=require('node:child_process');
const ROOT=path.resolve(__dirname,'..'),DIST=path.join(ROOT,'dist'),BASE='e45024200f77ae942022fedbd88d15bf4e626602';
const read=f=>fs.readFileSync(path.join(DIST,f),'utf8'),cat=t=>JSON.parse(t.replace(/^const HS=/,'').trim().replace(/;$/,''));
const oldFile=f=>cp.execFileSync('git',['-C',ROOT,'show',BASE+':'+f],{maxBuffer:30*1024*1024});
const old=cat(oldFile('dist/catalog.js').toString()),next=cat(read('catalog.js'));
const clone=x=>JSON.parse(JSON.stringify(x));
let before=clone(old),after=clone(next);delete before.contexts;delete after.contexts;delete after.v12;
assert.deepEqual(after,before,'historical catalog/IDs/grammar/data untouched except new contexts and v12');
assert.equal(next.contexts.length,77);assert.deepEqual(next.contexts.slice(0,33),old.contexts.slice(0,33));
assert.deepEqual(next.contexts.map(x=>x.pack_id),old.contexts.map(x=>x.pack_id));
for(const f of ['dist/scheduler.js','dist/vendor-fsrs-6.0.1.js','dist/lesson.js','dist/hsk/SCT2_all.json','dist/hsk/Listening4_all.json','dist/hsk/v11_grammar_units.json','dist/hsk/v11_context_packs.json']){
 assert(fs.readFileSync(path.join(ROOT,f)).equals(oldFile(f)),f+' changed');
}
const oldunits=old.v11.grammar_units,allunits=next.v12.grammar_units;
for(const [id,u]of Object.entries(oldunits))assert.deepEqual(allunits[id],u);
const addedIds=['02','03','04','05','06','07','09'].map(x=>'g_hsk4_2025_p392_'+x);
assert.deepEqual(Object.keys(allunits).filter(x=>!oldunits[x]).sort(),addedIds);
const keys=(us)=>Object.entries(us).flatMap(([id,u])=>u.flatMap(g=>g.drills.map(d=>id+':'+g.unit_id+':'+d.focus_id)));
assert(keys(oldunits).every(k=>keys(allunits).includes(k)));
const firstOld=keys(oldunits)[0];const oldMicro={version:1,records:{[firstOld]:{listening:{attempts:1,pass:1,hint:0,fail:0,last_grade:'pass',last_at:Date.UTC(2026,11,30,12)}}}};
const oldDrafts={seen:{v_hsk25_1001:'2026-12-30'},drafts:{ctx_shipment_008:'nháp cũ 原样'}};
const storage=new Map([['hanzi-lab:session-v11',JSON.stringify(oldDrafts)],['hanzi-lab:micro-grammar:v1',JSON.stringify(oldMicro)]]);
const nodes=new Map(),listeners={};let renders=0;
const elem={innerHTML:'',textContent:'',open:false,showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){},matches(){return false}};
let main={...elem};
Object.defineProperty(main,'innerHTML',{get(){return this._html||''},set(v){this._html=v;renders++;for(const id of ['drillFeedback','contextRewriteFeedback']){
  const re=new RegExp('<div id="'+id+'" aria-live="polite">([\\s\\S]*?)</div>');const m=v.match(re);if(m)nodes.set('#'+id,{textContent:m[1]});else nodes.delete('#'+id);
}}});
const doc={querySelector(sel){if(sel==='main')return main;if(sel==='#drillFeedback'||sel==='#contextRewriteFeedback')return nodes.get(sel)||null;return elem},querySelectorAll(){return []},addEventListener(k,f){listeners[k]=f}};
const ctx=vm.createContext({assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,document:doc,window:{setInterval(){},addEventListener(){}},localStorage:{getItem(k){return storage.get(k)||null},setItem(k,v){storage.set(k,v)}},location:{hash:''},lucide:{...require(path.join(DIST,'icons.js')),createElement(n){assert(n);return{outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}});
const run=s=>vm.runInContext(s,ctx),act=(action,v='')=>listeners.click({target:{closest(){return{dataset:{action,v},closest(){return null}}}}}),change=(id,value)=>listeners.change({target:{id,value,matches(){return false}}}),input=(id,value)=>listeners.input({target:{id,value}});
(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(read(f+'.js'));await run('Engine.ready');for(const f of ['book','library','app'])run(read(f+'.js'));
 assert.equal(run('talkPacks.length'),78);
 assert.equal(run('contextDraft("ctx_shipment_008")'),'nháp cũ 原样');
 assert.equal(run('localActivity.seen.v_hsk25_1001'),'2026-12-30');
 assert.deepEqual(JSON.parse(run('JSON.stringify(microProgress)')),oldMicro);
 const beforeLogs=run('state.migration.per_review_log.length');act('mode','talk');
 let blind=0,opened=0,questionCount=0,keysOk=0,keysWrong=0,draftCount=0;
 for(let i=1;i<=77;i++){
  change('contextPack',String(i));const p=next.contexts[i-1];
  for(let line=0;line<p.items.length;line++){
   act('talkline',String(line));act('step','0');
   const html=run('conversation()');
   assert(!html.includes('<details')&&!html.includes('output-practice')&&!html.includes('readingoption')&&!html.includes('contextRewriteDraft'),p.pack_id+' leaked');
   assert.equal(run('contextExercises(currentPack())'),'');blind++;
   for(let step=1;step<=3;step++){act('step',String(step));assert(run('conversation().includes("Đầu ra thực chiến")'));opened++}
  }
  const draft='测试 nháp '+p.pack_id;input('contextRewriteDraft',draft);assert.equal(run('contextDraft('+JSON.stringify(p.pack_id)+')'),draft);
  // Reveal, edit and verify actual handler clears feedback region without re-rendering.
  act('contextreveal','rewrite');assert(run('practiceShow.rewrite'));
  const feedbackBefore=nodes.get('#contextRewriteFeedback');assert(feedbackBefore?.textContent.length>0);
  const rendersBefore=renders;input('contextRewriteDraft',draft+' sửa');assert.equal(nodes.get('#contextRewriteFeedback'),feedbackBefore);assert.equal(feedbackBefore.textContent,'');assert.equal(renders,rendersBefore);assert(!run('practiceShow.rewrite'));
  // Empty/punctuation-only cannot reopen either key. Restore draft after guard checks.
  input('contextRewriteDraft',' 。 ');act('contextreveal','rewrite');assert(!run('practiceShow.rewrite'));assert(!nodes.get('#contextRewriteFeedback')?.textContent);
  input('contextRewriteDraft',draft);
  for(let j=0;j<p.reading_questions.length;j++){
   const q=p.reading_questions[j];questionCount++;
   act('readingoption',j+':'+q.answer_index);
   assert(run('contextExercises(currentPack()).includes("Đúng ·")'));keysOk++;
   act('readingoption',j+':'+((q.answer_index+1)%q.options_zh.length));
   assert(run('contextExercises(currentPack()).includes("Chưa đúng ·")'));keysWrong++;
  }
  act('step','0');assert(!run('conversation().includes("output-practice")'));
  change('contextPack',String(i===77?1:i+1));change('contextPack',String(i));assert.equal(run('contextDraft('+JSON.stringify(p.pack_id)+')'),draft);draftCount++;
 }
 assert.equal(blind,486);assert.equal(opened,1458);assert.equal(questionCount,154);assert.equal(keysOk,154);assert.equal(keysWrong,154);
 run('localActivity=JSON.parse(localStorage.getItem(activityStorageKey))');assert.equal(run('Object.keys(localActivity.drafts).length'),77);
 // Leaving blind listening directly for output phase unlocks output, not a blind leak.
 act('session-start');act('session-next');act('session-next');assert.equal(run('stage'),0);assert(!run('conversation().includes("output-practice")'));act('session-next');assert.equal(run('stage'),1);assert(run('conversation().includes("output-practice")'));act('session-next');act('session-end');
 act('drill-audit');const d=JSON.parse(run('JSON.stringify(activeDrills()[drillIndex])'));
 assert.equal(d.id,'v11_probe_01');input('drillDraft',d.answer_zh);act('drill-reveal');assert(nodes.get('#drillFeedback').textContent.includes('Khớp đáp án'));
 const feedback=nodes.get('#drillFeedback'),rendered=renders;input('drillDraft','完全不懂。');assert.equal(renders,rendered);assert.equal(feedback.textContent,'');assert.equal(nodes.get('#drillFeedback'),feedback);assert(!run('drillReveal'));act('drill-reveal');assert(!nodes.get('#drillFeedback').textContent.includes('Khớp đáp án'));assert(nodes.get('#drillFeedback').textContent.includes('Cần đối chiếu thêm'));
 for(const empty of ['','   ','。','，！？',' 、 ... ','“”——','（）','…','「」','\t\n']){
  input('drillDraft',empty);act('drill-reveal');assert(!run('drillReveal'));assert(!nodes.get('#drillFeedback')?.textContent,empty);assert.equal(run('evaluateDrill(activeDrills()[drillIndex],'+JSON.stringify(empty)+').status'),'empty')
 }
 const probes=JSON.parse(run('JSON.stringify(activeDrills().filter(x=>x.kind==="audit_probe"))'));const counts={};
 for(let i=0;i<probes.length;i++){const p=probes[i];act('drill-audit');for(let k=0;k<i;k++)act('drill-next');input('drillDraft',p.audit_attempt);act('drill-reveal');assert.equal(run('evaluateDrill(activeDrills()[drillIndex],drillDraft).status'),p.expected_status);assert(run('drillReveal'));counts[p.expected_status]=(counts[p.expected_status]||0)+1}
 // New mother groups rotate each focused skill by actual attempts; isolated selection and no FSRS writes.
 for(const id of addedIds){
  const focus=allunits[id].flatMap(u=>u.drills);
  const ds=JSON.parse(run('JSON.stringify(grammarFocuses('+JSON.stringify(id)+'))'));assert.equal(ds.length,focus.length);
  for(const mode of ['listening','production']){
   for(let k=0;k<ds.length;k++){
    // Use memory-only test fixture to verify rotation function, not a recorded review.
    run('state.records['+JSON.stringify(id)+']={'+JSON.stringify(mode)+':{attempts:'+k+'}}');
    assert.equal(run('parentGrammarDrill('+JSON.stringify(id)+','+JSON.stringify(mode)+').focus_id'),ds[k].focus_id);
   }
   run('delete state.records['+JSON.stringify(id)+']');
  }
 }
 assert.equal(run('state.migration.per_review_log.length'),beforeLogs);
 assert.equal(run('state.schema_version'),'0.6.0');assert.equal(run('Object.keys(state.records).length'),0);
 assert.deepEqual(JSON.parse(run('JSON.stringify(parseMicroGrammar(JSON.stringify(microProgress)))')),oldMicro);
 console.log('PASS 486 blind-line renders hidden; 1458 later-stage renders; 154 correct and 154 wrong reading answer routes; 77 drafts preserved and edit clears key without rendering; phase4 unlocks output.');
 console.log('PASS drill stale feedback erased on edit and invalid/only-punctuation blocked; 46 original probes '+JSON.stringify(counts)+'; unchanged learner schema, 0 FSRS logs; existing micro/seen/draft loaded; seven added mother groups rotate each mode; historical data and scheduler byte-identical.');
 // A separate disposable in-memory grading fixture exercises actual parent hook and new independent micro.
 const mother=addedIds[0];
 act('practice','listening:'+mother);
 const first=run('parentGrammarDrill(state.id,state.mode).focus_id'),focusKey=run('grammarFocusKey(state.id,parentGrammarDrill(state.id,state.mode))');
 act('answer');act('rate','pass');
 assert.equal(run('state.migration.per_review_log.length'),1);
 assert.equal(run('state.records['+JSON.stringify(mother)+'].listening.attempts'),1);
 assert.equal(run('microProgress.records['+JSON.stringify(focusKey)+'].listening.pass'),1);
 assert.notEqual(run('parentGrammarDrill('+JSON.stringify(mother)+',"listening").focus_id'),first);
 act('practice','cards:'+mother);act('flip');act('grammar-mode','production');
 const mk=run('grammarFocusKey(state.id,selectedMicro(lookup[state.id]).d)');
 act('grammar-rate','pass');assert(!run('microProgress.records['+JSON.stringify(mk)+']?.production'));
 act('grammar-reveal');act('grammar-rate','hint');act('grammar-rate','hint');
 assert.equal(run('microProgress.records['+JSON.stringify(mk)+'].production.attempts'),1);
 assert.equal(run('microProgress.records['+JSON.stringify(mk)+'].production.hint'),1);
 assert.equal(run('state.migration.per_review_log.length'),1);
 assert.equal(run('JSON.stringify(parseMicroGrammar(JSON.stringify(microProgress)))'),run('JSON.stringify(microProgress)'));
 console.log('PASS new mother true simulated grade writes exactly one FSRS log and matching focus status; standalone new micro grade writes zero extra FSRS logs, duplicate protected, roundtrip retains old/new keys.');

})().catch(e=>{console.error(e);process.exitCode=1});
