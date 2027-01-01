'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),crypto=require('crypto'),cp=require('child_process')
const e={innerHTML:'',textContent:'',open:false,showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){},matches(){return false}}
const ctx=vm.createContext({assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,document:{querySelector(){return e},querySelectorAll(){return []},addEventListener(){}},window:{setInterval(){},scrollTo(){},addEventListener(){}},localStorage:{getItem(){return null},setItem(){}},location:{hash:'#kho'},lucide:{...require('../dist/icons.js'),createElement(){return {outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}})
const run=s=>vm.runInContext(s,ctx), read=f=>fs.readFileSync('dist/'+f+'.js','utf8')
const baseline=process.env.L14_BASELINE==='1'
const rows=fs.readFileSync('v15/vocab-extra-examples.tsv','utf8').trim().split('\n').map(r=>r.split('\t'))
;(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(read(f));await run('Engine.ready')
 for(const f of ['book','library','app'])run(baseline&&['book','app'].includes(f)?cp.execFileSync('git',['show','8f9e10f:dist/'+f+'.js'],{encoding:'utf8'}):read(f))
 const actual=JSON.parse(run('JSON.stringify(extraExamples)'))
 assert.equal(rows.length,60);assert.equal(Object.keys(actual).length,60)
 const top=JSON.parse(run('JSON.stringify(HS.words.filter(w=>w.hsk30_level===4).sort((a,b)=>(a.tier1.subtlex_rank??1e9)-(b.tier1.subtlex_rank??1e9)||a.id.localeCompare(b.id)).slice(0,60).map(w=>w.id))'))
 assert.deepEqual(rows.map(r=>r[0]),top)
 for(const [id,z,p,vi] of rows){
  assert.deepEqual(actual[id],{zh:z,pinyin:p,vi,native_reviewed:false})
  const q=JSON.stringify(id),w=JSON.parse(run('JSON.stringify(effective(catalog.get('+q+')))'))
  assert(z.includes(w.hanzi) && z!==w.example.zh && p && vi,id)
  run('state.id='+q+';state.mode="cards";back=false')
  assert(!run('card(lookup[state.id])').includes(z),id+' leaked on front')
  run('back=true')
  const card=run('card(lookup[state.id])')
  assert(card.includes(z)&&card.includes(vi)&&card.includes('chưa có MP3 riêng')&&card.includes('Xem nghĩa tiếng Việt'),id+' missing on back')
  run('state.mode="listening";answer=false')
  assert(!run('quiz(lookup[state.id])').includes(z),id+' leaked on blind')
  run('entry('+q+')')
  assert(e.innerHTML.includes(z)&&e.innerHTML.includes(vi)&&e.innerHTML.includes('chưa duyệt bản ngữ'),id+' missing lookup')
 }
 assert.equal(run('state.migration.per_review_log.length'),0)
 console.log('PASS L-14: 60 highest-ranked HSK4 entries, 60 distinct supplemental examples, original card front and blind hidden; both study-back and lookup show optional AI draft, no review log.')
})().catch(e=>{console.error(e);process.exitCode=1})
