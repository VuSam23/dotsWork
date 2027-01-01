/* Read only the packaged index. Never request a guessed filename. */
window.HanziVoice=(()=>{
 let clips={},active=null,token=0,speed,sequenceTimer=null
 const key='hanzi-lab:audio-speed:v13'
 try{speed=Number(localStorage.getItem(key))}catch{}
 const valid=x=>[0.8,1,1.2].includes(x)
 const revision=document.querySelector('meta[name=revision]')?.content||new URLSearchParams(location.search).get('v')||'1'
 const ready=location.protocol==='file:'?Promise.resolve():fetch('audio_map.json?v='+revision)
  .then(r=>r.ok?r.json():{}).then(map=>{if(map&&typeof map==='object')clips=map}).catch(()=>{})
 // Bounded waits for map and media startup. VM without timers keeps the direct promise.
 function withDeadline(promise,ms){
  if(typeof setTimeout!=='function')return Promise.resolve(promise)
  return new Promise((resolve,reject)=>{
   const timer=setTimeout(()=>reject(Error('audio startup timeout')),ms)
   Promise.resolve(promise).then(value=>{clearTimeout(timer);resolve(value)},error=>{clearTimeout(timer);reject(error)})
  })
 }
 function rate(old=1){return valid(speed)?speed:old}
 function set(n){if(!valid(n))return;speed=n;try{localStorage.setItem(key,String(n))}catch{};if(active)active.playbackRate=n}
 function stop(){
  token++
  if(sequenceTimer!==null){clearTimeout(sequenceTimer);sequenceTimer=null}
  if(active){active.onerror=null;active.onended=null;active.pause();active=null}
  try{window.speechSynthesis?.cancel()}catch{}
  document.querySelectorAll('.playing').forEach(x=>x.classList.remove('playing'))
 }
 async function play(id,text,b,old=1,notice=()=>{},onComplete){
  const toggle=b.classList.contains?.('playing')
  stop()
  if(toggle)return
  const ticket=token
  b.classList.add('playing')
  const done=()=>{if(ticket===token){active=null;b.classList.remove('playing')}}
  // Only natural playback completion unlocks the lesson's answer feedback.
  const finished=()=>{if(ticket===token){done();onComplete?.()}}
  let fallbackUsed=false
  function fallback(reason){
   if(ticket!==token||fallbackUsed)return
   fallbackUsed=true
   if(active){active.onerror=null;active.pause();active=null}
   const fail=()=>{if(ticket===token){done();notice('Không có giọng tiếng Trung. Hãy kiểm tra giọng đọc trên thiết bị.')}}
   try{
    const synth=window.speechSynthesis
    if(!synth)return fail()
    const u=new SpeechSynthesisUtterance(text)
    u.lang='zh-CN';u.rate=rate(old)
    const voices=synth.getVoices?.()||[]
    const voice=voices.find(v=>/^(?:zh(?:[-_]Hans)?[-_]CN|zh[-_]Hans|cmn(?:[-_]Hans)?[-_]CN|cmn)$/i.test(v.lang))
    // If the browser explicitly lists only non-target voices, never let it read Mandarin through an unrelated voice.
    if(voices.length&&!voice)return fail()
    if(voice)u.voice=voice
    if(reason)notice('Không có hoặc chưa tải được MP3. Đang dùng giọng tiếng Trung trên thiết bị.')
    u.onend=finished;u.onerror=e=>['canceled','interrupted'].includes(e.error)?done():fail()
    synth.speak(u)
   }catch{fail()}
  }
  try{await withDeadline(ready,4500)}catch{fallback('map');return}
  if(ticket!==token)return
  const src=(window.HanziPendingAudio?.includes(id)?null:clips[id])
  if(!src||!/^audio\/[\w-]+\.mp3$/.test(src))return fallback(id?'no_clip':null)
  try{
   active=new Audio(src+'?v='+encodeURIComponent(revision));active.playbackRate=rate(old)
   active.onended=finished;active.onerror=()=>fallback('media')
   await withDeadline(active.play(),8000)
  }catch{fallback('media')}
 }
 // Independent listening sequence: exact mapped MP3s only. Never use a different sound or reveal before all three end.
 async function playSequence(ids,old=1,progress=()=>{},done=()=>{},error=()=>{}){
  stop();const ticket=token
  const validTicket=()=>ticket===token
  const fail=()=>{if(!validTicket())return;stop();error()}
  if(!Array.isArray(ids)||ids.length!==3||new Set(ids).size!==3)return fail()
  try{await withDeadline(ready,4500)}catch{return fail()}
  if(!validTicket())return
  const paths=ids.map(id=>(window.HanziPendingAudio?.includes(id)?null:clips[id]))
  if(paths.some(p=>typeof p!=='string'||!/^audio\/[\w-]+\.mp3$/.test(p)))return fail()
  let index=0,generation=0
  let a
  try{a=active=new Audio(paths[0]+'?v='+encodeURIComponent(revision))}catch{return fail()}
  async function start(){
   if(!validTicket()||active!==a)return
   const g=++generation
   const current=()=>validTicket()&&active===a&&generation===g
   if(sequenceTimer!==null){clearTimeout(sequenceTimer);sequenceTimer=null}
   if(index>0)a.src=paths[index]+'?v='+encodeURIComponent(revision)
   a.playbackRate=rate(old)
   a.onended=()=>{
    if(!current())return
    generation++;if(sequenceTimer!==null){clearTimeout(sequenceTimer);sequenceTimer=null}
    if(++index===paths.length){stop();done();return}
    start()
   }
   a.onerror=()=>{if(current())fail()}
   progress(index+1)
   sequenceTimer=setTimeout(()=>{if(current())fail()},45000)
   try{await withDeadline(a.play(),8000)}catch{if(current())fail()}
  }
  await start()
 }
 window.addEventListener('pagehide',stop)
 return {rate,set,play,playSequence,stop,ready}
})()
