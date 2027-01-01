'use strict'
const fs=require('node:fs'),vm=require('node:vm'),cp=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto')
const e={innerHTML:'',textContent:'',open:false,showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){},matches(){return false},focus(){}}
const ctx=vm.createContext({assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,document:{querySelector(){return e},querySelectorAll(){return []},addEventListener(){}},window:{setInterval(){},scrollTo(){},addEventListener(){}},localStorage:{getItem(){return null},setItem(){}},location:{hash:'#ngu-canh'},lucide:{...require('../dist/icons.js'),createElement(){return {outerHTML:'<svg></svg>'}}},setTimeout(){return 1},clearTimeout(){}})
const run=s=>vm.runInContext(s,ctx),read=f=>fs.readFileSync('dist/'+f+'.js','utf8')
const nfd=x=>x.normalize('NFD')
;(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(read(f)); await run('Engine.ready')
 for(const f of ['book','library','app'])run(process.env.TONE13_BASELINE==='1'&&f==='app'?cp.execFileSync('git',['show','6e8109b:dist/app.js'],{encoding:'utf8'}):read(f))
 const rows=fs.readFileSync('v15/tone13.tsv','utf8').trim().split('\n').map(l=>l.split('\t')),pairs=JSON.parse(run('JSON.stringify(tone13Pairs)'))
 assert.equal(rows.length,22);assert.equal(pairs.length,22)
 const chars=new Set()
 for(let i=0;i<rows.length;i++){
  const [a,b,c,d,f,g]=rows[i]
  assert.deepEqual(pairs[i],[{zh:a,pinyin:b,vi:c,tone:1},{zh:d,pinyin:f,vi:g,tone:3}])
  assert(nfd(b).includes('\u0304')&&nfd(f).includes('\u030c'))
  assert.equal(nfd(b).replace('\u0304',''),nfd(f).replace('\u030c',''))
  for(const [z,p] of [[a,b],[d,f]]){
   assert(!chars.has(z));chars.add(z)
   assert.deepEqual(JSON.parse(run('JSON.stringify(HS.chars.find(w=>w.char==='+JSON.stringify(z)+').pinyin)')),[p])
  }
 }
 for(let seed=1;seed<=100;seed++){
  const questions=JSON.parse(run(`(()=>{let x=${seed};return JSON.stringify(tone13Questions(()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296}))})()`))
  assert.equal(questions.length,10);assert.equal(questions.filter(x=>x.tone===1).length,5);assert.equal(new Set(questions.map(x=>x.zh)).size,10)
  for(const q of questions)assert(questions.some(x=>x.zh!==q.zh&&x.pair[0].zh===q.pair[0].zh))
 }
 assert.equal(chars.size,44)
 run('openToneRound()')
 assert(e.innerHTML.includes('Phân biệt thanh 1 và 3'))
 for(const z of chars)assert(!e.innerHTML.includes(z),'blind text leak '+z)
 assert(e.innerHTML.includes('data-v="1" disabled'))
 const first=run('toneRound.correct');run('toneAnswer(1)');assert.equal(run('toneRound.correct'),first);assert.equal(run('toneRound.status'),'idle')
 run('toneRound.status="ready";toneAnswer(toneRound.questions[0].tone)')
 assert.equal(run('toneRound.correct'),1);assert.equal(run('toneRound.status'),'answered')
 run('toneAnswer(toneRound.questions[0].tone)');assert.equal(run('toneRound.correct'),1)
 assert.equal(run('state.migration.per_review_log.length'),0)
 console.log('PASS L-01: 22 exact source-pinyin minimal pairs, 44 unique characters; 100 balanced randomized rounds; no answer before audio, no retry score inflation, no FSRS log.')
})().catch(e=>{console.error(e);process.exitCode=1})
