'use strict'
const fs=require('node:fs'),vm=require('node:vm'),cp=require('node:child_process'),assert=require('node:assert/strict'),crypto=require('node:crypto')
const e={innerHTML:'',textContent:'',open:false,showModal(){this.open=true},close(){this.open=false},addEventListener(){},querySelector(){return null},scrollIntoView(){},matches(){return false},focus(){}}
const ctx=vm.createContext({assert,crypto:crypto.webcrypto,TextEncoder,TextDecoder,console,document:{querySelector(){return e},querySelectorAll(){return []},addEventListener(){}},window:{setInterval(){},scrollTo(){},addEventListener(){}},localStorage:{getItem(){return null},setItem(){}},location:{hash:'#ngu-canh'},lucide:{...require('../dist/icons.js'),createElement(){return {outerHTML:'<svg></svg>'}}},setTimeout(){return 1},clearTimeout(){}})
const run=s=>vm.runInContext(s,ctx),read=f=>fs.readFileSync('dist/'+f+'.js','utf8')
;(async()=>{
 for(const f of ['lesson','catalog','vendor-fsrs-6.0.1','scheduler'])run(read(f));await run('Engine.ready')
 for(const f of ['book','library','app'])run(process.env.INITIAL_BASELINE==='1'&&f==='app'?cp.execFileSync('git',['show','5cb46cd:dist/app.js'],{encoding:'utf8'}):read(f))
 const rows=fs.readFileSync('v15/initial-pairs.tsv','utf8').trim().split('\n').map(l=>l.split('\t')),pairs=JSON.parse(run('JSON.stringify(initialPairs)'))
 assert.equal(rows.length,22);assert.equal(pairs.length,22)
 const chars=new Set(),classes={z:0,c:0,s:0}
 for(let i=0;i<rows.length;i++){
  const [base,a,b,c,d,f,g]=rows[i];classes[base]++
  assert.deepEqual(pairs[i],[{zh:a,pinyin:b,vi:c,initial:base},{zh:d,pinyin:f,vi:g,initial:base+'h'}])
  assert.equal(b.slice(base.length),f.slice(base.length+1),'same written final and tone')
  for(const [z,p] of [[a,b],[d,f]]){assert(!chars.has(z));chars.add(z);assert.deepEqual(JSON.parse(run('JSON.stringify(HS.chars.find(w=>w.char==='+JSON.stringify(z)+').pinyin)')),[p])}
 }
 assert.deepEqual(classes,{z:7,c:5,s:10});assert.equal(chars.size,44)
 for(let seed=1;seed<=100;seed++){
  const questions=JSON.parse(run(`(()=>{let x=${seed};return JSON.stringify(initialQuestions(()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296}))})()`))
  assert.equal(questions.length,10);assert.equal(new Set(questions.map(q=>q.zh)).size,10)
  assert.deepEqual(['z','c','s'].map(k=>questions.filter(q=>q.initial[0]===k).length).sort(),[2,4,4])
  for(const k of ['z','c','s'])assert.equal(questions.filter(q=>q.initial===k).length,questions.filter(q=>q.initial===k+'h').length)
 }
 run("openToneRound('initial')")
 assert(e.innerHTML.includes('Phân biệt âm đầu'))
 for(const z of chars)assert(!e.innerHTML.includes(z),'blind text leak '+z)
 assert(!e.innerHTML.includes('Nghe thanh'))
 const q=JSON.parse(run('JSON.stringify(toneRound.questions[0])'))
 assert(e.innerHTML.includes('data-v="'+q.pair[0].initial+'" disabled'));assert(e.innerHTML.includes('data-v="'+q.pair[1].initial+'" disabled'))
 run('toneAnswer('+JSON.stringify(q.initial)+')');assert.equal(run('toneRound.status'),'idle')
 run("toneRound.status='ready';toneAnswer(1)");assert.equal(run('toneRound.status'),'ready')
 const invalid=['z','c','s'].find(s=>s!==q.initial[0]);run('toneAnswer('+JSON.stringify(invalid)+')');assert.equal(run('toneRound.status'),'ready')
 run('toneAnswer('+JSON.stringify(q.initial)+')');assert.equal(run('toneRound.correct'),1);assert.equal(run('toneRound.status'),'answered')
 assert(e.innerHTML.includes(q.zh)&&e.innerHTML.includes('âm đầu '+q.initial))
 run('toneAnswer('+JSON.stringify(q.initial)+')');assert.equal(run('toneRound.correct'),1)
 run("openToneRound('24')");assert.equal(run('toneRound.correct'),0);assert.equal(run('toneRound.tones.join(",")'),'2,4')
 assert.equal(run('state.migration.per_review_log.length'),0)
 console.log('PASS L-03: 22 pairs / 44 source-matched characters; 100 balanced three-group rounds, no blind leak / pre-audio or invalid grading; isolated scores, no FSRS log.')
})().catch(e=>{console.error(e);process.exitCode=1})
