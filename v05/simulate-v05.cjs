'use strict';
/**
 * Exact v0.4 scheduler simulation; 365 calendar days, fixed UTC midnight.
 * Recompute queue once per day (the ordering of unprocessed entries is
 * invariant under recomputation after each attempted review in this engine).
 * Verify that premise against the actual dynamic queue in a short test run.
 * Run: node /tmp/hanzi-v5/simulate-v05.cjs
 */
const fs = require('node:fs'), path = require('node:path'), assert = require('node:assert/strict');
process.env.TZ = 'UTC';
const root=__dirname, input=path.join(root,'../dist/hsk');
const E=require(process.env.MIX==='1'?path.join(root,'../dist/scheduler.js'):path.join(root,'scheduler-v04.js'));
const all=JSON.parse(fs.readFileSync(path.join(input,'vocab_master.json'),'utf8'));
const core=all.filter(w=>w.hsk30_level===4);
const ready=core.filter(w=>w.status==='matched');
const grammarCount=process.env.GRAMMAR94==='1'?94:76;
const grammarActual=process.env.ACTUAL==='1'?JSON.parse(fs.readFileSync(process.env.GRAMMAR_FILE||path.join(input,'grammar_master.json'),'utf8')):null;
const grammarArray=grammarActual?(Array.isArray(grammarActual)?grammarActual:grammarActual.items??grammarActual.grammar):null;
const grammarSynthetic=grammarArray?grammarArray.filter(w=>w.hsk30_level===4):Array.from({length:grammarCount},(_,i)=>({id:'g_sim_'+String(i+1).padStart(3,'0'),hsk30_level:4,pattern:'Simulation-only grammar'}));
if(grammarArray){assert(grammarSynthetic.every(w=>w.pattern&&w.id));assert.equal(new Set(grammarSynthetic.map(w=>w.id)).size,grammarSynthetic.length);const g=grammarSynthetic.findIndex(w=>w.id==='g_jishi_ye_01');if(g>0)grammarSynthetic.unshift(grammarSynthetic.splice(g,1)[0]);}
const grammarIds=new Set(grammarSynthetic.map(w=>w.id));
const sampleOrder=['v_anpai_01','v_anshi_01','v_anzhao_01','v_biaozhun_01','v_fuze_01','v_jishi_01','v_zhiliang_01','v_guiding_01','v_renwu_01','v_qingkuang_01','v_hege_01','v_gongtong_01','v_jihua_01','v_jixu_01','v_jiaoliu_01','v_zhengli_01'];
const sampleSet=new Set(sampleOrder);
const coreInAppOrder=process.env.APP_ORDER==='1'?[...sampleOrder.map(id=>core.find(w=>w.id===id)),...core.filter(w=>!sampleSet.has(w.id))]:core;
assert(coreInAppOrder.every(Boolean));assert(coreInAppOrder.length===1000);
const ranked=[...coreInAppOrder].sort((a,b)=>(a.tier1?.subtlex_rank??1e9)-(b.tier1?.subtlex_rank??1e9));
const curriculum=[];let gi=0;
for(let i=0;i<ranked.length;i++){
 curriculum.push(ranked[i]);
 if((i+1)%5===0&&gi<grammarSynthetic.length)curriculum.push(grammarSynthetic[gi++]);
}
curriculum.push(...grammarSynthetic.slice(gi));
const order=new Map(curriculum.map((w,i)=>[w.id,i]));
const mixed=(process.env.APP_ORDER==='1'?[...coreInAppOrder.slice(0,sampleOrder.length),...grammarSynthetic,...coreInAppOrder.slice(sampleOrder.length)]:[...core,...grammarSynthetic]).map(w=>({...w,simOrder:order.get(w.id)}));
assert.equal(core.length,1000); assert.equal(ready.length,904);
assert.equal(new Set(core.map(w=>w.id)).size,core.length);
const seedList=process.env.QUICK==='1'?[42]:[42,101,1729,2027,2026];
const start=Date.UTC(2027,0,1,12), days=365, cap=35, d=E.day;
const scenarios=[
 {id:'perfect',label:'Nhớ 100%',p:1},
 {id:'good95',label:'Nhớ tốt 95%',p:.95},
 {id:'random85',label:'85% đúng',p:.85},
 {id:'pause85',label:'85%, nghỉ ngày 21–25',p:.85,miss:[20,24]},
 {id:'alternate',label:'Đúng/sai luân phiên mỗi kỹ năng',alternate:true},
 {id:'uneven',label:'Nghe 95%, dịch 65%',modes:{listening:.95,production:.65}},
];
function rng(seed){let x=seed;return()=>((x=48271*x%2147483647)/2147483647)}
function stats(s,items,now){
 let due=0,paused=0,second=0,both=0;
 const records=Object.values(s.records);
 for(const r of records){
   let k=0;for(const m of E.modes){const c=r[m];if(!c){second++;continue} k++;
   if(c.leech)paused++;else if(c.due<=now)due++} 
   if(k===E.modes.length)both++;
 }
 return {due,paused,second,introduced:records.length,both};
}
function run(items,scenario,newMax,seed=42,recover=true,totalDays=days,adaptive=false,dynamic=false){
 const rand=rng(seed),s=E.fresh();s.daily_new_cap=newMax;s.daily_review_cap=cap;
 let reviewed=0,pass=0,studyDays=0,peak=0,peakDue=0,peakPaused=0,peakBacklog=0,maxLate=0,leechEvents=0,recoveries=0,dayAllFirst=null,dayAllBoth=null,newDaily=[],daily=[];
 for(let day=0;day<totalDays;day++){
   const t=start+day*d;
   const before=stats(s,items,t),beforeReviews=reviewed;
   peakDue=Math.max(peakDue,before.due);peakPaused=Math.max(peakPaused,before.paused);
   const missed=Boolean(scenario.miss&&day>=scenario.miss[0]&&day<=scenario.miss[1]);
   // adaptive policy: not in current app; scenario-only comparison, when review
   // demand is large allocate fewer new items before letting actual engine queue.
   const desiredNew=adaptive?Math.max(0,Math.min(newMax,Math.floor((cap-before.due-before.second-5)/2))):newMax;
   s.daily_new_cap=desiredNew;
   let resumed=0;
   if(!missed){
     studyDays++;
     if(recover&&before.paused){const q=E.queue(s,items,t,true);
       for(const {w,mode} of q.paused.slice(0,3)){
         assert.equal(E.release(s,w.id,mode,t),'');resumed++;recoveries++;
       }
     }
     const plan=E.queue(s,items,t,true).plan;
     for(let i=0;i<plan.length;i++){
       if(dynamic){
         const actual=E.queue(s,items,t,true).plan[0];const b=plan[i];
         assert.equal(actual?.w.id,b.w.id);assert.equal(actual?.mode,b.mode);
       }
       const {w,mode}=plan[i],c=s.records[w.id]?.[mode];
       if(c)maxLate=Math.max(maxLate,(t-c.due)/d);
       const ok=scenario.alternate?((c?.attempts||0)%2===0):rand()<(scenario.modes?.[mode]??scenario.p);
       assert.equal(E.apply(s,w.id,mode,ok?'pass':'fail',t),'');
       reviewed++;pass+=Number(ok);
       if(s.records[w.id][mode].leech)leechEvents++;
     }
   }
   const log=E.budget(s,t).log;
   assert(log.count<=cap,JSON.stringify(log));assert(log.introduced.length<=desiredNew);
   assert((log.released||0)<=3);
   peak=Math.max(peak,log.count);
   const after=stats(s,items,t);
   peakBacklog=Math.max(peakBacklog,after.due);
   peakPaused=Math.max(peakPaused,after.paused);
   newDaily.push(log.introduced.length);
   if(dayAllFirst===null&&after.introduced===items.length)dayAllFirst=day+1;
   if(dayAllBoth===null&&after.both===items.length)dayAllBoth=day+1;
   daily.push({day:day+1,missed,capNew:desiredNew,new:log.introduced.length,done:reviewed-beforeReviews,dueBefore:before.due,dueAfter:after.due,paused:after.paused,recovered:resumed});
 }
 const keys=new Set(items.map(w=>w.id));assert.deepEqual(E.parse(JSON.parse(JSON.stringify(s)),keys,keys),s);
 const final=stats(s,items,start+(totalDays-1)*d);
 const vocabOpened=Object.keys(s.records).filter(id=>!grammarIds.has(id)).length;
 const grammarOpened=Object.keys(s.records).filter(id=>grammarIds.has(id)).length;
 const next=stats(s,items,start+totalDays*d);
 return {
   N:items.length,scenario:scenario.id,seed,days:totalDays,studyDays,cap,maxNew:newMax,adaptive,recoveryEnabled:recover,
   introduced:final.introduced,vocabOpened,grammarOpened,both:final.both,unintroduced:items.length-final.introduced,actualNewPerStudyDay:Math.round(final.introduced/studyDays*100)/100,
   reviewed,pass,accuracy:Math.round(pass/reviewed*10000)/100,reviewsPerStudyDay:Math.round(reviewed/studyDays*100)/100,
   dailyPeakReviews:peak,peakDueBefore:peakDue,peakBacklogAfter:peakBacklog,endBacklog:final.due,nextDayDue:next.due,endUnattemptedSkills:final.second,peakPaused,endPaused:final.paused,
   leechEvents,recoveries,maxLate,dayAllFirst,dayAllBoth,dayAtCap:daily.filter(row=>row.done===cap).length,
   noNewStudyDays:daily.filter(row=>!row.missed&&row.new===0).length,
   dayWithBacklog:daily.filter(row=>row.dueAfter>0).length,
   returnDayDue:scenario.miss?daily[scenario.miss[1]+1]?.dueBefore??null:null,
   returnDayBacklog:scenario.miss?daily[scenario.miss[1]+1]?.dueAfter??null:null,
   latestWeekAverageReviews:Math.round(daily.slice(-7).filter(row=>!row.missed).reduce((n,row)=>n+row.done,0)/daily.slice(-7).filter(row=>!row.missed).length*100)/100,
   daily
 }
}
function summary(runs){
 const fields=['introduced','vocabOpened','grammarOpened','both','actualNewPerStudyDay','reviewed','reviewsPerStudyDay','dailyPeakReviews','peakDueBefore','peakBacklogAfter','endBacklog','nextDayDue','endUnattemptedSkills','peakPaused','endPaused','leechEvents','recoveries','maxLate','dayAtCap','noNewStudyDays','dayWithBacklog'];
 const res={runs:runs.length,N:runs[0].N,scenario:runs[0].scenario,maxNew:runs[0].maxNew,adaptive:runs[0].adaptive,recoveryEnabled:runs[0].recoveryEnabled};
 for(const f of fields){const a=runs.map(r=>r[f]);res[f]={mean:Math.round(a.reduce((n,x)=>n+x,0)/a.length*100)/100,min:Math.min(...a),max:Math.max(...a)}}
 for(const f of ['dayAllFirst','dayAllBoth']){const a=runs.map(r=>r[f]).filter(x=>x!==null);res[f]={completedSeeds:a.length,min:a.length?Math.min(...a):null,max:a.length?Math.max(...a):null}}
 if(runs[0].returnDayDue!==null){for(const f of ['returnDayDue','returnDayBacklog']){const a=runs.map(r=>r[f]);res[f]={mean:Math.round(a.reduce((n,x)=>n+x,0)/a.length*100)/100,min:Math.min(...a),max:Math.max(...a)}}}
 return res;
}
const groups=[], details=[];
const outFile=path.join(root,process.env.APP_ORDER==='1'?'simulation-v05-actual-app-order.json':process.env.ACTUAL==='1'?'simulation-v05-actual-grammar.json':process.env.GRAMMAR94==='1'?'simulation-v05-94grammar-sensitivity.json':process.env.MIX==='1'?'simulation-v05-mix-policy.json':process.env.QUICK==='1'?'simulation-v05-quick.json':'simulation-v05-multiseed.json');
// Check dynamic requeue equality for 60 days, including alternation and pause.
for(const scenario of (process.env.QUICK==='1'||process.env.MIX==='1'?[scenarios[2]]:[scenarios[2],scenarios[3],scenarios[4]])) {
 const cohort=process.env.MIX==='1'?mixed:core;
 let a=run(cohort,scenario,8,42,true,60,false,true);
 assert.deepEqual(a,run(cohort,scenario,8,42,true,60,false,false));
}
for(const items of (process.env.MIX==='1'?[mixed]:process.env.QUICK==='1'?[core,mixed]:[core,ready,mixed])){
 for(const scenario of scenarios){
  if(process.env.MIX==='1'&&!(process.env.ACTUAL==='1'||process.env.GRAMMAR94==='1'?['pause85']:['random85','pause85']).includes(scenario.id))continue;
  if(items!==core&&!['perfect','random85','pause85','alternate'].includes(scenario.id))continue;
  for(const n of process.env.MIX==='1'?[2,5,8]:[2,5,6,8]){
   const seeds=scenario.alternate||scenario.p===1?[42]:seedList;
   const runs=seeds.map(seed=>run(items,scenario,n,seed));
   groups.push(summary(runs));details.push(...runs);
   if(process.env.QUICK==='1')fs.writeFileSync(path.join(root,'simulation-v05-checkpoint.json'),JSON.stringify(groups,null,2));
  }
 }
 for(const scenario of process.env.MIX==='1'?[]:scenarios.filter(s=>['random85','pause85','alternate'].includes(s.id))){
   let n=8; const seeds=scenario.alternate?[42]:seedList;
   const runs=seeds.map(seed=>run(items,scenario,n,seed,true,365,true));
   groups.push(summary(runs));details.push(...runs);
   if(process.env.QUICK==='1')fs.writeFileSync(path.join(root,'simulation-v05-checkpoint.json'),JSON.stringify(groups,null,2));
 }
}
const metadata={appOrder:process.env.APP_ORDER==='1',grammarCount:grammarSynthetic.length,grammarSource:grammarArray?'actual HSK4 grammar.json entries in file order':'synthetic placeholder grammar for sensitivity',grammarIds:grammarSynthetic.map(w=>w.id),variant:process.env.MIX==='1'?'grammar interleave 1 after 5 ranked vocab; opt-ins first; only unseen ordering changed':'baseline',start:'2027-01-01',studyCalendar:'365 days, UTC',scheduler:'v0.4 Engine.queue/apply/release/parse; copied baseline',vocabulary:{hsk4Total:1000,matched:904,pending:96},perDay:{dailyReviewCap:35,dailyNewCaps:[2,5,6,8],recoverAtStartMax:3},seeds:seedList,assumptions:['Each attended day completes exact scheduler plan; all attempts count toward 35.', 'Recovery is an explicit user action before daily queue; simulated user recovers up to 3 paused skills regardless of difficulty, so this is optimistic about compliance.', 'Random correctness is independent uniform Bernoulli; real retention varies with review delay and learner. Alternation deliberately adversarial per skill, not estimated user ability.', 'Any failure resets streak and may suspend by unchanged leech logic.', grammarArray?'Mixed cohort uses actual HSK4 grammar.json entries in file order, but independent same correctness parameters; this validates load/ordering, not official status or pedagogical equivalence. No lower-level opt-in reviews included.':'Mixed cohort appends '+grammarCount+' synthetic grammar lessons with no SUBTLEX rank, exactly as an unranked HSK4 item; these are not verified official lessons. Grammar and vocabulary share 35 attempts/day and new cap. Natural queue ranks grammar behind ranked vocabulary; this can starve grammar until vocabulary is opened. No lower-level opt-in reviews included.', 'All-1000 cohort treats 96 pending as hypothetical ready, not validated data.', 'Completed seeds reflect first introduction and both skills attempted, not mastery.', 'Adaptive scenario is hypothetical comparator not yet implemented; retains 5-review buffer based on due+second at day start.']};
fs.writeFileSync(outFile,JSON.stringify({metadata,groups,runs:details.map(({daily,...r})=>r)},null,2)+'\n');
const report=groups.filter(g=>(g.N===1000||process.env.MIX==='1')&&!g.adaptive&&[2,5,8].includes(g.maxNew)).map(g=>({case:g.scenario,newCap:g.maxNew,opened:g.introduced.mean,actual:g.actualNewPerStudyDay.mean,peak:g.dailyPeakReviews.max,backlog:g.endBacklog.mean,peakBacklog:g.peakBacklogAfter.max,paused:g.endPaused.mean,recovery:g.recoveries.mean,finish:g.dayAllFirst.completedSeeds===g.runs?g.dayAllFirst.max:'not all',capDays:g.dayAtCap.mean}));
console.table(report);
console.table(groups.filter(g=>g.N===1000&&g.adaptive).map(g=>({case:g.scenario,newCap:g.maxNew,opened:g.introduced.mean,backlog:g.endBacklog.mean,peakBacklog:g.peakBacklogAfter.max,paused:g.endPaused.mean,recovery:g.recoveries.mean,capDays:g.dayAtCap.mean})));
