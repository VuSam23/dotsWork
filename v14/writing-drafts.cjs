const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const script=fs.readFileSync('dist/luyen-noi-viet.html','utf8').split('<script>')[1].split('</script>')[0];
const storage=new Map();let quota=false;const parent={};
function boot(){const handlers={},nodes={};const el=s=>nodes[s]??={innerHTML:'',textContent:'',value:'',checked:false,className:'',focus(){},scrollIntoView(){}};
 const ctx=vm.createContext({console,document:{querySelector:el,querySelectorAll:()=>[],addEventListener:(k,v)=>handlers[k]=v},window:{scrollTo(){},addEventListener(){}},parent,localStorage:{getItem:k=>storage.get(k)||null,setItem(k,v){if(quota)throw Error('quota');storage.set(k,v)}},navigator:{},innerWidth:390,setInterval(){},clearInterval(){},URL,Blob});
 const run=c=>vm.runInContext(c,ctx);run(script);run("go('write')");return {run,el,input(value){el('#draft').value=value;handlers.input({target:{id:'draft',value}})}};
}
let a=boot();let phrase='班长安排我去检查这批货。<稿>';
a.input(phrase);a.run("go('next');go('prev')");assert(a.el('#body').innerHTML.includes('班长安排我去检查这批货。&lt;稿&gt;'),'draft lost between questions');
a=boot();assert(a.el('#body').innerHTML.includes('班长安排我去检查这批货。&lt;稿&gt;'),'draft lost between iframe instances');
a.run("go('next')");a.input('马上');a.run("go('prev')");assert(a.el('#body').innerHTML.includes('这批货'),'question IDs isolated');
a.run("go('clear')");a.run("go('next');go('prev')");assert(!a.el('#body').innerHTML.includes('这批货'),'explicit clear not retained');
quota=true;a.input('临时草稿');assert(a.el('#draftStatus').textContent.includes('Không'), 'no quota warning');a=boot();assert(a.el('#body').innerHTML.includes('临时草稿'),'memory fallback lost when switching tabs');
assert([...storage.keys()].every(k=>k==='hanzi-lab:writing-drafts:v1'),'FSRS/profile polluted');
console.log('PASS draft by writing ID, across question/iframe changes, clear, escaped text, quota memory fallback, no learner log');
