'use strict';
const assert=require('node:assert/strict'),path=require('node:path');
const dist=path.resolve(process.argv[2]||path.join(__dirname,'dist'));
const E=require(path.join(dist,'scheduler.js')),Old=require('./legacy-engine.cjs'),Vendor=require(path.join(dist,'vendor-fsrs-6.0.1.js'));
const t=Date.UTC(2027,0,1,12),id='v_anpai_01',mode='listening',day=86400000;
const known=new Set([id,'g_jishi_ye_01','v_hsk25_1020','v_a','v_b','v_c','v_d','v_lower']),reviewable=new Set([...known].filter(x=>!x.startsWith('g_')));
const clone=x=>JSON.parse(JSON.stringify(x));
async function main(){
 await E.ready;const official=await Vendor.DefaultScheduler({...E.config,learningSteps:[],relearningSteps:[]});
 assert(Object.values(official.config.desiredRetention).every(x=>x===.9));
 const p=E.fresh();assert.equal(p.schema_version,'0.6.0');assert.equal(p.daily_review_cap,60);assert.equal(p.learning_policy.preset,'standard');assert.equal(p.daily_new_cap,2);
 assert.deepEqual(E.parse(clone(p),known,reviewable),p);
 for(const cap of [35,60,80,51]){assert.equal(E.configureLimits(p,cap,2),'');assert.equal(p.daily_review_cap,cap);assert.equal(p.learning_policy.preset,E.presetOf(cap));assert.deepEqual(E.parse(clone(p),known,reviewable),p)}
 assert(E.configureLimits(p,201,2));assert(E.configureLimits(p,35,-1));
 const old=Old.fresh();old.daily_review_cap=51;old.daily_new_cap=3;old.saved.push(id,'g_jishi_ye_01');old.enrolled.push('v_lower');
 assert.equal(Old.apply(old,id,mode,'pass',t),'');assert.equal(Old.apply(old,id,'production','fail',t),'');assert.equal(Old.apply(old,'g_jishi_ye_01','production','pass',t),'');
 old.reviews.v_hsk25_1020={vi:'cõng',hv:'bối',trad:'背',choice:0,at:t,py:'bēi'};
 const original=clone(old);
 for(const version of ['0.3.0','0.4.0','0.5.0']){
  const legacy=clone(old);legacy.schema_version=version;if(version==='0.3.0')delete legacy.enrolled;
  const out=E.parse(legacy,known,reviewable);
  assert.equal(out.schema_version,'0.6.0');assert.equal(out.daily_review_cap,51);assert.equal(out.daily_new_cap,3);assert.equal(out.learning_policy.preset,'custom');assert.equal(out.migration.legacy_pending.length,3);
  for(const k of ['records','reviews','days','saved'])assert.deepEqual(out[k],old[k]);
  assert.deepEqual(out.enrolled,version==='0.3.0'?[]:old.enrolled);assert.deepEqual(out.migration.fsrs_cards,{});assert.deepEqual(out.migration.per_review_log,[]);
  assert.deepEqual(E.parse(clone(out),known,reviewable),out);
 }
 assert.deepEqual(old,original);
 const old2={id,mode:'cards',saved:[id],records:{[id]:{listening:{attempts:4,correct:3,streak:2,last:t,due:t+3*day}}},rate:1};
 const m2=E.parse(old2,known,reviewable);assert.equal(m2.records[id][mode].attempts,4);assert.equal(m2.records[id][mode].due,t+3*day);assert.equal(m2.daily_review_cap,35);assert.equal(m2.migration.legacy_pending.length,1);
 const migrated=E.parse(old,known,reviewable),legacyDue=old.records[id][mode].due;
 assert.equal(E.predictedRecall(migrated,id,mode,t),null);
 const pre=clone(migrated);assert(E.apply(migrated,id,mode,'pass',t+1));assert.deepEqual(migrated,pre);
 const cold=official.review({card:official.newCard({now:new Date(legacyDue),cardId:id+':'+mode}),grade:Vendor.Rating.Good,now:new Date(legacyDue)});
 assert.equal(E.apply(migrated,id,mode,'pass',legacyDue),'');
 assert.equal(migrated.records[id][mode].due,+cold.card.dueAt);assert.deepEqual(migrated.migration.fsrs_cards[id][mode],clone(cold.card));assert.equal(migrated.records[id][mode].attempts,2);
 assert.equal(migrated.migration.per_review_log.length,1);assert.deepEqual(migrated.migration.per_review_log[0].legacy_before,old.records[id][mode]);
 assert.equal(migrated.migration.legacy_pending.length,2);
 assert(Number.isFinite(E.predictedRecall(migrated,id,mode,legacyDue+day)));
 // Full original official revlog from prior adapter allowed, retained exactly.
 migrated.migration.per_review_log[0].revlog=clone(cold.revlog);
 const imported=E.parse(clone(migrated),known,reviewable);assert.deepEqual(imported,migrated);
 const due=imported.records[id][mode].due,card={...cold.card};
 const next=official.review({card,grade:Vendor.Rating.Again,now:new Date(due)});
 assert.equal(E.apply(imported,id,mode,'hint',due),'');assert.equal(imported.records[id][mode].due,+next.card.dueAt);assert.equal(imported.migration.per_review_log.at(-1).grade,Vendor.Rating.Again);assert.equal(imported.migration.fsrs_cards[id][mode].reps,2);
 assert.deepEqual(imported.migration.per_review_log[0].revlog,clone(cold.revlog));assert(!Object.hasOwn(imported.migration.per_review_log[1],'revlog'));
 assert.deepEqual(E.parse(clone(imported),known,reviewable),imported);
 // New FSRS reviews independent. Both skills enabled immediately, no tier.
 const a=E.fresh();const items=[{id,hsk30_level:4},{id:'g_jishi_ye_01',hsk30_level:4},{id:'v_lower',hsk30_level:1}];
 assert.deepEqual(E.queue(a,items,t,true).plan.map(({w,mode})=>[w.id,mode]),[[id,'listening'],[id,'production'],['g_jishi_ye_01','listening'],['g_jishi_ye_01','production']]);
 assert.equal(E.apply(a,id,'listening','pass',t),'');assert.equal(E.apply(a,id,'production','pass',t),'');assert.notEqual(a.migration.fsrs_cards[id].listening.cardId,a.migration.fsrs_cards[id].production.cardId);
 assert.equal(a.records[id].listening.attempts,1);assert.equal(a.records[id].production.attempts,1);
 // release cap and actual FSRS memory preservation; effective due may differ.
 const lee=E.fresh();E.configureLimits(lee,80,10);
 for(const k of ['v_a','v_b','v_c','v_d']){
   let at=t;for(let i=0;i<4;i++){assert.equal(E.apply(lee,k,mode,'fail',at),'');at=lee.records[k][mode].due;}
   assert(lee.records[k][mode].leech);
 }
 const snapshot=clone(lee.migration.fsrs_cards),when=t+2*day;
 for(const k of ['v_a','v_b','v_c'])assert.equal(E.release(lee,k,mode,when),'');
 assert(E.release(lee,'v_d',mode,when));assert(lee.records.v_d.listening.leech);
 assert.deepEqual(lee.migration.fsrs_cards,snapshot);assert.equal(lee.migration.per_review_log.length,16);
 assert.deepEqual(E.parse(clone(lee),known,reviewable),lee);
 assert.equal(E.apply(lee,'v_a',mode,'pass',lee.records.v_a.listening.due),'');assert.equal(lee.migration.fsrs_cards.v_a.listening.reps,5);
 assert.deepEqual(E.parse(clone(lee),known,reviewable),lee);
 // Daily cap and new limit block without mutating FSRS or logs.
 const capped=E.fresh();E.configureLimits(capped,1,1);assert.equal(E.apply(capped,id,mode,'pass',t),'');
 const before=clone(capped);assert(E.apply(capped,id,'production','pass',t));assert.deepEqual(capped,before);
 // Reject corrupt IDs/versions/card shape/event counts/actual grades/aggregates.
 const badFns=[
  q=>q.schema_version='9.0.0',q=>q.schema_version=null,q=>q.foo=1,
  q=>q.records.bad={listening:q.records[id][mode]},q=>q.migration.fsrs_cards[id][mode].dueAt='Invalid',
  q=>q.migration.fsrs_cards[id][mode].difficulty=11,q=>q.migration.fsrs_cards[id][mode].stability=0,
  q=>q.migration.fsrs_cards[id][mode].cardId='wrong:mode',
  q=>q.migration.fsrs_cards[id][mode].scheduledDays+=1,
  q=>q.migration.per_review_log.pop(),q=>q.migration.per_review_log[0].grade=2,
  q=>q.migration.per_review_log[0].legacy_before.attempts=100,
  q=>q.migration.per_review_log[0].revlog.rating=1,
  q=>q.records[id][mode].attempts+=1,q=>q.records[id][mode].correct+=1,
  q=>q.records[id][mode].due+=day,q=>q.learning_policy.target_retention=.8,
 ];
 for(const [index,bad] of badFns.entries()){let x=clone(imported);bad(x);assert.throws(()=>E.parse(x,known,reviewable),"malformed variant "+index)}
 for(const bad of [{...old,schema_version:'7.0'},{...old,private_extra:true},{...old,records:{bad:old.records[id]}},{...old,days:{bad:{count:1,introduced:[]}}}])assert.throws(()=>E.parse(bad,known,reviewable));
 assert.throws(()=>E.parse({},known,reviewable));assert.throws(()=>E.parse(null,known,reviewable));
 console.log('PASS official UMD ts-fsrs 6.0.1/FSRS-7, retention=.90, 60 default, presets+custom, strict legacy+new backups, due preservation, actual compact logs, full imported revlog untouched, malformed rejected, both skills, cap+leech/release, exact due math');
}
main().catch(e=>{console.error(e);process.exitCode=1});
