// Historical regression: v0.4 fixed-interval scheduler snapshot; live FSRS tests are in v09/test-fsrs-web.cjs.
const assert=require('node:assert/strict'),E=require('./v05/scheduler-v04.js'),fs=require('fs')
const start=Date.UTC(2026,0,1,6),d=E.day,id='v_anpai_01',m='listening'
const get=(a)=>JSON.parse(fs.readFileSync('dist/hsk/'+a+'.json'))
const list=get('vocab_master'),gram=get('grammar_master'),known=new Set([...list,...gram].map(x=>x.id)),ids=new Set(list.map(x=>x.id))
const parse=(s,old=false)=>E.parse(JSON.parse(JSON.stringify(s)),known,ids,old)
let s=E.fresh(),t=start
for(let i=0;i<9;i++){
 assert.equal(E.apply(s,id,m,'pass',t),'')
 const c=s.records[id][m]
 assert.equal((c.due-t)/d,[1,3,7,14,30,60,120,120,120][i])
 assert(E.apply(s,id,m,'pass',t+5000))
 t=c.due
}
assert.equal(s.records[id].production,undefined)
assert.deepEqual(parse(s),s)
for(const [pattern,leech] of [['ffff',true],['pfpfpf',true],['fhfhfp',true],['pfpfpp',false],['hhhhhh',false]]){
 let a=E.fresh()
 for(const [i,r] of [...pattern].entries()){
  assert.equal(E.apply(a,id,m,{p:'pass',f:'fail',h:'hint'}[r],start+d*150*i),'')
 }
 assert.equal(a.records[id][m].leech,leech)
 if(leech){
  assert(E.check(a,id,m,start+1000*d))
  assert(!E.check(a,id,'production',start+1000*d))
  E.release(a,id,m,start+1000*d)
  assert(!E.check(a,id,m,start+1000*d))
 }
}
const a=E.fresh()
a.daily_new_cap=50
for(let j=0;j<35;j++)assert(!E.apply(a,list[j].id,m,'pass',start))
assert(E.apply(a,list[35].id,m,'pass',start))
assert.equal(E.budget(parse(a),start).left,0)
assert.equal(E.budget(a,start+d).left,35)
assert.equal(E.queue(a,list,start+6*d).due.length,35)
assert.deepEqual(parse(a),a)
const b=E.fresh()
assert(!E.apply(b,list[0].id,m,'pass',start))
assert(!E.apply(b,list[1].id,m,'pass',start))
assert(E.apply(b,list[2].id,m,'pass',start))
assert(!E.apply(b,list[1].id,'production','pass',start))
let old={saved:[id],id,mode:m,records:{[id]:{listening:{attempts:5,correct:3,streak:1,last:start,due:start+d}}},rate:.85}
const migrated=parse(old,true)
assert.equal(migrated.records[id][m].correct,3)
assert.deepEqual(migrated.saved,old.saved)
assert.deepEqual(parse(migrated),migrated)
for(const bad of [{...s,schema_version:'3'}, {...s,records:{fake:{}}},{...s,reviews:{'__zz':{}}},{...s,daily_review_cap:0},{...s,records:{[id]:{listening:{...s.records[id][m],recent:['foo']}}}},{...s,saved:['hack']}])assert.throws(()=>parse(bad))
let recover=E.fresh();recover.daily_new_cap=10
for(let j=0;j<4;j++){for(let i=0;i<4;i++)assert.equal(E.apply(recover,list[j].id,m,'fail',start+d*i),'')}
const later=start+5*d
for(let j=0;j<3;j++)assert.equal(E.release(recover,list[j].id,m,later),'')
assert(E.release(recover,list[3].id,m,later));assert(recover.records[list[3].id][m].leech)
assert(!E.release(recover,list[3].id,m,later+d));assert.deepEqual(parse(recover),recover)
console.log('PASS: release limit across days')
console.log('PASS: intervals, early answers, 5 leech scenarios, separation, recovery, caps, day rollover, v0.2 migration, JSON round trips and 6 invalid inputs')
const items=list.filter(w=>w.status==='matched')
const report=[]
for(const [N,days,pause,alternating] of [[21,30,true,false],[21,30,false,true],[100,60,true,false],[items.length,365,true,false]]){
 const cohort=items.slice(0,N)
 let profile=E.fresh(),peakDue=0,peak=0,maxLate=0,count=0,random=42
 for(let i=0;i<days;i++){
  const at=start+i*d
  if(pause&&i>=20&&i<=24)continue
  const q=E.queue(profile,cohort,at)
  peakDue=Math.max(peakDue,q.due.length)
  for(const {w,mode,c} of q.plan){
    if(c)maxLate=Math.max(maxLate,(at-c.due)/d)
    random=48271*random%2147483647
    const pass=alternating?(c?.attempts||0)%2===0:random/2147483647<.85
    assert.equal(E.apply(profile,w.id,mode,pass?'pass':'fail',at),'')
    count++
  }
  const log=E.budget(profile,at).log
  assert(log.count<=35&&log.introduced.length<=2)
  peak=Math.max(peak,log.count)
 }
 assert.deepEqual(parse(profile),profile)
 const q=E.queue(profile,cohort,start+(days-1)*d)
 report.push({N,days,pause,alternating,started:Object.keys(profile.records).length,count,peakDue,peak,maxLate,paused:q.paused.length,backlog:q.due.length})
}
console.table(report)
fs.writeFileSync('v03/simulation.json',JSON.stringify(report,null,2)+'\n')
