'use strict'
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto')
const root=path.resolve(process.argv[2]||path.join(__dirname,'..')),dist=path.join(root,'dist')
const OLD=require('../v09/legacy-engine.cjs')
const idTime='g_hsk4_2025_p392_08',idAtt='g_hsk4_2025_p392_13',idCon='g_hsk4_2025_p392_20'
const old=OLD.fresh();old.id=idTime;old.mode='cards';old.daily_review_cap=51;old.daily_new_cap=3
const t=Date.UTC(2026,11,1,12)
assert.equal(OLD.apply(old,idTime,'listening','pass',t),'')
assert.equal(OLD.apply(old,idTime,'production','hint',t),'')
const oldRaw=JSON.stringify(old),saved=new Map([['hanzi-lab:study',oldRaw]])
let click,change;const elem={innerHTML:'',textContent:'',showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){}}
const box={assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,document:{querySelector(){return elem},querySelectorAll(){return []},addEventListener(k,fn){if(k==='click')click=fn;if(k==='change')change=fn}},window:{setInterval(){},addEventListener(){}},localStorage:{getItem(k){return saved.get(k)??null},setItem(k,v){saved.set(k,v)}},location:{hash:''},lucide:{...require(path.join(dist,'icons.js')),createElement(node){assert(node);return {outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}}
const ctx=vm.createContext(box),r=f=>fs.readFileSync(path.join(dist,f+'.js'),'utf8')
const run=code=>vm.runInContext(code,ctx)
;(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(r(f))
 await run('Engine.ready')
 for(const f of ['book','library','app'])run(r(f))
 box.oldRaw=oldRaw
 run(`
 const initialOld=JSON.parse(oldRaw);
 assert.equal(db.grammarCore.length,94);assert.equal(HS.grammar.length,97);
 assert.equal(state.schema_version,'0.6.0');assert.equal(state.daily_review_cap,51)
 assert.equal(state.records['${idTime}'].listening.due,initialOld.records['${idTime}'].listening.due)
 assert.equal(state.records['${idTime}'].production.attempts,1)
 assert.equal(state.migration.per_review_log.length,0)
 assert.equal(Object.keys(microProgress.records).length,0)
 const specs={
  '${idTime}':['按时','从来','从不','赶紧','赶快','已','将','将要','忽然','本来','从…起','从…到…'],
  '${idAtt}':['才','就','正好','并','还','确实','竟然','差点儿','究竟','到底','难道','千万','只好'],
  '${idCon}':['此外','另外','并且','而','不过','既然','要是','由于','因此','加上','甚至','不光','不仅']
 }
 const listens=new Set(),productions=new Set()
 for(const [id,expected]of Object.entries(specs)){
  const us=grammarUnits(id);assert.equal(us.length,5);assert(us.every(u=>u.drills.length>=2&&u.drills.length<=3))
  const ds=grammarFocuses(id)
  assert.equal(JSON.stringify(ds.map(x=>x.focus)),JSON.stringify(expected))
  assert.equal(new Set(ds.map(x=>x.focus_id)).size,expected.length)
  for(const d of ds){assert(d.listening.text_zh&&d.listening.reference_vi&&d.production.reference_zh&&d.production.prompt_vi&&d.hint_vi)
    assert.notEqual(d.listening.text_zh,d.production.reference_zh)
    assert(!listens.has(d.listening.text_zh));assert(!productions.has(d.production.reference_zh));listens.add(d.listening.text_zh);productions.add(d.production.reference_zh)
    assert.equal(d.native_reviewed,false)
  }
 }
 assert.equal(listens.size,38);assert.equal(productions.size,38)
 assert.equal(HS.v10.grammar_units['${idTime}'].length,4);assert.equal(Object.keys(HS.v10.grammar_units).length,1)
 assert.equal(lookup['g_hsk4_2025_p392_27'].tier2.formula,'来得及/来不及 (+ V)')
 for(const [id,expected]of Object.entries(specs)){
  for(const mode of ['listening','production']){
   const s=Engine.fresh();state=s
   for(let i=0;i<expected.length;i++){
    // Isolated selection stress test, not a persistent profile or review.
    s.records[id]={[mode]:{attempts:i}}
    assert.equal(parentGrammarDrill(id,mode).focus,expected[i])
    state.id=id;state.mode=mode;answer=true
    const html=quiz(lookup[id]);assert(html.includes('Điểm ngữ pháp '+parentGrammarDrill(id,mode).position+'/'+parentGrammarDrill(id,mode).total))
    assert(html.includes(parentGrammarDrill(id,mode)[mode].text_zh||parentGrammarDrill(id,mode)[mode].reference_zh))
   }
   s.records[id]={[mode]:{attempts:expected.length}};assert.equal(parentGrammarDrill(id,mode).focus,expected[0])
  }
 }
 state=readProfile(oldRaw,true);resetView();state.id='${idTime}';state.mode='cards';back=true
 assert(card(lookup[state.id]).includes('Từng nhóm nhỏ'))
 assert(body(lookup[state.id],true).includes('Mở Học thẻ này'))
 assert(!body(lookup[state.id],true).includes('data-action="grammar-rate"'))
 assert(!body(lookup[state.id],true).includes('grammarDraft'))
 assert(microGrammar(lookup[state.id]).includes('从不'))
 assert(microGrammar(lookup[state.id]).includes('从…起'))
 assert(microGrammar(lookup[state.id]).includes('Nghe 0/3'))
 const motherSnapshot=JSON.stringify(state)
 `)
 function action(a,v=''){click({target:{closest(){return {dataset:{action:a,v}}}}})}
 action('grammar-mode','listening')
 action('grammar-rate','pass')
 run(`assert.equal(Object.keys(microProgress.records).length,0);assert(microGrammar(lookup[state.id]).includes('Nghe 0/3'))`)
 action('grammar-reveal');action('grammar-rate','pass');action('grammar-rate','pass')
 run(`
 const pick=selectedMicro(lookup[state.id]);const key=grammarFocusKey(state.id,pick.d);
 assert.equal(microProgress.records[key].listening.attempts,1)
 assert.equal(microProgress.records[key].listening.pass,1)
 assert.equal(JSON.stringify(state),motherSnapshot)
 assert(microGrammar(lookup[state.id]).includes('Nghe 1/3'))
 assert(microGrammar(lookup[state.id]).includes('Dịch 0/3'))
 `)
 action('grammar-mode','production');action('grammar-reveal');action('grammar-rate','hint')
 run(`
 assert.equal(microProgress.records[key].production.hint,1)
 assert.equal(microProgress.records[key].listening.pass,1)
 assert.equal(JSON.stringify(state),motherSnapshot)
 assert(microGrammar(lookup[state.id]).includes('Dịch 1/3'))
 assert.equal(state.migration.per_review_log.length,0)
 assert.equal(JSON.stringify(parseMicroGrammar(JSON.stringify(microProgress))),JSON.stringify(microProgress))
 assert.throws(()=>parseMicroGrammar(JSON.stringify({version:1,records:{bad:{}}})))
 const corrupt=JSON.parse(JSON.stringify(microProgress));corrupt.records[key].listening.pass=8
 assert.throws(()=>parseMicroGrammar(JSON.stringify(corrupt)))
 // Genuine grade on the scheduled mother card in an isolated fixture:
 state=readProfile(oldRaw,true);resetView();state.id='${idTime}';state.mode='listening';
 const focusBefore=parentGrammarDrill(state.id,state.mode),nlog=state.migration.per_review_log.length
 const due=state.records[state.id][state.mode].due
 assert.equal(Engine.apply(state,state.id,state.mode,'pass',due),'')
 const nrecords=state.records[state.id][state.mode].attempts
 assert.equal(state.migration.per_review_log.length,nlog+1)
 recordMicroFromParent(state.id,state.mode,'pass')
 assert.equal(state.records[state.id][state.mode].attempts,nrecords)
 assert.equal(state.migration.per_review_log.length,nlog+1)
 assert.equal(microProgress.records[grammarFocusKey(state.id,focusBefore)].listening.last_grade,'pass')
 assert.notEqual(parentGrammarDrill(state.id,state.mode).focus,focusBefore.focus)
 assert.equal(readProfile(JSON.stringify(state)).schema_version,'0.6.0')
 `)
 assert(saved.has('hanzi-lab:micro-grammar:v1'))
 assert.equal(saved.get('hanzi-lab:study'),oldRaw)
 // On the final assembled app exercise the real record() callback, not a simulated log insertion.
 if(r('library').includes('recordMicroFromParent')){
  run(`
   state=readProfile(oldRaw,true);resetView();state.id='${idTime}';state.mode='production';answer=true;
   const realBefore=parentGrammarDrill(state.id,state.mode),realKey=grammarFocusKey(state.id,realBefore)
   const microBefore=microProgress.records[realKey]?.production?.attempts||0,fsrsBefore=state.records[state.id].production.attempts,logBefore=state.migration.per_review_log.length
   record('pass')
   assert.equal(state.records['${idTime}'].production.attempts,fsrsBefore+1)
   assert.equal(state.migration.per_review_log.length,logBefore+1)
   assert.equal(microProgress.records[realKey].production.attempts,microBefore+1)
  `)
 }
 console.log('PASS grammar v1.1: 3 mother IDs; 15 micro units; 38 unique focused listening/production pairs; exact focus rotation both modes; correct 从 slots and 来得及 formula; old mother records preserved; self-grades independent and duplicate-protected; mother successful grade hook does not create extra FSRS logs; micro progress roundtrip')
})().catch(e=>{console.error(e);process.exitCode=1})
