const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('dist/luyen-noi-viet.html','utf8'),src=html.split('<script>')[1].split('</script>')[0],nodes={};const el=s=>nodes[s]??={innerHTML:'',textContent:'',checked:false,scrollIntoView(){},focus(){}};
const ctx=vm.createContext({console,document:{querySelector:el,querySelectorAll:()=>[],addEventListener(){}},window:{scrollTo(){},addEventListener(){}},navigator:{},innerWidth:390,setInterval(){},clearInterval(){},URL,Blob});const run=x=>vm.runInContext(x,ctx);run(src);
const rows=fs.readFileSync('v15/retell-review.tsv','utf8').trim().split('\n').map(l=>l.split('\t'));assert.equal(rows.length,44);assert.equal(new Set(rows.map(x=>x[0])).size,44);
const orig=JSON.parse(fs.readFileSync('v13/speaking.json','utf8')).filter(x=>x.category==='retell');assert.equal(orig.length,44);
const drafts=rows.filter(r=>r[1]==='revise');assert(drafts.length>0);assert.equal(run('Object.keys(retellAlternatives).length'),drafts.length);
run("go('group','retell')");
rows.forEach(([id,status,reason,a,v],i)=>{
 const x=orig[i];assert.equal(x.id,'ctx_x_'+id+'_011');assert(reason);assert(['keep','revise'].includes(status));
 run(`go('topic',${i})`);assert(!el('#body').innerHTML.includes('id="retellAlternative"'));run('stage=1;render()');assert(!el('#body').innerHTML.includes('id="retellAlternative"'));run('stage=2;render()');
 const stored=run(`list()[${i}]`);assert.equal(stored.sample_zh,x.sample_zh);assert.equal(stored.sample_vi,x.sample_vi);assert.equal(stored.follow_up_zh,x.follow_up_zh);
 if(status==='keep'){assert(!el('#body').innerHTML.includes('id="retellAlternative"'));return}
 assert(a&&v&&a!==x.sample_zh);const item=run(`retellAlternatives[${JSON.stringify(x.id)}]`);assert.equal(item.native_reviewed,false);assert.equal(item.zh,a);assert.equal(item.vi,v);const block=el('#body').innerHTML.split('id="retellAlternative"')[1].split('</details>')[0];assert(block.includes(a)&&block.includes(v)&&block.includes('chưa duyệt bản ngữ'));assert(!/data-act=|<audio|<button|\.mp3/.test(block));assert(el('#body').innerHTML.includes(x.sample_zh));
});
run("go('group','all');stage=2;render()");assert(!el('#body').innerHTML.includes('id="retellAlternative"'));
console.log(`PASS 44 reviewed / ${drafts.length} text-only variants / original samples and prompts intact / stage gate / HSKK isolated`);
