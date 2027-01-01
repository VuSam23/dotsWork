// Hanzi Lab v0.6: legacy engine retained as strict migration and bookkeeping.

const LegacyEngine=(()=>{
 const gaps=[1,3,7,14,30,60,120],modes=['listening','production'],day=86400000
 const iso=ms=>{let d=new Date(ms);return [d.getFullYear(),String(1+d.getMonth()).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-')}
 const isCore=w=>w?.hsk30_level===4
 const isOpted=(s,id)=>Boolean(s.records[id]||s.enrolled?.includes(id))
 const enroll=(s,id)=>{if(!s.enrolled.includes(id))s.enrolled.push(id)}
 const fresh=()=>({schema_version:'0.4.0',saved:[],id:'v_anpai_01',mode:'cards',records:{},rate:1,daily_review_cap:35,daily_new_cap:2,days:{},reviews:{},enrolled:[]})
 function budget(s,now=Date.now()){
  const log=s.days[iso(now)]||{count:0,introduced:[],released:0}
  return {log,left:Math.max(0,s.daily_review_cap-log.count),newLeft:Math.max(0,s.daily_new_cap-log.introduced.length)}
 }
 function check(s,id,m,now=Date.now()){
  const c=s.records[id]?.[m],b=budget(s,now)
  if(!modes.includes(m))return 'Chọn kỹ năng để ôn.'
  if(c?.leech)return 'Hãy xem lại mục này trong Tiến độ trước khi ôn tiếp.'
  if(!b.left)return 'Đã đạt trần hôm nay. Bạn vẫn có thể xem thẻ và nghe lại.'
  if(c?.due>now)return 'Chưa đến hạn. Có thể tự luyện mà không đổi lịch.'
  if(!s.records[id]&&!b.newLeft)return 'Đã đủ số mục mới hôm nay. Hãy ôn các mục đã học.'
  return ''
 }
 function apply(s,id,m,result,now=Date.now()){
  const why=check(s,id,m,now)
  if(why)return why
  if(!['pass','fail','hint'].includes(result))return 'Kết quả không hợp lệ.'
  let {log}=budget(s,now)
  if(!s.records[id])log.introduced.push(id)
  log.count++;s.days[iso(now)]=log
  const rec=s.records[id]??={}
  const c=rec[m]??={attempts:0,correct:0,streak:0,recent:[]}
  c.attempts++
  if(result==='pass'){c.correct++;c.streak++}else c.streak=0
  c.recent=[...c.recent,result].slice(-6)
  c.leech=c.recent.slice(-4).join(',')==='fail,fail,fail,fail'||(c.recent.length===6&&c.recent.filter(x=>x==='fail').length>=3)
  c.last=now;c.due=now+gaps[Math.max(0,Math.min(c.streak-1,gaps.length-1))]*day
  return ''
 }
 function release(s,id,m,now=Date.now()){
  const c=s.records[id]?.[m]
  if(!c?.leech)return 'Kỹ năng không đang tạm dừng.'
  const {log}=budget(s,now)
  if((log.released||0)>=3)return 'Đã khôi phục 3 kỹ năng hôm nay. Hãy tiếp tục ngày mai.'
  c.recent=[];c.leech=false;c.streak=0;c.due=Math.max(c.last+day,now)
  log.released=(log.released||0)+1;s.days[iso(now)]=log
  return ''
 }
 function queue(s,items,now=Date.now(),coreOnly=false){
  const due=[],paused=[],unseen=[],second=[]
  for(const w of items){
   const r=s.records[w.id]
   if(!r){if(!coreOnly||isCore(w)||isOpted(s,w.id))unseen.push(w);continue}
   for(const mode of modes){
    const c=r[mode],entry={w,mode,c}
    if(!c)second.push(entry)
    else if(c.leech)paused.push(entry)
    else if(c.due<=now)due.push(entry)
   }
  }
  const rank=w=>w.tier1?.subtlex_rank??1e9
  due.sort((a,b)=>Math.floor((now-b.c.due)/day)-Math.floor((now-a.c.due)/day)||rank(a.w)-rank(b.w)||a.c.due-b.c.due)
  unseen.sort((a,b)=>Number(isOpted(s,b.id))-Number(isOpted(s,a.id))||(a.simOrder??rank(a))-(b.simOrder??rank(b)))
  const b=budget(s,now)
  const upcoming=[...due,...second]
  if(upcoming.length<b.left&&b.newLeft>0){
   for(const w of unseen.slice(0,b.newLeft))for(const mode of modes)upcoming.push({w,mode})
  }
  return {due,paused,second,plan:upcoming.slice(0,b.left),...b}
 }
 function parse(input,known,reviewable,legacy=false){
  const assert=ok=>{if(!ok)throw Error('Hồ sơ sai phiên bản, cấu trúc hoặc chứa ID không hợp lệ.')}
  const obj=x=>x&&typeof x==='object'&&!Array.isArray(x)
  const num=(x,min=0,max=1e8)=>Number.isSafeInteger(x)&&x>=min&&x<=max
  const keys=(v,a)=>obj(v)&&Object.keys(v).every(k=>a.includes(k))
  assert(obj(input))
  const defaults=fresh()
  const old=legacy&&input.schema_version===undefined
  const v03=input.schema_version==='0.3.0'
  assert(old||v03||input.schema_version===defaults.schema_version)
  assert(keys(input,Object.keys(defaults)))
  const v=old||v03?{...defaults,...input,schema_version:defaults.schema_version}:input
  assert(known.has(v.id)&&['cards','talk',...modes].includes(v.mode)&&[.7,.85,1,1.15,1.3].includes(v.rate))
  assert(num(v.daily_review_cap,1,200)&&num(v.daily_new_cap,0,50))
  assert(Array.isArray(v.saved)&&v.saved.every(id=>known.has(id))&&new Set(v.saved).size===v.saved.length)
  assert(obj(v.records)&&obj(v.days)&&obj(v.reviews))
  assert(Array.isArray(v.enrolled)&&v.enrolled.every(id=>known.has(id))&&new Set(v.enrolled).size===v.enrolled.length)
  for(const [id,r] of Object.entries(v.reviews)){
   assert(reviewable.has(id)&&keys(r,['vi','hv','trad','choice','at','py']))
   assert(typeof r.vi==='string'&&r.vi.trim()&&r.vi.length<=1000&&typeof r.hv==='string'&&r.hv.length<=120&&typeof r.trad==='string'&&r.trad.length<=40&&typeof r.py==='string'&&r.py.length<=100&&num(r.at,1,9e12)&&num(r.choice,-1,9999999))
  }
  for(const [id,rec] of Object.entries(v.records)){
   assert(known.has(id)&&keys(rec,modes)&&Object.keys(rec).length)
   for(const c of Object.values(rec)){
    assert(keys(c,['last','due','attempts','correct','streak','leech','recent']))
    if(old){c.recent=[];c.leech=false}
    assert(num(c.last,1,9e12)&&num(c.due,c.last,9e12)&&num(c.attempts,1)&&num(c.correct,0,c.attempts)&&num(c.streak,0,c.correct))
    assert(typeof c.leech==='boolean'&&Array.isArray(c.recent)&&c.recent.length<=Math.min(6,c.attempts)&&c.recent.every(x=>['pass','fail','hint'].includes(x)))
    if(old&&iso(c.last)===iso(Date.now())){
     let log=v.days[iso(c.last)]??={count:0,introduced:[]}
     log.count++
     if(c.attempts===1&&!log.introduced.includes(id))log.introduced.push(id)
    }
   }
  }
  for(const [date,d] of Object.entries(v.days)){
   assert(/^\d{4}-\d\d-\d\d$/.test(date)&&iso(Date.parse(date+'T12:00:00'))===date&&keys(d,['count','introduced','released'])&&num(d.count,0,200))
   assert(d.released===undefined||num(d.released,0,3))
   assert(Array.isArray(d.introduced)&&d.introduced.length<=d.count&&d.introduced.every(id=>known.has(id)&&v.records[id])&&new Set(d.introduced).size===d.introduced.length)
  }
  return v
 }
 return {gaps,modes,iso,day,fresh,budget,check,apply,queue,release,parse,isCore,isOpted,enroll}
})()


// Official pinned ts-fsrs 6.0.1 UMD is loaded before this script.
// Browser engine: FSRS-7 both skills. All reviews are explicit actual events;
// legacy card aggregates are never reconstructed into fictitious FSRS logs.
const Engine=(()=>{
 'use strict';
 const Old=LegacyEngine;
 const vendor=typeof module!=='undefined'&&module.exports?require('./vendor-fsrs-6.0.1.js'):globalThis.FSRS;
 const config=Object.freeze({version:'FSRS-7',desiredRetention:.9,enableShortTerm:true,learningSteps:[],relearningSteps:[],enableFuzz:false,maximumInterval:36500,allowModelOverride:false});
 const presets=Object.freeze({light:35,standard:60,accelerated:80});
 const presetOf=cap=>Object.entries(presets).find(([,value])=>value===cap)?.[0]||'custom';
 const clone=x=>JSON.parse(JSON.stringify(x));
 const assertValid=ok=>{if(!ok)throw Error('Hồ sơ FSRS sai cấu trúc hoặc không nhất quán.')}
 const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
 const isObj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x)&&Object.getPrototypeOf(x)!==null;
 const only=(o,keys)=>isObj(o)&&Object.keys(o).every(k=>keys.includes(k));
 const exact=(o,keys)=>only(o,keys)&&keys.every(k=>own(o,k));
 const ms=(v,min=1)=>Number.isSafeInteger(v)&&v>=min&&v<=9e12;
 const int=(v,min=0,max=1e8)=>Number.isSafeInteger(v)&&v>=min&&v<=max;
 const finite=(v,min=0,max=1e12)=>typeof v==='number'&&Number.isFinite(v)&&v>=min&&v<=max;
 const enumResult=['pass','fail','hint'];
 const modes=Old.modes;
 const oldKeys=Object.keys(Old.fresh());
 const baseSkillKeys=['last','due','attempts','correct','streak','leech','recent'];
 const cardKeys=['stability','stabilityFast','difficulty','dueAt','lastReviewAt','state','scheduleStatus','cardId','reps','lapses','scheduledDays','learningStep'];
 const revlogKeys=['stability','stabilityFast','difficulty','dueAt','lastReviewAt','reviewTime','scheduleStatus','rating','state','cardId','scheduledDays','learningStep'];
 const oldSources=['0.2-unversioned','0.3.0','0.4.0','0.5.0'];
 const skillVersion='both_skills_v1';
 const resultMap=Object.freeze({fail:1,hint:1,pass:3}); // verified against vendor enum at boot
 let scheduler;
 const ready=Promise.resolve().then(async()=>{
  if(!vendor||typeof vendor.DefaultScheduler!=='function'||vendor.Rating?.Again!==resultMap.fail||vendor.Rating?.Good!==resultMap.pass)throw Error('Thiếu thư viện FSRS-7 chính thức.');
  scheduler=await vendor.DefaultScheduler({...config,learningSteps:[],relearningSteps:[]});
  if(!Object.values(scheduler.config.desiredRetention).every(n=>n===.9))throw Error('Cấu hình FSRS không đúng mục tiêu ghi nhớ.');
  return true;
 });
 ready.catch(()=>{}); // boot handles this same rejection; avoid early unhandled rejection noise
 const baseMigration=(source,pending=[])=>({source_schema:source,policy:'preserve_due_until_first_real_fsrs_review',legacy_pending:pending,fsrs_cards:{},per_review_log:[]});
 const learning=(cap,preserve)=>({preset:presetOf(cap),target_retention:.9,preserve_legacy_cap:preserve,skill_tier_version:skillVersion});
 function fresh(){
  const s=Old.fresh();s.schema_version='0.6.0';s.daily_review_cap=60;
  return {...s,migration:baseMigration('new'),learning_policy:learning(60,false)};
 }
 function configureLimits(p,cap,newCap){
  if(!int(cap,1,200)||!int(newCap,0,50))return 'Chọn trần 1–200 và mục mới 0–50.';
  p.daily_review_cap=cap;p.daily_new_cap=newCap;p.learning_policy.preset=presetOf(cap);return '';
 }
 function migrate(input,known,reviewable){
  const x=clone(input);
  assertValid(isObj(x));
  const source=own(x,'schema_version')?x.schema_version:'0.2-unversioned';
  assertValid(oldSources.includes(source));
  // A real legacy browser profile must contain its core state, not an
  // arbitrary empty object that would silently become a fresh profile.
  assertValid(['id','mode','saved','records','rate'].every(k=>own(x,k)));
  if(source!=='0.2-unversioned')assertValid(['daily_review_cap','daily_new_cap','days','reviews'].every(k=>own(x,k)));
  if(source==='0.4.0'||source==='0.5.0')assertValid(own(x,'enrolled'));
  if(source==='0.5.0')x.schema_version='0.4.0';
  // Old parser validates IDs and record shape. v0.2 has no review log;
  // defaults are the historical old defaults, not new-profile defaults.
  const s=Old.parse(x,known,reviewable,true);
  const pending=[];
  for(const [id,r] of Object.entries(s.records))for(const mode of modes)if(r[mode])pending.push({id,mode});
  return {...s,schema_version:'0.6.0',migration:baseMigration(source,pending),learning_policy:learning(s.daily_review_cap,true)};
 }
 function canonicalDate(raw,nullable=false){
  if(nullable&&raw===null)return null;
  assertValid(typeof raw==='string');
  const d=new Date(raw);
  assertValid(ms(+d)&&d.toISOString()===raw);
  return d;
 }
 function reviveCard(raw){
  assertValid(exact(raw,cardKeys));
  const card={...raw,dueAt:canonicalDate(raw.dueAt),lastReviewAt:canonicalDate(raw.lastReviewAt)};
  assertValid(finite(card.stability,Number.MIN_VALUE)&&finite(card.stabilityFast,Number.MIN_VALUE)&&finite(card.difficulty,1,10)&&finite(card.scheduledDays)&&int(card.learningStep,0,1e6)&&int(card.reps,1)&&int(card.lapses,0,card.reps)&&int(card.state,1,3));
  assertValid((card.state===2?card.scheduleStatus==='review':['learning','relearning'].includes(card.scheduleStatus))&&typeof card.cardId==='string'&&+card.dueAt>=+card.lastReviewAt);
  // Date arithmetic must agree with the stored interval to within millisecond rounding.
  assertValid(Math.abs((+card.dueAt-+card.lastReviewAt)-card.scheduledDays*Old.day)<=2);
  return card;
 }
 function validLegacyBefore(c){
  if(c===null)return true;
  return exact(c,baseSkillKeys)&&ms(c.last)&&ms(c.due,c.last)&&int(c.attempts,1)&&int(c.correct,0,c.attempts)&&int(c.streak,0,c.correct)&&typeof c.leech==='boolean'&&Array.isArray(c.recent)&&c.recent.length<=Math.min(6,c.attempts)&&c.recent.every(x=>enumResult.includes(x))
 }
 function apply(profile,id,mode,result,now=Date.now()){
  if(!scheduler)return 'FSRS đang khởi động; chưa ghi lượt ôn.';
  const lock=Old.check(profile,id,mode,now);if(lock)return lock;
  if(!own(resultMap,result)||!ms(now))return 'Kết quả không hợp lệ.';
  const prior=profile.migration.fsrs_cards[id]?.[mode];
  const legacyBefore=profile.records[id]?.[mode]?clone(profile.records[id][mode]):null;
  let update,stored,due;
  try{
   const card=prior?reviveCard(prior):scheduler.newCard({now:new Date(now),cardId:id+':'+mode});
   update=scheduler.review({card,grade:resultMap[result],now:new Date(now)});
   stored=clone(update.card);due=update.card.dueAt.getTime();
   if(!ms(due,now)||update.card.cardId!==id+':'+mode||+update.card.lastReviewAt!==now)throw Error('Lịch không hợp lệ');
   reviveCard(stored);
  }catch{return 'Không tính được lịch FSRS. Lượt ôn và hồ sơ chưa thay đổi.'}
  const err=Old.apply(profile,id,mode,result,now);if(err)return err;
  (profile.migration.fsrs_cards[id]??={})[mode]=stored;
  profile.records[id][mode].due=due;
  profile.migration.legacy_pending=profile.migration.legacy_pending.filter(x=>x.id!==id||x.mode!==mode);
  // Compact real review evidence (response/grade/time/mode/id); older backup
  // full official revlogs are retained exactly. The complete current FSRS
  // card is still stored, and legacy aggregates are preserved once per skill.
  profile.migration.per_review_log.push({id,mode,at:now,grade:resultMap[result],response:result,...(prior?{}:{cold_start:true,legacy_before:legacyBefore})});
  return '';
 }
 function predictedRecall(profile,id,mode,now=Date.now()){
  if(!scheduler)return null;
  const raw=profile.migration.fsrs_cards[id]?.[mode];if(!raw)return null;
  try{const c=reviveCard(raw),at=new Date(now);
   if(at<c.lastReviewAt)return null;
   const r=scheduler.model.forgettingCurve(c,scheduler.chrono.difference(c.lastReviewAt,at));
   return finite(r,0,1)?r:null;
  }catch{return null}
 }
 function validRevlog(raw,log,key,priorAt){
  assertValid(exact(raw,revlogKeys));
  assertValid(raw.cardId===key&&raw.rating===log.grade&&+canonicalDate(raw.reviewTime)===log.at);
  canonicalDate(raw.dueAt);
  const prior=canonicalDate(raw.lastReviewAt,true);
  assertValid(priorAt===null?prior===null:prior!==null&&+prior===priorAt);
  assertValid(finite(raw.stability)&&finite(raw.stabilityFast)&&finite(raw.difficulty,0,10)&&finite(raw.scheduledDays)&&int(raw.learningStep,0,1e6)&&int(raw.state,0,3)&&(raw.state===0?raw.scheduleStatus==='new':raw.state===2?raw.scheduleStatus==='review':['learning','relearning'].includes(raw.scheduleStatus)));
 }
 function parseNew(input,known,reviewable){
  const x=clone(input);
  assertValid(exact(x,[...oldKeys,'migration','learning_policy'])&&x.schema_version==='0.6.0');
  const base=Object.fromEntries(oldKeys.map(k=>[k,k==='schema_version'?'0.4.0':x[k]]));
  Old.parse(base,known,reviewable,false);
  const m=x.migration,l=x.learning_policy;
  assertValid(exact(m,['source_schema','policy','legacy_pending','fsrs_cards','per_review_log'])&&[...oldSources,'new'].includes(m.source_schema)&&m.policy==='preserve_due_until_first_real_fsrs_review'&&Array.isArray(m.legacy_pending)&&isObj(m.fsrs_cards)&&Array.isArray(m.per_review_log));
  assertValid(only(l,['preset','target_retention','preserve_legacy_cap','skill_tier_version','top_n','production_enabled'])&&['light','standard','accelerated','custom'].includes(l.preset)&&l.target_retention===.9&&typeof l.preserve_legacy_cap==='boolean'&&typeof l.skill_tier_version==='string');
  if(own(l,'production_enabled'))assertValid(Array.isArray(l.production_enabled)&&l.production_enabled.every(id=>known.has(id))&&new Set(l.production_enabled).size===l.production_enabled.length);
  if(own(l,'top_n'))assertValid([300,400].includes(l.top_n));
  // Retire offline experimental tier metadata; both skills always queued.
  x.learning_policy=learning(x.daily_review_cap,l.preserve_legacy_cap);
  const pending=new Set(),cardMap=new Map();
  for(const v of m.legacy_pending){
   assertValid(exact(v,['id','mode'])&&known.has(v.id)&&modes.includes(v.mode)&&x.records[v.id]?.[v.mode]&&!m.fsrs_cards[v.id]?.[v.mode]);
   const key=v.id+':'+v.mode;assertValid(!pending.has(key));pending.add(key);
  }
  if(m.source_schema==='new')assertValid(!pending.size);
  for(const [id,r] of Object.entries(m.fsrs_cards)){
   assertValid(known.has(id)&&only(r,modes)&&Object.keys(r).length>0);
   for(const [mode,raw] of Object.entries(r)){
    const c=reviveCard(raw),key=id+':'+mode,baseRec=x.records[id]?.[mode];
    assertValid(baseRec&&c.cardId===key&&+c.lastReviewAt===baseRec.last&&!pending.has(key));
    if(+c.dueAt!==baseRec.due){
      // The actual release action intentionally overrides effective due without
      // altering FSRS memory; older candidate backups store the daily count,
      // not a separate per-skill release history. Only accept a reset skill
      // with a plausible post-review release day that carries a release count.
      assertValid(!baseRec.leech&&baseRec.streak===0&&baseRec.recent.length===0&&baseRec.due>=baseRec.last+Old.day);
      assertValid(Object.entries(x.days).some(([date,day])=>day.released>0&&date>=Old.iso(baseRec.last)&&date<=Old.iso(baseRec.due)));
    }
    cardMap.set(key,{card:c,base:baseRec});
   }
  }
  const counts=new Map();
  for(const r of m.per_review_log){
   assertValid(only(r,['id','mode','at','grade','response','revlog','cold_start','legacy_before'])&&known.has(r.id)&&modes.includes(r.mode)&&ms(r.at)&&own(resultMap,r.response)&&r.grade===resultMap[r.response]);
   const key=r.id+':'+r.mode;assertValid(cardMap.has(key));
   const prior=counts.get(key);
   if(!prior){
     assertValid(r.cold_start===true&&own(r,'legacy_before')&&validLegacyBefore(r.legacy_before));
     if(r.legacy_before){assertValid(m.source_schema!=='new'&&r.legacy_before.due<=r.at)}
     if(own(r,'revlog'))validRevlog(r.revlog,r,key,null);
     counts.set(key,{n:1,passes:Number(r.response==='pass'),at:r.at,legacy:r.legacy_before});
   }else{
     assertValid(!own(r,'cold_start')&&!own(r,'legacy_before')&&prior.at<r.at);
     if(own(r,'revlog'))validRevlog(r.revlog,r,key,prior.at);
     prior.n++;prior.passes+=Number(r.response==='pass');prior.at=r.at;
   }
  }
  for(const [key,{card:c,base}] of cardMap){
   const count=counts.get(key);assertValid(count&&count.at===base.last&&count.n===c.reps&&base.attempts===count.n+(count.legacy?.attempts||0)&&base.correct===count.passes+(count.legacy?.correct||0));
  }
  for(const [id,r] of Object.entries(x.records))for(const mode of Object.keys(r))assertValid(pending.has(id+':'+mode)||cardMap.has(id+':'+mode));
  return x;
 }
 function parse(input,known,reviewable,legacy=false){
  // All supported old versions accepted in explicit import as well as old
  // localStorage. Unsupported future schema or malformed backup rejected.
  assertValid(isObj(input));
  if(input.schema_version==='0.6.0')return parseNew(input,known,reviewable);
  return migrate(input,known,reviewable);
 }
 return {...Old,fresh,parse,apply,predictedRecall,ready,config,presets,presetOf,configureLimits};
})();
if(typeof module!=='undefined')module.exports=Engine;
