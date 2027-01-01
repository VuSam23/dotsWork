'use strict'
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto')
const day=86400000,base=Date.UTC(2027,0,1,13);let current=base;class ClockDate extends Date{constructor(...args){super(...(args.length?args:[current]))}static now(){return current}}
let storage=new Map(),listeners={}
const e={innerHTML:'',textContent:'',open:false,showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){},matches(){return false}}
const ctx=vm.createContext({assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,Date:ClockDate,document:{querySelector(){return e},querySelectorAll(){return []},addEventListener(k,f){listeners[k]=f}},window:{setInterval(){},addEventListener(){}},localStorage:{getItem(k){return storage.get(k)||null},setItem(k,v){storage.set(k,v)}},location:{hash:''},lucide:{...require('../dist/icons.js'),createElement(n){assert(n);return {outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}})
const read=f=>fs.readFileSync('dist/'+f+'.js','utf8'),run=c=>vm.runInContext(c,ctx)
const act=(action,v='')=>listeners.click({target:{closest(){return {dataset:{action,v},closest(){return null}}}}})
const input=(id,value)=>listeners.input({target:{id,value}})
const change=(id,value)=>listeners.change({target:{id,value,matches(){return false}}})
const advance=ms=>{current+=ms}
;(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(read(f))
 await run('Engine.ready')
 for(const f of ['book','library','app'])run(read(f))
 assert.equal(run('currentPack().pack_id'),'ctx_shipment_008')
 assert(run('conversation().includes("Gói mẫu cũ (chỉ hội thoại)")'))
 const seen=new Set(),trace=[]
 // Actual default buttons and real grading transitions, only in anonymous in-memory test profile.
 for(let n=0;n<30;n++){
  current=base+n*day;act('session-start')
  let reviewed=0
  while(run("queueForDay().due.length>0 && sessionRemaining()>30000")){
   act('answer');act('rate','pass');advance(30000);reviewed++
   if(reviewed>16)break
  }
  act('session-next')
  let newToday=[]
  for(let j=0;j<2;j++){
   if(run('sessionDrill||!session.activeNew'))break
   assert.equal(run('state.mode'),'cards')
   const id=run('state.id'),before=run('state.migration.per_review_log.length')
   assert(!seen.has(id),'new ID repeated '+id);seen.add(id);newToday.push(id)
   act('flip');assert(run('back'));assert(run('study().includes("Bắt đầu truy hồi: Nghe")'))
   assert.equal(run('state.migration.per_review_log.length'),before,'flip created a review')
   act('session-recall');assert.equal(run('state.mode'),'listening');assert.equal(run('state.id'),id)
   act('answer');act('rate','pass');assert.equal(run('state.mode'),'production');assert.equal(run('state.id'),id);assert.equal(run('state.migration.per_review_log.length'),before+1)
   advance(22000);act('answer');act('rate','pass');advance(26000)
   assert.equal(run('state.migration.per_review_log.length'),before+2)
   assert(run('!!state.records['+JSON.stringify(id)+'].listening&&!!state.records['+JSON.stringify(id)+'].production'))
  }
  trace.push({day:n+1,reviewed,newToday})
  act('session-next');act('session-next');act('session-next');act('session-end')
 }
 assert.equal(seen.size,60,'expected actual daily cap 2 *30 (vocab+grammar)')
 assert.equal(run('Object.keys(state.records).length'),60)
 assert.equal(run('readProfile(JSON.stringify(state)).schema_version'),'0.6.0')
 // Unanswered flip/skip route: no ratings, no user log, still distinct across 30 days.
 run('state=Engine.fresh();rebuild();localActivity={seen:{},drafts:{}};persistActivity()')
 let exposed=new Set()
 for(let n=0;n<30;n++){
  current=base+n*day;act('session-start');act('session-next')
  for(let j=0;j<2;j++){
   assert(!run('sessionDrill'));const id=run('state.id');assert(!exposed.has(id));exposed.add(id);
   act('flip');assert.equal(run('state.migration.per_review_log.length'),0);act('session-new')
  }
  assert(run('sessionDrill'));act('session-end')
  // Re-hydrate persisted UI metadata, as a later browser visit would.
  run('localActivity=JSON.parse(localStorage.getItem(activityStorageKey))')
 }
 assert.equal(exposed.size,60);assert.equal(run('Object.keys(state.records).length'),0);assert.equal(run('state.migration.per_review_log.length'),0)
 assert.equal(run('Object.keys(localActivity.seen).length'),60)
 // Timer records both overrun and pause correctly for all four phases.
 current=base;run('state=Engine.fresh();rebuild();localActivity={seen:{},drafts:{}}')
 act('session-start');advance(480000+10000);assert.equal(run('sessionOvershoot()'),10000);act('session-next')
 advance(120000);act('session-pause');advance(60000);act('session-pause');advance(360000);assert.equal(run('sessionOvershoot()'),120000);act('session-next')
 advance(360000);act('session-next');advance(300000);act('session-next')
 assert(run('session.done'));assert.equal(run('session.elapsed'),1630000);assert.equal(run('session.overshoot'),130000);assert(run('sessionPanel().includes("27:10")'));act('session-end')
 // All 33 drafts survive actual input, navigation, stage, pack switch, and persistence.
 for(let n=1;n<=33;n++){
  change('contextPack',String(n));const id=run('currentPack().pack_id'),draft='nháp '+id+' <中文> & thử'
  input('contextRewriteDraft',draft);act('talkline','1');act('step','3')
  assert.equal(run('contextDraft('+JSON.stringify(id)+')'),draft);
  assert(run('contextExercises(currentPack()).includes(escapeHTML('+JSON.stringify(draft)+'))'))
  change('contextPack',String(n===33?1:n+1));change('contextPack',String(n))
  assert.equal(run('contextDraft('+JSON.stringify(id)+')'),draft);
 }
 run('localActivity=JSON.parse(localStorage.getItem(activityStorageKey))');assert.equal(run('Object.keys(localActivity.drafts).length'),33)
 // All actual 46 new probes render status and actionable rubric with no synthetic FSRS.
 const ds=run("activeDrills().filter(d=>d.kind==='audit_probe')");assert.equal(ds.length,46)
 let statuses={}
 for(const d of ds){
  const v=run('evaluateDrill('+JSON.stringify(d)+','+JSON.stringify(d.audit_attempt)+')')
  assert.equal(v.status,d.expected_status,d.id);assert(v.message.length>5);statuses[v.status]=(statuses[v.status]||0)+1;
  const idx=run('activeDrills().findIndex(d=>d.id==='+JSON.stringify(d.id)+')')
  run('selectDrill('+idx+')');input('drillDraft',d.audit_attempt);act('drill-reveal')
  assert(run('drillPanel().includes("Đáp án tham khảo")'));assert(run('drillPanel().includes(escapeHTML('+JSON.stringify(v.message)+'))'))
  assert(['correct','variant'].includes(run('evaluateDrill('+JSON.stringify(d)+','+JSON.stringify(d.answer_zh)+').status')))
 }
 const alt=run("activeDrills().find(d=>d.id==='v10_pair_26')");assert.equal(run('evaluateDrill('+JSON.stringify(alt)+',"仍旧").status'),'variant')
 const alt2=run("activeDrills().find(d=>d.id==='v11_probe_44')");assert.equal(run('evaluateDrill('+JSON.stringify(alt2)+',"这么多箱货，一个人搬不动。").status'),'variant')
 assert.equal(run('state.migration.per_review_log.length'),0)
 assert.equal(run('state.schema_version'),'0.6.0')
 console.log('PASS 30 authenticated-by-test days: 60 distinct introduced, both skills, no logs before grade. 30 view-only days: 60 distinct seen, zero records/logs. Timer 27:10 including 2:10 overrun; 1m paused excluded. All 33 drafts persisted; 46 probes '+JSON.stringify(statuses)+', exact feedback and alternatives.')
 fs.writeFileSync('v11/session_test_results.json',JSON.stringify({graded_days:trace,unique_graded:seen.size,view_only_unique:exposed.size,view_only_logs:0,overshoot_ms:130000,total_elapsed_ms:1630000,drafts:33,probes:statuses,simulated:true},null,2)+'\n')
})().catch(e=>{console.error(e);process.exitCode=1})
