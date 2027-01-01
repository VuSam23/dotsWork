'use strict'
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto')
let now=0,callback,seq=0
const e={innerHTML:'',textContent:'',open:false,showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){},matches(){return false},focus(){}}
const ctx=vm.createContext({assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,document:{querySelector(){return e},querySelectorAll(){return []},addEventListener(){}},window:{setInterval(){},scrollTo(){},addEventListener(){}},localStorage:{getItem(){return null},setItem(){}},location:{hash:'#ngu-canh'},lucide:{...require('../dist/icons.js'),createElement(){return {outerHTML:'<svg></svg>'}}},performance:{now:()=>now},setTimeout(f){callback=f;return ++seq},clearTimeout(){}})
const run=s=>vm.runInContext(s,ctx),read=f=>fs.readFileSync('dist/'+f+'.js','utf8')
;(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(read(f));await run('Engine.ready')
 for(const f of ['book','library','app'])run(read(f))
 const rows=fs.readFileSync('v15/reflex-hsk3.tsv','utf8').trim().split('\n').map(r=>r.split('\t')),items=JSON.parse(run('JSON.stringify(reflexItems)'))
 assert.equal(rows.length,40);assert.equal(items.length,40)
 const top=JSON.parse(run('JSON.stringify(HS.words.filter(w=>w.hsk30_level===3).sort((a,b)=>(a.tier1.subtlex_rank??1e9)-(b.tier1.subtlex_rank??1e9)||a.id.localeCompare(b.id)).slice(0,40).map(w=>[w.id,w.hanzi,w.pinyin]))'))
 for(let i=0;i<40;i++){
  const [id,vi,zh]=rows[i],t=top[i],q=items[i];assert.equal(id,t[0]);assert.deepEqual(q,{id,target:t[1],pinyin:t[2],prompt_vi:vi,answer_zh:zh,native_reviewed:false});assert(zh.includes(t[1])&&vi)
 }
 const original=run('JSON.stringify(state)')
 run('openReflex()');assert(!e.innerHTML.includes(items[0].prompt_vi))
 for(let set=0;set<4;set++){
  run('reflexSet('+set+')')
  for(let j=0;j<10;j++){
   const q=items[set*10+j];now=1000;run('reflexStart()');assert(e.innerHTML.includes(q.prompt_vi));assert(!e.innerHTML.includes(q.answer_zh));assert(!e.innerHTML.includes(q.pinyin))
   const old=callback
   if(j%2===0){now=1500;run('reflexReveal()');assert(e.innerHTML.includes('trước mốc 2 giây'))}
   else{now=3001;callback();assert.equal(run('reflexRound.status'),'expired');assert(e.textContent.includes('Đã qua 2 giây'));assert(!e.innerHTML.includes(q.answer_zh));run('reflexReveal()');assert(e.innerHTML.includes('sau mốc 2 giây'))}
   assert(e.innerHTML.includes(q.answer_zh)&&e.innerHTML.includes(q.pinyin)&&e.innerHTML.includes('chưa duyệt bản ngữ'));old();assert.equal(run('reflexRound.status'),'revealed')
   run('reflexNext()')
  }
  assert(e.innerHTML.includes('10/10'));run('openReflex()')
 }
 run('reflexSet(0);reflexStart()');const stale=callback;run('cancelReflex();openReflex();reflexSet(0);reflexStart()');stale();assert.equal(run('reflexRound.status'),'prompt')
 assert.equal(run('JSON.stringify(state)'),original)
 console.log('PASS 40 top-ranked HSK3 entries; 4 sets of 10; timed and expired manual reveal, stale timer guard, no grading or state changes')
})().catch(e=>{console.error(e);process.exitCode=1})
