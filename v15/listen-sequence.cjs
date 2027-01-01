'use strict'
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const src=fs.readFileSync('dist/voice.js','utf8'),map=JSON.parse(fs.readFileSync('dist/audio_map.json','utf8')),catalog=JSON.parse(fs.readFileSync('dist/catalog.js','utf8').replace(/^const HS=/,'').trim().replace(/;$/,''))
const ids=catalog.contexts[33].items.slice(0,3).map(x=>x.line_id)
function setup({mapping=map,fail=false}={}){
 const audios=[],calls=[],timers=new Map();let t=0
 const ctx={window:{addEventListener(){},speechSynthesis:{cancel(){},speak(){throw Error('no fallback')} }},document:{querySelector(){return {content:'testrev'}},querySelectorAll(){return []}},localStorage:{getItem(){return null}},location:{protocol:'https:'},fetch:()=>Promise.resolve({ok:true,json:()=>Promise.resolve(mapping)}),Audio:class{constructor(s){this.src=s;audios.push(this)}pause(){this.paused=true}play(){calls.push(this.src);return fail?Promise.reject(Error('blocked')):Promise.resolve()}},setTimeout(f,ms){const id=++t;timers.set(id,{f,ms});return id},clearTimeout(id){timers.delete(id)}}
 vm.runInNewContext(src,ctx);return {v:ctx.window.HanziVoice,calls,audios,timers}
}
const tick=()=>new Promise(r=>setImmediate(r))
;(async()=>{
 for(const p of catalog.contexts.slice(33,53)){assert.equal(p.items.length,6);for(const l of p.items.slice(0,3)){assert(map[l.line_id]);assert(fs.existsSync('dist/'+map[l.line_id]))}}
 let e=setup(),progress=[],done=0,err=0
 await e.v.playSequence(ids,1,n=>progress.push(n),()=>done++,()=>err++)
 assert.equal(e.calls.length,1);assert.equal(done,0);assert.deepEqual(progress,[1])
 const stale=e.audios[0].onended;e.audios[0].onended();await tick();assert.equal(e.calls.length,2);assert.deepEqual(progress,[1,2]);assert.equal(done,0);stale();await tick();assert.equal(e.calls.length,2)
 e.audios[0].onended();await tick();assert.equal(e.calls.length,3);assert.equal(done,0);e.audios[0].onended();await tick();assert.equal(done,1);assert.equal(err,0);assert.equal(e.audios.length,1)
 assert.deepEqual(e.calls,ids.map(id=>map[id]+'?v=testrev'));assert.equal(e.timers.size,0)
 e=setup();progress=[];done=0;err=0;await e.v.playSequence(ids,1,n=>progress.push(n),()=>done++,()=>err++);const late=e.audios[0].onended;e.v.stop();late();await tick();assert.equal(e.calls.length,1);assert.equal(done,0);assert.equal(err,0);assert.equal(e.timers.size,0)
 e=setup({mapping:{}});await e.v.playSequence(ids,1,()=>{},()=>done++,()=>err++);assert.equal(e.calls.length,0);assert.equal(err,1);assert.equal(done,0)
 e=setup({fail:true});await e.v.playSequence(ids,1,()=>{},()=>done++,()=>err++);assert.equal(e.calls.length,1);assert.equal(err,2);assert.equal(done,0)
 e=setup();await e.v.playSequence(ids,1,()=>{},()=>done++,()=>err++);const timeout=[...e.timers.values()].find(x=>x.ms===45000);assert(timeout);timeout.f();assert.equal(err,3);assert.equal(done,0);assert.equal(e.timers.size,0)
 console.log('PASS 20 packs, 60 source-exact mapped clips; sequenced on ended, no duplicate/stale advance, no fallback, missing/error/timeout, no premature completion')
})().catch(e=>{console.error(e);process.exitCode=1})
