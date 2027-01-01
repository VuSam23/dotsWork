'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto'),path=require('node:path'),cp=require('node:child_process');
const root=path.resolve(__dirname,'../..'),dist=path.join(root,'dist');
const base=Date.UTC(2026,11,31,12),dayms=86400000;let current=base;
class ClockDate extends Date{constructor(...a){super(...(a.length?a:[current]))}static now(){return current}}
const storage=new Map(),listeners={},counters={speaks:0};
let e={innerHTML:'',textContent:'',open:false,showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){},matches(){return false},classList:{contains(){return false},add(){},remove(){}},after(){},getBoundingClientRect(){return {top:0}},offsetHeight:0,clientHeight:100};
const s={getVoices(){return [{lang:'zh-CN'}]},speaking:false,speak(u){counters.speaks++;if(u.onend)u.onend()},cancel(){}};
class U{constructor(text){this.text=text}}
const ctx=vm.createContext({assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,Date:ClockDate,document:{querySelector(){return e},querySelectorAll(){return []},addEventListener(k,f){listeners[k]=f}},window:{setInterval(){},addEventListener(){},speechSynthesis:s},speechSynthesis:s,SpeechSynthesisUtterance:U,localStorage:{getItem(k){return storage.get(k)||null},setItem(k,v){storage.set(k,v)}},location:{hash:''},lucide:{...require(path.join(dist,'icons.js')),createElement(n){assert(n);return {outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}});
const run=c=>vm.runInContext(c,ctx),j=c=>JSON.parse(run('JSON.stringify('+c+')')),read=f=>fs.readFileSync(path.join(dist,f+'.js'),'utf8');
const act=(action,v='')=>listeners.click({target:{closest(){return {...e,dataset:{action,v},closest(){return null}}}}});
const input=(id,value)=>listeners.input({target:{id,value}});
const advance=sec=>{current+=sec*1000;run('tickSession()')},rem=()=>run('sessionRemainingRaw()')/1000;
const get=(c)=>j(c),q=()=>get('queueForDay()');
const count=()=>run('state.migration.per_review_log.length');
const cn=s=>(String(s).match(/[\p{Script=Han}]/gu)||[]).length;
const meta=id=>get('(()=>{let w=lookup['+JSON.stringify(id)+'];return {id:w.id,label:w.hanzi||w.pattern,pinyin:w.pinyin||"",meaning:w.meaning_vi||w.name_vi||"",example:w.example||null,poly:!!w.tier2?.polyphone_vi,separable:!!w.word_metadata?.is_separable,flags:w.tier2?.needs_review||[],pattern:w.pattern||null}})()');
function grade(id,m,d,n,w){let h=2166136261;for(const c of id+m+':'+d+':'+n)h=Math.imul(h^c.charCodeAt(0),16777619);const z=(h>>>0)%100;let pass=(n===0?(m==='listening'?75:62):(m==='listening'?87:78))-(w.poly||w.separable?6:0);return z<pass?'pass':z<pass+10?'hint':'fail'}
function cost(w,m,g){return (m==='listening'?18:27)+(w.poly||w.separable?5:0)+(w.pattern?7:0)+(g==='pass'?0:8)}
const introduced=new Set(),opened=new Set(),ctxseen=new Set(),drafts={},trace=[];
function snapshot(){return get('({ids:Object.keys(state.records),skills:Object.values(state.records).reduce((n,x)=>n+Object.keys(x).length,0),both:Object.values(state.records).filter(x=>x.listening&&x.production).length,log:state.migration.per_review_log.length,paused:queueForDay().paused.length,second:queueForDay().second.length})')}
function rate(d,kind){
 const id=run('state.id'),m=run('state.mode'),w=meta(id);const n=run('state.records['+JSON.stringify(id)+']?.['+JSON.stringify(m)+']?.attempts||0'),g=grade(id,m,d,n,w);
 const ref=get('(()=>{const w=lookup[state.id],md=parentGrammarDrill(w.id,state.mode),ex=md?{listening:md.listening,production:md.production}:db.ex[w.id];return state.mode==="listening"?{prompt:ex.listening.text_zh,reference:ex.listening.reference_vi,focus:md?.focus||null}:{prompt:ex.production.prompt_vi,reference:ex.production.reference_zh,focus:md?.focus||null}})()');
 // This is a workload simulation with explicit modeled grades; no claim of aural evaluation or independent learner recall.
 if(m==='listening')act('speak',ref.prompt);
 advance(cost(w,m,g));act('answer');const before=count();act('rate',g);
 const after=count();assert.equal(after,before+1,'expected actual simulated rating '+id+' '+m+' '+kind);
 return {id,label:w.label,mode:m,grade:g,attempt_before:n,seconds:cost(w,m,g),...ref}
}
function startPhase(row,i){assert.equal(run('session.phase'),i);row.phaseStart[i]=current}
function endPhase(row,i){assert.equal(run('session.phase'),i);row.phaseSeconds[i]=(current-row.phaseStart[i])/1000;row.overtime[i]=Math.max(0,-rem());act('session-next')}
function drill(d,row,limit,checkpoint){
 const all=get('activeDrills().map(x=>({id:x.id,kind:x.kind,source_day:x.source_day,prompt_zh:x.prompt_zh,answer_zh:x.answer_zh,attempt:x.audit_attempt,expected:x.expected_status}))');
 const target=checkpoint?all.filter(x=>x.kind==='audit_probe'&&x.source_day===d):[];
 if(checkpoint){act('drill-audit');advance(1)}
 for(let k=0;k<limit && rem()>0;k++){
  if(checkpoint){
   if(!target[k])break;
   let moves=0;while(all[run('drillIndex')].id!==target[k].id&&rem()>0){act('drill-next');advance(1);moves++;assert(moves<=all.length)}
   row.probe_nav_seconds=(row.probe_nav_seconds||0)+moves;
   if(rem()<=0)break;
  }
  const item=all[run('drillIndex')];
  const attempted=checkpoint?item.attempt:item.answer_zh;
  if(!attempted)break;
  const sec=18+Math.min(20,Math.ceil(cn(item.prompt_zh)/2))+Math.min(12,cn(attempted));
  // Scripted probe QA is not evidence of learner memory; time estimate for answer & feedback.
  advance(sec);input('drillDraft',attempted);act('drill-reveal');
  const status=run('evaluateDrill(activeDrills()[drillIndex],drillDraft).status');
  assert(run('drillReveal'));row.drills.push({id:item.id,kind:item.kind,source_day:item.source_day,status,seconds:sec,assigned_probe:checkpoint});
  act('drill-next');advance(1);
 }
}
(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(read(f));await run('Engine.ready');for(const f of ['book','library','app'])run(read(f));
 const head=cp.execFileSync('git',['-C',root,'rev-parse','HEAD'],{encoding:'utf8'}).trim();cp.execFileSync('git',['-C',root,'merge-base','--is-ancestor','860f5a656d36fe3e50a8259d9109b3cafc0c89a8',head]);
 assert.equal(run('talkPacks.length'),78);assert.equal(run('state.daily_new_cap'),2);assert.equal(run('state.daily_review_cap'),60);
 for(let d=1;d<=30;d++){
  current=base+(d-1)*dayms;
  // Refresh simulation of persisted independent metadata on each new day.
  run('localActivity=JSON.parse(localStorage.getItem(activityStorageKey)||null)||{seen:{},drafts:{}}');
  const row={day:d,date:new ClockDate(current).toISOString().slice(0,10),phaseStart:[],phaseSeconds:[],overtime:[],reviews:[],newItems:[],drills:[],pack:null,draft_ok:false,issues:[]};
  const cp=[7,14,21,28,30].includes(d);
  const before=snapshot();row.due_start=q().due.length;row.totals_before=before;
  act('session-start');row.screen_at_start=run('state.mode');startPhase(row,0);
  let guard=0;
  while(rem()>0&&run('queueForDay().due.length>0')){
   assert(++guard<=60,'review cap guard');
   const due=get('queueForDay().due[0]');const id=run('state.id'),m=run('state.mode');
   if(id!==due.w.id||m!==due.mode){row.issues.push({type:'due_target_mismatch',actual:[id,m],expected:[due.w.id,due.mode]});break}
   row.reviews.push(rate(d,'review'));
  }
  row.due_end_phase0=q().due.length;row.review_demand_remaining_s=q().due.reduce((a,x)=>a+cost(meta(x.w.id),x.mode,'pass'),0);
  endPhase(row,0);startPhase(row,1);
  guard=0;
  while(rem()>0&&!run('sessionDrill')&&run('session.activeNew')){
   assert(++guard<=5,'new cap loop guard');
   const id=run('state.id'),w=meta(id),initial=run('state.mode'),old=count(),existing=run('!!state.records['+JSON.stringify(id)+']');
   const item={...w,initial,existing,ratings:[],flip_log_delta:null};
   if(initial==='cards'){
    if(opened.has(id))row.issues.push({type:'repeat_open',id});
    opened.add(id);
    assert(run('study().includes("Lật thẻ")'));
    advance(8);act('flip');item.flip_log_delta=count()-old;assert.equal(item.flip_log_delta,0);
    // Inspect card source/metadata, examples and 2 collocations. Length of grammar groups costs extra.
    const newMeta=get('(()=>{const w=lookup[state.id]; return {collocations:w.tier2?.collocations||[],trap:w.tier2?.vn_trap||"",flags:w.tier2?.needs_review||[],micro:grammarFocuses(w.id).map(d=>d.focus)}})()');
    Object.assign(item,newMeta);advance(w.pattern?55+Math.min(30,newMeta.micro.length*2):30+Math.min(3,newMeta.flags.length)*4+(w.poly?5:0)+(w.separable?4:0));
    act('session-recall');assert.equal(run('state.id'),id);assert.equal(run('state.mode'),'listening');
   }
   // Complete an active retrieval even if timer just expired; never start a second after deadline.
   item.ratings.push(rate(d,'new'));
   if(run('session.activeNew')===id&&run('state.mode')!==initial&&!run('sessionDrill')&&['listening','production'].includes(run('state.mode'))&&rem()>0){item.ratings.push(rate(d,'new second'))}
   if(!existing){introduced.add(id);item.introduced=true}
   row.newItems.push(item);
   if(run('session.activeNew')===id&&rem()<=0){row.issues.push({type:'active_skill_at_deadline',id,mode:run('state.mode')});break}
  }
  if(run('sessionDrill')&&rem()>0){
   row.drill_fallback_before=run('activeDrills()[drillIndex].id');
   drill(d,row,cp?({7:10,14:10,21:10,28:6,30:10}[d]):5,cp);
  }
  endPhase(row,1);startPhase(row,2);
  const pack=get('currentPack()');ctxseen.add(pack.pack_id);row.pack={id:pack.pack_id,title:pack.topic,lines:pack.items.length,questions:pack.reading_questions.length,kind:pack.kind};
  // Phase 3 follows the actual four stage buttons for every covered line. Audio call is to no-audio stub.
  row.lines=[];
  for(let k=0;k<pack.items.length;k++){
   if(rem()<=0)break;
   act('talkline',String(k));act('step','0');const l=pack.items[k],charCount=cn(l.zh);
   const blind=7+Math.ceil(charCount/3),read=5+Math.ceil(charCount/4),token=7+Math.ceil(charCount/4),shadow=4+Math.ceil(charCount/3);
   act('speak',l.zh);advance(blind);act('step','1');advance(read);act('step','2');advance(token);act('step','3');act('speak',l.zh);advance(shadow);
   row.lines.push({id:l.line_id,zh:l.zh,vi:l.vi,seconds:blind+read+token+shadow,stage4:true,vocab_ids:l.vocab_ids});
  }
  row.reading=[];
  for(let k=0;k<pack.reading_questions.length;k++){
   if(rem()<=0)break;const qa=pack.reading_questions[k];
   // Key route checks, not a blind response measurement: content audit separately blind-solves selected readings.
   const displayed=get('readingOptions(currentPack(),'+k+',currentPack().reading_questions['+k+'])');const sec=12+Math.ceil((cn(qa.question_zh)+displayed.reduce((a,x)=>a+cn(x),0))/3);
   advance(sec);act('readingoption',k+':'+qa.answer_index);
   const good=run('contextExercises(currentPack()).includes("Đúng ·")');assert(good);row.reading.push({question_index:k+1,question:qa.question_zh,correct_option:qa.options_zh[qa.answer_index],key_route_pass:good,seconds:sec,choices:displayed.length,displayed_options:displayed});
  }
  if(row.lines.length<pack.items.length||row.reading.length<pack.reading_questions.length)row.issues.push({type:'read_phase_incomplete',lines:[row.lines.length,pack.items.length],questions:[row.reading.length,pack.reading_questions.length]});
  row.reading_remaining_demand=pack.items.slice(row.lines.length).reduce((a,l)=>a+23+2*Math.ceil(cn(l.zh)/3)+2*Math.ceil(cn(l.zh)/4),0)+pack.reading_questions.slice(row.reading.length).reduce((a,qa,idx)=>{const k=row.reading.length+idx,displayed=get('readingOptions(currentPack(),'+k+',currentPack().reading_questions['+k+'])');return a+12+Math.ceil((cn(qa.question_zh)+displayed.reduce((z,x)=>z+cn(x),0))/3)},0);
  endPhase(row,2);startPhase(row,3);
  assert.equal(run('currentPack().pack_id'),pack.pack_id);
  const rewrite=pack.rewrite,sp=pack.speaking;
  // Draft/retell route; reference answer intentionally used to test preservation, not a score.
  const draft=rewrite.answer_zh;input('contextRewriteDraft',draft);advance(28+Math.ceil(cn(draft)*1.5));act('contextreveal','rewrite');advance(18);
  act('talkline','0');act('step','2');
  row.draft_ok=run('contextDraft('+JSON.stringify(pack.pack_id)+')')===draft;
  assert(row.draft_ok);drafts[pack.pack_id]=draft;
  const prep=35,spoken=55,compare=20+Math.ceil(cn(sp.model_zh)/3);
  advance(prep);row.speaking={prompt:sp.prompt_vi,phrases:sp.required_phrases,model_chars:cn(sp.model_zh),planned_seconds:prep+spoken+compare,done:false,acoustic_evaluation:false};
  if(rem()>0){
   if(sp.follow_up_zh){const index=run('packIndex')-34;act('retell',String(index));assert.equal(run('inlineTopic'),index);row.speaking.embedded_route_verified=true;advance(60+25);advance(compare);act('exit-retell');row.speaking.planned_seconds=prep+60+25+compare;row.speaking.embedded_timers_simulated=true}
   else{advance(spoken);act('contextreveal','speaking');advance(compare)}
   row.speaking.done=true
  }
  if(!row.speaking.done)row.issues.push({type:'speaking_incomplete'});
  endPhase(row,3);assert(run('session.done'));
  row.timer=get('({elapsed:session.elapsed/1000,overshoot:session.overshoot/1000,panel:sessionPanel()})');
  assert.equal(row.timer.elapsed,row.phaseSeconds.reduce((a,b)=>a+b,0));assert.equal(row.timer.overshoot,row.overtime.reduce((a,b)=>a+b,0));
  row.totals_after=snapshot();row.due_end_day=q().due.length;row.actual_new_ids=row.totals_after.ids.filter(i=>!before.ids.includes(i));row.review_log_delta=row.totals_after.log-before.log;
  assert.equal(row.review_log_delta,row.reviews.length+row.newItems.flatMap(x=>x.ratings).length);
  act('session-end');run('localActivity=JSON.parse(localStorage.getItem(activityStorageKey))');
  row.draft_reloaded=run('contextDraft('+JSON.stringify(pack.pack_id)+')')===draft;assert(row.draft_reloaded);
  trace.push(row);
  fs.writeFileSync(path.join(__dirname,'runtime_current.json'),JSON.stringify({snapshot:head,simulation:true,anchor:'2026-12-31 19:00 ICT; each day same local hour',method:'Actual app event handlers and FSRS in VM, injected model seconds and deterministic hypothetical ratings, actual displayed reading options including overlay. Speech stub only; embedded retell navigation tested, 60+25s modeled (separate browser/test suite verifies timers); no user profile, actual time, recall or acoustic claims.',days:trace,summary:{opened:opened.size,introduced:introduced.size,contexts:ctxseen.size,drafts:Object.keys(drafts).length,final:snapshot(),stub_tts_requests:counters.speaks}},null,2)+'\n')
  console.log('day',d,row.actual_new_ids.join(','),row.pack.id,'due',row.due_start,row.due_end_phase0,'seconds',row.phaseSeconds.join('/'),'drills',row.drills.length,'logs',row.review_log_delta);
 }
 assert.equal(trace.length,30);
 const final=trace.at(-1).totals_after;
 console.log('SUMMARY',JSON.stringify({opened:opened.size,introduced:introduced.size,contexts:ctxseen.size,drafts:Object.keys(drafts).length,final,overrun_days:trace.filter(x=>x.overtime.some(y=>y>0)).length,read_incomplete:trace.filter(x=>x.issues.some(y=>y.type==='read_phase_incomplete')).length}));
})().catch(e=>{console.error(e);process.exitCode=1});
