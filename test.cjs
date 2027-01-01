const fs = require('fs'),vm=require('vm'),assert=require('assert')
const read=p=>fs.readFileSync('dist/'+p,'utf8')
const elem={innerHTML:'',showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null}}
const box={assert,fs,console,document:{querySelector:()=>elem,addEventListener(){},querySelectorAll(){return []}},window:{setInterval(){},addEventListener(){}},localStorage:{getItem(){return null},setItem(){}},location:{hash:''},lucide:{...require('./dist/icons.js'),createElement(node){assert(node);return {outerHTML:'<svg></svg>'}}},setTimeout(){},clearTimeout(){}};
(async()=>{
box.crypto=require('node:crypto').webcrypto;box.TextEncoder=TextEncoder;box.TextDecoder=TextDecoder
const ctx=vm.createContext(box);
vm.runInContext(['lesson','catalog','vendor-fsrs-6.0.1','scheduler'].map(k=>read(k+'.js')).join('\n;'),ctx);
await vm.runInContext('Engine.ready',ctx);
vm.runInContext(['book','library','app'].map(k=>read(k+'.js')).join('\n;')+`
assert(study().includes('安排'));assert(oldAudit().includes('21/21'));assert(oldAudit().includes('7/7'))
assert(db.audio && Object.keys(db.audio).length===110)
for(let k of Object.values(db.audio))assert(fs.statSync('dist/media/'+k+'.mp3').size>1000)
for(let w of [...db.words,...db.grammar,...db.extended.slice(0,4)]){state.id=w.id;for(let mode of modes){state.mode=mode[0];back=answer=false;study();back=answer=true;study()} }
assert(report().includes('2.000'));for(let k of category){cat=k[0];library()}
for(stage=0;stage<4;stage++){conversation()}
assert(HS.contexts.length>=12);for(let i=1;i<talkPacks.length;i++){packIndex=i;dialogStep=0;stage=3;assert(conversation().includes('Đầu ra thực chiến'));assert(currentPack().items.length>=1&&currentPack().items.length<=10)}packIndex=0
state.mode='listening';state.id=all[0].id;answer=true;record('pass');assert(state.records[all[0].id].listening.streak===1);assert(!state.records[all[0].id].production);progress()
assert.equal(all.length,HS.words.filter(active).length+db.grammar.length)
for(const w of HS.words){entry(w.id);assert(popup.innerHTML.includes(w.entry));assert(popup.innerHTML.includes('value=\"'+escapeHTML(w.normalized_pinyin[0])+'\"'))}
for(const w of HS.chars){inspectChar(w.id);assert(popup.innerHTML.includes(w.char))}
scope='pending';assert.equal(band,4);const coreMissing=HS.words.filter(w=>Engine.isCore(w)&&!active(w)).length;assert(bookList().includes('/ '+coreMissing));band=0;assert(bookList().includes('/ '+HS.words.filter(w=>!active(w)).length));kq='得';scope='all';assert(HS.words.filter(w=>w.hanzi==='得').every(w=>bookList().includes(w.id)));kq=''
const x=HS.queue[0]
state.reviews[x.id]={vi:'ví dụ',py:x.normalized_pinyin[0],hv:'',trad:'',choice:-1,at:Date.now()}
rebuild();assert.equal(all.length,HS.words.filter(active).length+db.grammar.length);assert(lookup[x.id]);assert(readProfile(JSON.stringify(state)).reviews[x.id])
assert.throws(()=>readProfile('{}'))
assert.equal(db.core.length,HS.words.filter(w=>Engine.isCore(w)&&active(w)).length)
state=Engine.fresh();rebuild();assert.equal(group()===db.core,true)
assert.equal(db.foundation.length,HS.words.filter(w=>!Engine.isCore(w)&&active(w)).length)
assert(queueForDay().plan.every(e=>e.w.hsk30_level===4))
const base=db.foundation[0];state.id=base.id;state.mode='listening';answer=true;record('pass');assert(!state.records[base.id])
state.id=base.id;state.mode='listening';answer=true;record('fail');assert.equal(state.records[base.id].listening.attempts,1)
const manual=db.foundation[1];Engine.enroll(state,manual.id);assert(queueForDay().plan.some(e=>e.w.id===manual.id))
assert(readProfile(JSON.stringify(state)).enrolled.includes(manual.id))
const old={...state,schema_version:'0.3.0'};delete old.enrolled;delete old.migration;delete old.learning_policy
const restored=readProfile(JSON.stringify(old));assert.equal(restored.schema_version,'0.6.0');assert.equal(restored.records[base.id].listening.attempts,1)
assert(HS.words.filter(Engine.isCore).every(w=>effective(w).example.vi))
assert(HS.words.filter(Engine.isCore).every(active))
assert(HS.words.filter(w=>w.status==='pending'&&Engine.isCore(w)).every(w=>aiReady(w.id)&&!state.reviews[w.id]))
assert.equal(db.grammar.filter(Engine.isCore).length,94)
assert.equal(db.core.length,1000)
assert.equal(Engine.fresh().daily_review_cap,60)
assert.equal(Object.keys(HS.v09.blind).length,1000)
assert.equal(Object.keys(HS.v09.metadata).length,1000)
assert.equal(Object.keys(HS.v09.tone).length,1000)
assert(db.grammar.filter(g=>g.id.startsWith('g_hsk4_2025_')).every(g=>db.ex[g.id].listening.text_zh!==db.ex[g.id].production.reference_zh))
const ordered=[...db.core,...db.grammarCore].sort((a,b)=>a.simOrder-b.simOrder);assert(ordered.slice(0,5).every(w=>w.hanzi)&&ordered[5].pattern)
for(const g of db.grammar){assert(db.ex[g.id]);assert(known.has(g.id));assert(!HS.grammar.find(x=>x.id===g.id).audit.fields.native_review.verified)}
const aiNew=HS.words.find(w=>w.status==='pending'&&aiReady(w.id));state=Engine.fresh();state.id=aiNew.id;state.mode='listening';answer=true;record('pass');assert(readProfile(JSON.stringify(state)).records[aiNew.id]);assert(state.migration.fsrs_cards[aiNew.id].listening.reps===1);assert.equal(state.migration.per_review_log.length,1)
console.log('PASS v1.0 regression: HSK4 cards, 94 grammar IDs, context packs, FSRS real review and export/import')


console.log('Passed 2000 entries + 1096 Hanzi + local review and restore')
console.log('PASS, all grammar and workplace items, 4 modes, 110 clips, 7 legacy checks, isolated progress')
`,ctx)
})().catch(err=>{console.error(err);process.exitCode=1})
