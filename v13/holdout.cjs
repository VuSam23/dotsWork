'use strict'
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
process.chdir(__dirname)
const ds=require('./writing.json')
const previous=require('./probe_results.json')
const cases=[
// Each group has two unseen valid answers then three bad answers.
[1,'组长让我去检查这批货。','班长安排我去检查这批产品。','我让班长去检查这批货。','班长安排我检查。','班长安排我不要检查这批产品。'],
[3,'我来负责核对数量。','检查数量的工作由我来负责。','我检查负责数量。','我只负责包装。','检查数量的工作由他来负责。'],
[4,'我昨天向他打了声招呼。','昨天我跟他打了一声招呼。','昨天他向我打了声招呼。','我昨天向打了一声招呼。','昨天我没跟他打招呼。'],
[8,'她不但会开车，也会修车。','她除了会开车之外，也会修车。','她不但会开车，还不会修车。','她不但开会车而且会修车。','她除了会开车，还会洗车。'],
[10,'去年她大学毕业了。','她是在去年大学毕业的。','她大学从去年毕业。','她去年从大学退学了。','去年她没从大学毕业。'],
[11,'下班以后我经常去健身。','下了班我常常去健身。','我常常上班前去健身。','下班后我很少健身。','下班我以后健身常常。'],
[12,'医生给小婴儿打了一针。','大夫给小宝宝打了一针。','婴儿给大夫打了一针。','医生给小宝宝打了三针。','医生给打了一针。'],
[14,'我得在出国之前申请签证。','出国之前我需要申请签证。','我得在出国之后申请签证。','我出国前不需要申请签证。','出国以前我申请得签证。'],
[21,'麻烦你查看一下今早的订单状态。','请看一看今天早上的订单状态。','请取消今天上午的订单。','请查看明早的订单状态。','请查看一下今天上午的状态。'],
[27,'我们快要迟到了，没时间吃早饭。','我们就要迟到了，来不及吃早餐。','我们快要迟到了，来得及吃早餐。','我们快要迟到了，没时间吃午餐。','我们快迟到了来不及吃。'],
[28,'麻烦你先扫描二维码再付款。','请扫一下码后付款。','请先付款再扫码。','请先扫一下码然后退款。','请先扫码再。'],
[41,'请你把温度调高一点儿。','麻烦你把温度往上调一点。','麻烦你把温度往下调一点。','请把温度调高很多。','请把调高温度一点儿。']]
const js=fs.readFileSync('../dist/app.js','utf8'),html=fs.readFileSync('../dist/luyen-noi-viet.html','utf8')
const frame=js.slice(js.indexOf('const frames='),js.indexOf('function selectDrill('))
const evalMain=vm.runInNewContext(frame+'\nevaluateDrill')
const evalLab=vm.runInNewContext(html.slice(html.indexOf('const norm='),html.indexOf("let mode="))+'\nevaluate')
const norm=s=>s.normalize('NFKC').replace(/[\s,。.!?、]/gu,'')
let rejected=0,safe=0,accepted=0
for(const [i,...xs]of cases){
 const d={...ds[i-1],kind:'audit_probe'}
 const old=[...d.accepted_zh,...Object.keys(d.feedback_by_answer),...previous.independent_challenge.filter(y=>y.id===d.id).map(y=>y.attempt)].map(norm)
 for(const [k,x]of xs.entries()){
  const a=evalMain(d,x),b=evalLab(d,x)
  assert.equal(a.status,b.status,x)
  if(k<2){
   assert(!old.includes(norm(x)), 'already known '+x);assert(!fs.readFileSync('test.cjs','utf8').includes("'"+x+"'"),x)
   assert(!['incorrect','empty'].includes(a.status),x);safe++;if(a.status!=='review')accepted++
  }else{assert(!['correct','variant'].includes(a.status),x);rejected++}
 }
}
console.log({groups:cases.length,negative:rejected,falsePositive:0,novel:safe,falseNegative:0,recognized:accepted,review:safe-accepted})

