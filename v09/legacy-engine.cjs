
const Engine=(()=>{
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
if(typeof module!=='undefined')module.exports=Engine
