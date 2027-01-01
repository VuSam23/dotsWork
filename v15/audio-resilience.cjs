'use strict';const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),source=fs.readFileSync('dist/voice.js','utf8');
function setup({voices=[{lang:'zh-CN',name:'Mandarin'}],map='ready',audio='ok'}={}){
 const marks=new Set(),calls=[],notes=[],timers=new Map();let timer=0,paused=0;const b={classList:{contains:k=>marks.has(k),add:k=>marks.add(k),remove:k=>marks.delete(k)}};
 const window={addEventListener(){},speechSynthesis:{cancel(){},getVoices:()=>voices,speak(u){calls.push({type:'speak',lang:u.lang,voice:u.voice?.lang});u.onend?.()}}};
 const ctx={window,document:{querySelector(){return {content:'revision'}},querySelectorAll:()=>[b]},location:{protocol:'https:'},fetch:()=>map==='hang'?new Promise(()=>{}):Promise.resolve({ok:true,json:()=>Promise.resolve(map==='missing'?{}:{x:'audio/x.mp3'})}),localStorage:{getItem(){},setItem(){}},SpeechSynthesisUtterance:class{constructor(t){this.text=t}},Audio:class{constructor(s){this.src=s}pause(){paused++}play(){calls.push({type:'mp3',src:this.src});return audio==='hang'?new Promise(()=>{}):Promise.resolve()}},setTimeout(f,ms){const id=++timer;timers.set(id,{f,ms});return id},clearTimeout(id){timers.delete(id)}};
 vm.runInNewContext(source,ctx);return {v:window.HanziVoice,b,calls,notes,marks,timers,paused:()=>paused,fire(){for(const [k,t] of [...timers]){timers.delete(k);t.f()}},play(){return this.v.play('x','重写',b,1,m=>notes.push(m))}};
}
const next=()=>new Promise(r=>setImmediate(r));const guard=p=>Promise.race([p,new Promise((_,reject)=>{const t=setTimeout(()=>reject(Error('play promise never settled')),200);t.unref?.()})]);
(async()=>{
 let e=setup({map:'missing',voices:[{lang:'en-US'}]});await e.play();assert(!e.calls.some(a=>a.type==='speak'),'non-Chinese voice used');assert(e.notes.some(n=>n.includes('giọng tiếng Trung')));assert(!e.marks.has('playing'));
 e=setup({map:'missing',voices:[{lang:'en-US'},{lang:'zh-Hans-CN'}]});await e.play();assert.equal(e.calls.at(-1).voice,'zh-Hans-CN');assert(!e.marks.has('playing'));
 e=setup({map:'hang'});let p=e.play();await next();assert(e.timers.size>0,'map hang no deadline');e.fire();await guard(p);assert.equal(e.calls.at(-1).type,'speak');assert(!e.marks.has('playing'));assert(e.notes.some(n=>n.includes('MP3')));
 e=setup({audio:'hang'});p=e.play();await next();assert.equal(e.calls[0].type,'mp3');assert(e.timers.size>0,'audio startup hangs forever');e.fire();await guard(p);assert.equal(e.calls.at(-1).type,'speak');assert(e.paused()>0);
 e=setup({map:'hang'});p=e.play();await next();e.v.stop();e.fire();await guard(p);assert.equal(e.calls.length,0);assert.equal(e.notes.length,0);assert(!e.marks.has('playing'));
 console.log('PASS map/audio timeout, Mandarin voice selection, no fallback to explicit non-Chinese voice, stop cancels late notices, no stuck playing');
})().catch(e=>{console.error(e);process.exitCode=1})
