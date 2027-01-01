const fs=require('fs'),vm=require('vm'),assert=require('assert/strict')
const script=fs.readFileSync('dist/voice.js','utf8')
;(async()=>{
 for(const scenario of ['empty','mapped','failed','unavailable']){
 const played=[],spoken=[],prefs={},b={classList:{add(){},remove(){}}}
 const window={addEventListener(){},speechSynthesis:{cancel(){},getVoices:()=>[],speak:u=>spoken.push(u)}}
 if(scenario==='unavailable')delete window.speechSynthesis
 vm.runInNewContext(script,{window,document:{querySelector(){return {content:'test'}},querySelectorAll:()=>[]},location:{protocol:'https:'},fetch:async()=>({ok:true,json:()=>['mapped','failed'].includes(scenario)?{x:'audio/x.mp3'}:{}}),localStorage:{getItem:k=>prefs[k],setItem:(k,v)=>prefs[k]=v},SpeechSynthesisUtterance:class{constructor(text){this.text=text}},Audio:class{constructor(s){this.src=s}pause(){}async play(){played.push(this);if(scenario==='failed')throw Error('decode')}}})
 const v=window.HanziVoice;let notes=0
 for(const rate of [.8,1,1.2]){
 v.set(rate);await v.play('x','重写作业',b,1,()=>notes++)
 if(scenario==='mapped')assert.equal(played.at(-1).playbackRate,rate)
 else if(scenario!=='unavailable'){const u=spoken.at(-1);assert.equal(u.lang,'zh-CN');assert.equal(u.rate,rate);assert.equal(u.text,'重写作业')}
 }
 if(scenario==='empty')assert.equal(played.length,0)
 if(scenario==='mapped')assert.equal(spoken.length,0)
 if(scenario==='unavailable')assert.equal(notes,3)
 v.stop()
 }
 console.log('PASS indexed MP3 first, no unindexed requests, failed clip falls back, missing speech not fatal, replay at 3 rates')
})().catch(e=>{console.error(e);process.exitCode=1})
