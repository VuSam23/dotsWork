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

 const lab=JSON.parse(fs.readFileSync('v13/writing.json'))
 ctx.lab=lab
 run(`
 assert.equal(state.schema_version,'0.6.0')
 assert.equal(band,4)
 assert.equal(state.migration.per_review_log.length,0)
 assert.equal(paths.length,4)
 assert.equal((home().match(/<button/g)||[]).length,1)
 let examined=0
 for(let w of all){
  if(!db.ex[w.id])continue
  state.id=w.id;state.mode='cards';back=answer=false
  const visible=markup=>markup.replace(/<[^>]+>/g,'').trim()
  assert.equal(visible(card(w)),title(w))
  back=true;assert(card(w).includes('Xem thêm'))
  state.mode='listening';assert.equal(visible(quiz(w)),'')
  examined++
 }
 assert(examined>=1094)
 assert.equal(activeDrills().filter(x=>x.kind==='audit_probe').length,46)
 for(const d of lab){
   const p=activeDrills().find(x=>x.id===d.id)
   for(const k of Object.keys(d))assert.equal(JSON.stringify(p[k]),JSON.stringify(d[k]),d.id+k)
 }
 for(let i=34;i<=77;i++){
  packIndex=i;stage=0;assert(!conversation().includes('data-action="retell"'))
  stage=1;assert(conversation().includes('data-action="retell" data-v="'+(i-34)+'"'))
  assert(!conversation().includes(currentPack().speaking.model_zh))
 }
 assert.equal(state.migration.per_review_log.length,0)
 console.log('PASS clean flashcard fronts and blind listening for',examined,'active items, all 44 launch mappings, 46 matching writing items and zero reviews')
 `)
 act('session-start');act('session-next')
 assert(run('Engine.isCore(lookup[state.id])'))
 console.log('PASS first item on fresh profile HSK 4')
})().catch(e=>{console.error(e);process.exitCode=1})
