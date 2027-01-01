const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm')
process.chdir(__dirname)
const html=fs.readFileSync('../dist/luyen-noi-viet.html','utf8')
let t=0,stops=0,revoked=0,urls=0
const nodes={}
const el=s=>nodes[s]??={innerHTML:'',textContent:'',checked:false,scrollIntoView(){},focus(){}}
const ctx=vm.createContext({assert,console,Date:{now:()=>t},document:{querySelector:el,querySelectorAll(){return []},addEventListener(){}},window:{scrollTo(){},addEventListener(){}},navigator:{},innerWidth:390,setInterval(){},clearInterval(){},URL:{createObjectURL(){return 'blob:'+ ++urls},revokeObjectURL(){revoked++}},Blob})
const run=x=>vm.runInContext(x,ctx)
const body=()=>el('#body').innerHTML
run(html.split('<script>')[1].split('</script>')[0])
const tasks=run('tasks'),ds=run('drills')
assert.deepEqual(JSON.parse(JSON.stringify(tasks)),require('./speaking.json'))
assert.deepEqual(JSON.parse(JSON.stringify(ds)),require('./writing.json'))
assert.equal(tasks.length,64)
assert.equal(ds.length,46)
const data=JSON.parse(fs.readFileSync('probe_results.json'))
for(const x of data.original_46)assert.equal(run('evaluate')(ds.find(d=>d.id===x.id),x.attempt).status,x.expected)
let stats={}
for(const x of data.independent_challenge){
 const r=run('evaluate')(ds.find(d=>d.id===x.id),x.attempt).status
 stats[x.expected+'_'+r]=(stats[x.expected+'_'+r]||0)+1
 if(x.expected!=='equivalent')assert(!['correct','variant'].includes(r))
}
for(const d of ds){
 for(const answer of d.accepted_zh)assert(['correct','variant'].includes(run('evaluate')(d,answer).status),d.id+answer)
 for(const a of ['。','？！','   ','...'])assert.equal(run('evaluate')(d,a).status,'empty')
 assert.equal(run('evaluate')(d,'我随便写一句话。').status,'review')
}
console.log('PASS 46 originals, punctuation and unseen answers. Same calibration set after edits:',stats)
for(let i=0;i<64;i++){
 if(i===20)run("go('group','retell')")
 run("go('topic',"+(i<20?i:i-20)+")")
 let x=tasks[i]
 assert(body().includes(x.prompt_zh)&&!body().includes(x.follow_up_zh)&&!body().includes(x.sample_zh))
 run("go('advance');go('start')")
 assert.equal(run("phase"),'running')
 if(x.source)assert(!body().includes(x.source[0]))
 t+=x.target_seconds*1000-1;run("clock()");assert.equal(run('phase'),'running')
 t++;run("clock()");assert.equal(run('phase'),'done')
 run("go('advance')");assert(body().includes(x.follow_up_zh)&&!body().includes(x.sample_zh))
 run("go('start')");t+=25000;run("clock();go('advance')")
 assert(body().includes(x.sample_zh));assert.equal(run("stage"),2)
 run("go('reset')");assert(!body().includes(x.sample_zh))
}
console.log('PASS 64 two-stage timers, source hidden during retell, no early samples, reset.')
;(async()=>{
 el('#mic').checked=true;await run('start()');assert.equal(run('phase'),'ready');assert(!el('#mic').checked)
 ctx.MediaRecorder=ctx.window.MediaRecorder=class{start(){this.state='recording'}stop(){this.state='inactive';this.ondataavailable({data:new Blob(['test'])});this.onstop()}}
 ctx.navigator.mediaDevices={getUserMedia:async()=>({getTracks:()=>[{stop(){stops++}}]})}
 for(let i=0;i<2;i++){el('#mic').checked=true;await run('start()');t+=20000;run("finish();go('advance')")}
 assert(body().includes('blob:1')&&body().includes('blob:2'));run("go('prev')");assert.equal(revoked,2);assert(stops>=2)
 console.log("PASS unavailable mic, simulated recording cleanup, two clip URLs revoked. No hardware audio test.")
})().catch(e=>{console.error(e);process.exitCode=1})
// Small AI-authored stress set written after freezing the exact-match list.
const extra=[
 [1,'班长让我负责检查这批货。'],[3,'检查数量由我负责。'],[4,'我昨天跟他打了声招呼。'],[8,'她除了会开车以外，还会修车。'],[10,'去年她从大学毕业了。'],[11,'下了班我常去健身。'],[12,'大夫给宝宝打了一针。'],[14,'我需要在出国之前申请签证。'],[21,'请查一下今早的订单状态。'],[27,'我们就要迟到了，没时间吃早饭了。'],[28,'请先扫一下码，然后付款。'],[41,'麻烦把温度往上调一点儿。']
]
const negative=[[1,'我安排班长去检查这批货。'],[3,'我不负责检查数量。'],[8,'她不会开车，也不会修车。'],[10,'她明年大学毕业。'],[41,'请把温度调低一点。']]
const evaluateGroup=g=>g.map(([i,s])=>run('evaluate')(ds[i-1],s).status)
const r=evaluateGroup(extra),n=evaluateGroup(negative)
assert(n.every(v=>!['correct','variant'].includes(v)))
console.log('Fresh rephrasings and counterexamples',JSON.stringify([r,n]))
const different=[[1,'组长安排我去检查这批产品。'],[3,'核对数量的工作由我来负责。'],[4,'昨天我和他打了一声招呼。'],[8,'她不光会开车，而且还会修车。'],[10,'她去年从大学毕业了。'],[11,'下班之后我经常去健身。'],[12,'大夫给婴儿打了一针。'],[14,'在出国以前我得申请签证。'],[21,'麻烦你看看今天早上的订单状态。'],[27,'我们快要迟到了，没时间吃早餐了。'],[28,'麻烦你扫码后再付款。'],[41,'请你把温度稍微往上调一点。']]
const altered=different.map(([i,s])=>[i,s.replace(/这批|由我|昨天|会开车|去年|经常|一针|以前|早上|迟到|付款|往上/,v=>({'这批':'另一批','由我':'由他','昨天':'明天','会开车':'不会开车','去年':'明年','经常':'从来不','一针':'两针','以前':'以后','早上':'晚上','迟到':'出发','付款':'退款','往上':'往下'})[v])])
const positives=evaluateGroup(different),negatives=evaluateGroup(altered)
console.log('Frame checks',positives,negatives)
assert(positives.every(v=>['correct','variant'].includes(v)))
assert(negatives.every(v=>!['correct','variant'].includes(v)))
