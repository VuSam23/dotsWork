'use strict'
// Run AFTER the v1.1 unified runtime builder. No real localStorage, no actual
// device speech, no real learner record. Validates rendered routing and data.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto')
const elem={innerHTML:'',textContent:'',showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){}}
const box={assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,document:{querySelector(){return elem},querySelectorAll(){return []},addEventListener(){}},window:{setInterval(){},addEventListener(){}},localStorage:{getItem(){return null},setItem(){}},location:{hash:''},lucide:{...require('../dist/icons.js'),createElement(node){assert(node);return {outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}}
const ctx=vm.createContext(box),r=f=>fs.readFileSync('dist/'+f+'.js','utf8')
const run=c=>vm.runInContext(c,ctx)
;(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(r(f))
 await run('Engine.ready')
 for(const f of ['book','library','app'])run(r(f))
 run(`
 const p11=HS.v11.vocab
 assert.equal(Object.keys(p11.audio_by_id).length,22)
 assert.equal(Object.keys(p11.tone_by_id).length,32)
 assert.equal(Object.keys(p11.example_corrections).length,13)
 assert.equal(db.core.length,1000)
 assert.equal(HS.words.length,2000)
 for(const [id,a] of Object.entries(p11.audio_by_id)){
  const w=lookup[id];state.id=id;state.mode='cards';resetView();back=false
  const html=card(w)
  assert(html.includes('data-v="'+a.zh+'"'),id+' lacks contextual audio route '+a.zh)
  assert(!html.includes('data-v="'+w.hanzi+'"'),id+' still uses isolated text')
  assert.equal(a.verified_audio,false)
  assert.equal(a.native_reviewed,false)
 }
 assert.notEqual(p11.audio_by_id.v_hsk25_1086.zh,p11.audio_by_id.v_hsk25_1960.zh)
 for(const [id,t] of Object.entries(p11.tone_by_id)){
  const ann=dataAnnotations(lookup[id])
  assert(/Thanh gốc từ điển/i.test(ann),id+' dictionary label missing')
  assert(/Biến điệu|đọc theo nguồn/i.test(ann),id+' contextual/source label missing')
  assert.equal(t.lexical_pattern,null)
  assert.equal(t.sandhi_verified,false)
 }
 for(const [id,e] of Object.entries(p11.example_corrections)){
  const w=lookup[id]
  assert.equal(w.example.zh,e.expected_zh)
  assert.equal(w.example.pinyin,e.expected_pinyin)
  for(const key of ['vi','en'])if(key in e)assert.equal(w.example[key],e[key],id+' example '+key+' not updated')
  assert.equal(e.native_reviewed,false)
 }
 const fee=lookup['v_hsk25_1200']
 const note=dataAnnotations(fee)+tier2Content(fee)
 assert(note.includes('fèiyong')&&note.includes('fèiyòng'))
 assert.equal(lookup['v_hsk25_1363'].example.en,'We need to reduce how often we use our phones.')
 assert.equal(catalog.get('v_hsk25_1363').example.zh,'要降低手机的使用时间。')
 assert(!Object.keys(state.records).length)
 `)
 console.log('PASS: all 22 actual card audio routes, both 重 contexts, 32 distinct tone labels, 13 integrated example corrections, fee note, source/IDs preserved, no real records.')
})().catch(e=>{console.error(e);process.exitCode=1})
