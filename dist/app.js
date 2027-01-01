
"use strict";
const revision=document.querySelector('meta[name=revision]')?.content||'local'
const $=s=>document.querySelector(s),main=$('main'),dlg=$('dialog'),popup=$('#popup')
const paths=[['hoc','BookOpen','Học'],['ngu-canh','Headphones','Ngữ cảnh'],['noi-viet','Languages','Nói & Viết'],['kho','Search','Tra cứu']]
const modes=[['cards','Layers','Thẻ từ'],['listening','Headphones','Luyện nghe'],['production','Languages','Dịch câu'],['talk','MessagesSquare','Hội thoại']]
const category=[['words','BookOpen','Từ vựng'],['grammar','TextQuote','Ngữ pháp'],['chars','WholeWord','Chữ Hán']]
const icons={}
function I(k){return icons[k]??=lucide.createElement(lucide[k]).outerHTML}
const escapeHTML=value=>String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
const norm=x=>x.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('đ','d').trim()
const pos=w=>w.pos.map(i=>({v:'động từ',n:'danh từ',adj:'tính từ',prep:'giới từ',adv:'phó từ'}[i]||i)).join(', ').replace(/^./,s=>s.toUpperCase())
const zh=(x,cls='')=>`<span class="zh ${cls}" lang="zh-CN">${x}</span>`
const title=w=>w.hanzi||w.pattern||w.char
const meaning=w=>displayMeaning(w.meaning_vi)||w.name_vi||(Array.isArray(w.han_viet)?w.han_viet.join(', '):w.han_viet)||'Chưa có âm Hán Việt'
let all=[...db.words,...db.grammar], lookup=Object.fromEntries([...all,...db.chars].map(w=>[w.id,w]))
const storageKey='hanzi-lab:study'
let persisted=true
const hasCourse=typeof Course!=='undefined'
let state=Engine.fresh()
if(hasCourse)state.daily_new_cap=6
let storageError=false,unsavedProgress=false,rawStorageBackup=null,lastStudyRaw=null,storageConflict=false,stagedAgainst=null
try{
 const raw=localStorage.getItem(storageKey)
 rawStorageBackup=raw;lastStudyRaw=raw
 if(raw)state=readProfile(raw,true)
}catch{persisted=false;storageError=true}
rebuild()
let timer
function toast(msg){const t=$('#toast'),h=document.querySelector('header');if(h&&h.getBoundingClientRect&&t.style?.setProperty)t.style.setProperty('--toast-top',Math.max(12,Math.ceil(h.getBoundingClientRect().bottom)+8)+'px');t.textContent=msg;clearTimeout(timer);timer=setTimeout(()=>t.textContent='',2000)}
function updateStorageWarning(){
 let warning=document.getElementById?.('storage-warning')
 if(persisted&&!storageError&&!unsavedProgress){warning?.remove();return}
 if(!warning){
  if(!document.createElement||!main?.before)return;
  warning=document.createElement('section');warning.id='storage-warning';warning.className='wrap panel stack';warning.setAttribute('role','alert')
  main.before(warning)
 }
 warning.textContent=storageConflict?'Hồ sơ đã thay đổi ở tab khác. Đã chặn lưu từ tab này để không ghi đè bản mới. Xuất hồ sơ đang học nếu có thay đổi riêng, rồi tải lại trang để nhận bản mới.':storageError?'Không đọc được hồ sơ cũ. Bản lưu trước vẫn được giữ nguyên; hãy xuất bản gốc để sao lưu.':'Bộ nhớ trình duyệt không lưu được tiến độ mới. Bản lưu trước không bị ghi đè. Xuất hồ sơ hiện tại trước khi tải lại hoặc đóng trang.'
 const exportCurrent=document.createElement('button');exportCurrent.dataset.action='export';exportCurrent.className='btn outline';exportCurrent.textContent='Xuất hồ sơ đang học';warning.append(exportCurrent)
 const exportOld=document.createElement('button');exportOld.dataset.action='export-stored';exportOld.className='btn outline';exportOld.textContent='Xuất bản lưu gốc';warning.append(exportOld)
}
function flagStudyConflict(){storageConflict=true;persisted=false;updateStorageWarning()}
function checkStudyConflict(){
 if(storageConflict)return true
 try{if(localStorage.getItem(storageKey)!==lastStudyRaw){flagStudyConflict();return true}}catch{}
 return false
}
function save(){
 if(storageError||checkStudyConflict()){persisted=false;unsavedProgress=true;updateStorageWarning();return false}
 try{
  const raw=JSON.stringify(state);localStorage.setItem(storageKey,raw)
  const observed=localStorage.getItem(storageKey)
  if(observed!==raw){persisted=false;unsavedProgress=true;if(observed!==lastStudyRaw)flagStudyConflict();else updateStorageWarning();return false}
  lastStudyRaw=raw;persisted=true;unsavedProgress=false;rawStorageBackup=null;updateStorageWarning();return true
 }catch{persisted=false;unsavedProgress=true;updateStorageWarning();return false}
}
window.addEventListener('beforeunload',e=>{if(unsavedProgress||storageError){e.preventDefault();e.returnValue=''}})
const btn=(action,label,classes='',v='',aria='',pressed=undefined)=>`<button class="${classes}" data-action="${action}" data-v="${escapeHTML(v)}" ${aria?`aria-label="${aria}" title="${aria}"`:''} ${pressed===undefined?'':`aria-pressed="${pressed}"`}>${label}</button>`
const sound=(text,cls='')=>btn(db.audio[text]?'play':'speak',I('Volume2'),'sound '+cls,db.audio[text]||text,'Nghe phát âm')
const wordSound=(w,fallback=w.hanzi,cls='')=>{if(hasCourse&&w.hanzi&&Engine.isCore(w))return btn('word-audio',I('Volume2'),'sound '+cls,w.id,'Nghe phát âm');const a=HS.v11?.vocab?.audio_by_id?.[w.id];return a?btn('speak',I('Volume2'),'sound '+cls,a.zh,'Nghe phát âm trong cụm'):sound(fallback,cls)}
const tabs=(list,active,act)=>`<div class="tabs">${list.map(([id,ic,name])=>btn(act,I(ic)+name,active===id?'on':'',id)).join('')}</div>`
const opts=(arr,v)=>arr.map(([k,l])=>`<option value="${k}" ${v==k?'selected':''}>${l}</option>`).join('')
const rating=()=>`<div class="practice">${btn('rate','Lại','fail','fail')}${btn('rate','Cần gợi ý','hint','hint')}${btn('rate','Tốt','','pass')}</div>`
const search=(id,hint,query='')=>`<label class="search">${I('Search')}<input id="${id}" type="search" aria-label="${hint}" placeholder="${hint}" value="${escapeHTML(query)}"></label>`
const mark=w=>btn('mark',I('Bookmark'),'mark '+(state.saved.includes(w.id)?'marked':''),w.id,state.saved.includes(w.id)?'Bỏ lưu':'Lưu thẻ')
const smallHeading=(ic,label)=>`<div class="eyebrow">${I(ic)}${label}</div>`
const header=(ic,label,h,extra='')=>`<div class="top between"><div>${smallHeading(ic,label)}<h1>${h}</h1></div>${extra}</div>`
const currentSpeed=()=>window.HanziVoice?.rate(state.rate)??state.rate
const rateSelect=()=>`<select aria-label="Tốc độ đọc" class="rate">${opts([...new Set([.8,1,1.2,currentSpeed()])].map(n=>[n,n+'×']),currentSpeed())}</select>`
let page,back=false,answer=false,draft='',q='',cat='words',kq='',railY=0,dialogStep=0
let player=null

// L-01: isolated minimal pairs. Optional device speech only; no existing clip is repurposed.
const tone13Pairs=[[{"zh":"妈","pinyin":"mā","vi":"mẹ","tone":1},{"zh":"马","pinyin":"mǎ","vi":"ngựa","tone":3}],[{"zh":"八","pinyin":"bā","vi":"tám","tone":1},{"zh":"把","pinyin":"bǎ","vi":"nắm, cầm","tone":3}],[{"zh":"班","pinyin":"bān","vi":"lớp","tone":1},{"zh":"板","pinyin":"bǎn","vi":"tấm ván","tone":3}],[{"zh":"包","pinyin":"bāo","vi":"túi","tone":1},{"zh":"饱","pinyin":"bǎo","vi":"no","tone":3}],[{"zh":"杯","pinyin":"bēi","vi":"cốc","tone":1},{"zh":"北","pinyin":"běi","vi":"phía bắc","tone":3}],[{"zh":"冰","pinyin":"bīng","vi":"băng","tone":1},{"zh":"饼","pinyin":"bǐng","vi":"bánh","tone":3}],[{"zh":"猜","pinyin":"cāi","vi":"đoán","tone":1},{"zh":"彩","pinyin":"cǎi","vi":"màu sắc","tone":3}],[{"zh":"灯","pinyin":"dēng","vi":"đèn","tone":1},{"zh":"等","pinyin":"děng","vi":"đợi","tone":3}],[{"zh":"低","pinyin":"dī","vi":"thấp","tone":1},{"zh":"底","pinyin":"dǐ","vi":"đáy","tone":3}],[{"zh":"东","pinyin":"dōng","vi":"phía đông","tone":1},{"zh":"懂","pinyin":"dǒng","vi":"hiểu","tone":3}],[{"zh":"多","pinyin":"duō","vi":"nhiều","tone":1},{"zh":"朵","pinyin":"duǒ","vi":"lượng từ cho hoa","tone":3}],[{"zh":"该","pinyin":"gāi","vi":"nên","tone":1},{"zh":"改","pinyin":"gǎi","vi":"sửa","tone":3}],[{"zh":"关","pinyin":"guān","vi":"đóng","tone":1},{"zh":"管","pinyin":"guǎn","vi":"quản lý","tone":3}],[{"zh":"哭","pinyin":"kū","vi":"khóc","tone":1},{"zh":"苦","pinyin":"kǔ","vi":"đắng, khổ","tone":3}],[{"zh":"七","pinyin":"qī","vi":"bảy","tone":1},{"zh":"起","pinyin":"qǐ","vi":"dậy","tone":3}],[{"zh":"区","pinyin":"qū","vi":"khu vực","tone":1},{"zh":"取","pinyin":"qǔ","vi":"lấy","tone":3}],[{"zh":"三","pinyin":"sān","vi":"ba","tone":1},{"zh":"伞","pinyin":"sǎn","vi":"ô, dù","tone":3}],[{"zh":"汤","pinyin":"tāng","vi":"canh","tone":1},{"zh":"躺","pinyin":"tǎng","vi":"nằm","tone":3}],[{"zh":"西","pinyin":"xī","vi":"phía tây","tone":1},{"zh":"洗","pinyin":"xǐ","vi":"rửa","tone":3}],[{"zh":"星","pinyin":"xīng","vi":"sao","tone":1},{"zh":"醒","pinyin":"xǐng","vi":"tỉnh","tone":3}],[{"zh":"烟","pinyin":"yān","vi":"khói","tone":1},{"zh":"眼","pinyin":"yǎn","vi":"mắt","tone":3}],[{"zh":"衣","pinyin":"yī","vi":"áo","tone":1},{"zh":"椅","pinyin":"yǐ","vi":"ghế","tone":3}]]
// L-02: same listening workflow, separate source-checked tone 2/4 pairs.
const tone24Pairs=[[{"zh":"白","pinyin":"bái","vi":"trắng","tone":2},{"zh":"败","pinyin":"bài","vi":"thất bại","tone":4}],[{"zh":"鼻","pinyin":"bí","vi":"mũi","tone":2},{"zh":"必","pinyin":"bì","vi":"nhất định, phải","tone":4}],[{"zh":"才","pinyin":"cái","vi":"mới, tài năng","tone":2},{"zh":"菜","pinyin":"cài","vi":"rau, món ăn","tone":4}],[{"zh":"常","pinyin":"cháng","vi":"thường","tone":2},{"zh":"唱","pinyin":"chàng","vi":"hát","tone":4}],[{"zh":"词","pinyin":"cí","vi":"từ ngữ","tone":2},{"zh":"次","pinyin":"cì","vi":"lần","tone":4}],[{"zh":"烦","pinyin":"fán","vi":"phiền","tone":2},{"zh":"饭","pinyin":"fàn","vi":"cơm","tone":4}],[{"zh":"房","pinyin":"fáng","vi":"phòng","tone":2},{"zh":"放","pinyin":"fàng","vi":"đặt, thả","tone":4}],[{"zh":"寒","pinyin":"hán","vi":"lạnh","tone":2},{"zh":"汉","pinyin":"hàn","vi":"Hán","tone":4}],[{"zh":"环","pinyin":"huán","vi":"vòng","tone":2},{"zh":"换","pinyin":"huàn","vi":"đổi","tone":4}],[{"zh":"活","pinyin":"huó","vi":"sống","tone":2},{"zh":"货","pinyin":"huò","vi":"hàng hóa","tone":4}],[{"zh":"急","pinyin":"jí","vi":"gấp","tone":2},{"zh":"寄","pinyin":"jì","vi":"gửi","tone":4}],[{"zh":"离","pinyin":"lí","vi":"rời, cách","tone":2},{"zh":"力","pinyin":"lì","vi":"sức lực","tone":4}],[{"zh":"连","pinyin":"lián","vi":"nối liền","tone":2},{"zh":"练","pinyin":"liàn","vi":"luyện","tone":4}],[{"zh":"凉","pinyin":"liáng","vi":"mát","tone":2},{"zh":"亮","pinyin":"liàng","vi":"sáng","tone":4}],[{"zh":"流","pinyin":"liú","vi":"chảy","tone":2},{"zh":"六","pinyin":"liù","vi":"sáu","tone":4}],[{"zh":"毛","pinyin":"máo","vi":"lông","tone":2},{"zh":"帽","pinyin":"mào","vi":"mũ","tone":4}],[{"zh":"名","pinyin":"míng","vi":"tên","tone":2},{"zh":"命","pinyin":"mìng","vi":"mệnh, mạng sống","tone":4}],[{"zh":"爬","pinyin":"pá","vi":"leo","tone":2},{"zh":"怕","pinyin":"pà","vi":"sợ","tone":4}],[{"zh":"旁","pinyin":"páng","vi":"bên cạnh","tone":2},{"zh":"胖","pinyin":"pàng","vi":"béo","tone":4}],[{"zh":"人","pinyin":"rén","vi":"người","tone":2},{"zh":"认","pinyin":"rèn","vi":"nhận, nhận ra","tone":4}],[{"zh":"鞋","pinyin":"xié","vi":"giày","tone":2},{"zh":"谢","pinyin":"xiè","vi":"cảm ơn","tone":4}],[{"zh":"文","pinyin":"wén","vi":"văn, chữ viết","tone":2},{"zh":"问","pinyin":"wèn","vi":"hỏi","tone":4}]]
// L-03: paired written initials and equal pinyin remainder/tone; i has contextual sound quality.
const initialPairs=[[{"zh":"早","pinyin":"zǎo","vi":"sớm","initial":"z"},{"zh":"找","pinyin":"zhǎo","vi":"tìm","initial":"zh"}],[{"zh":"组","pinyin":"zǔ","vi":"nhóm","initial":"z"},{"zh":"主","pinyin":"zhǔ","vi":"chủ, chính","initial":"zh"}],[{"zh":"暂","pinyin":"zàn","vi":"tạm thời","initial":"z"},{"zh":"站","pinyin":"zhàn","vi":"đứng, trạm","initial":"zh"}],[{"zh":"增","pinyin":"zēng","vi":"tăng","initial":"z"},{"zh":"争","pinyin":"zhēng","vi":"tranh giành","initial":"zh"}],[{"zh":"字","pinyin":"zì","vi":"chữ","initial":"z"},{"zh":"质","pinyin":"zhì","vi":"chất, chất lượng","initial":"zh"}],[{"zh":"自","pinyin":"zì","vi":"tự, bản thân","initial":"z"},{"zh":"志","pinyin":"zhì","vi":"chí hướng","initial":"zh"}],[{"zh":"资","pinyin":"zī","vi":"vốn, tư liệu","initial":"z"},{"zh":"知","pinyin":"zhī","vi":"biết","initial":"zh"}],[{"zh":"层","pinyin":"céng","vi":"tầng","initial":"c"},{"zh":"城","pinyin":"chéng","vi":"thành phố","initial":"ch"}],[{"zh":"操","pinyin":"cāo","vi":"thao tác, tập","initial":"c"},{"zh":"超","pinyin":"chāo","vi":"vượt","initial":"ch"}],[{"zh":"粗","pinyin":"cū","vi":"thô, to","initial":"c"},{"zh":"初","pinyin":"chū","vi":"ban đầu","initial":"ch"}],[{"zh":"村","pinyin":"cūn","vi":"làng","initial":"c"},{"zh":"春","pinyin":"chūn","vi":"mùa xuân","initial":"ch"}],[{"zh":"词","pinyin":"cí","vi":"từ ngữ","initial":"c"},{"zh":"迟","pinyin":"chí","vi":"muộn","initial":"ch"}],[{"zh":"岁","pinyin":"suì","vi":"tuổi","initial":"s"},{"zh":"睡","pinyin":"shuì","vi":"ngủ","initial":"sh"}],[{"zh":"三","pinyin":"sān","vi":"ba","initial":"s"},{"zh":"山","pinyin":"shān","vi":"núi","initial":"sh"}],[{"zh":"森","pinyin":"sēn","vi":"rừng","initial":"s"},{"zh":"深","pinyin":"shēn","vi":"sâu","initial":"sh"}],[{"zh":"速","pinyin":"sù","vi":"tốc độ","initial":"s"},{"zh":"树","pinyin":"shù","vi":"cây","initial":"sh"}],[{"zh":"诉","pinyin":"sù","vi":"nói, tố cáo","initial":"s"},{"zh":"束","pinyin":"shù","vi":"bó","initial":"sh"}],[{"zh":"塑","pinyin":"sù","vi":"nặn, đúc","initial":"s"},{"zh":"术","pinyin":"shù","vi":"thuật, kỹ thuật","initial":"sh"}],[{"zh":"四","pinyin":"sì","vi":"bốn","initial":"s"},{"zh":"是","pinyin":"shì","vi":"là","initial":"sh"}],[{"zh":"司","pinyin":"sī","vi":"quản lý, phụ trách","initial":"s"},{"zh":"师","pinyin":"shī","vi":"thầy, người có nghề","initial":"sh"}],[{"zh":"思","pinyin":"sī","vi":"suy nghĩ","initial":"s"},{"zh":"失","pinyin":"shī","vi":"mất","initial":"sh"}],[{"zh":"死","pinyin":"sǐ","vi":"chết","initial":"s"},{"zh":"始","pinyin":"shǐ","vi":"bắt đầu","initial":"sh"}]]
let toneRound=null,toneTicket=0,toneTimer=null
function toneShuffle(values,random=Math.random){
 const a=[...values];for(let i=a.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a
}
function toneQuestions(pairs,random=Math.random){
 const selected=toneShuffle(pairs,random).slice(0,5)
 return toneShuffle(selected.flatMap(pair=>pair.map(item=>({...item,pair}))),random)
}
function tone13Questions(random=Math.random){return toneQuestions(tone13Pairs,random)}
function tone24Questions(random=Math.random){return toneQuestions(tone24Pairs,random)}
function initialQuestions(random=Math.random){
 const groups=toneShuffle(['z','c','s'],random)
 const selected=groups.flatMap((g,i)=>toneShuffle(initialPairs.filter(pair=>pair[0].initial===g),random).slice(0,i<2?2:1))
 return toneShuffle(selected.flatMap(pair=>pair.map(item=>({...item,pair}))),random)
}
const listeningChoice=item=>item.initial??item.tone
const listeningOptions=(r,q)=>r.mode==='initial'?q.pair.map(listeningChoice):r.tones
const listeningLabel=(r,value)=>r.mode==='initial'?'Âm đầu '+value:'Thanh '+value
const listeningOpenAction=r=>r.mode==='initial'?'initial-open':r.mode==='24'?'tone24-open':'tone-open'
const listeningValue=(r,v)=>r.mode==='initial'?String(v):Number(v)
function stopTone(){
 toneTicket++;if(toneTimer!==null){clearTimeout(toneTimer);toneTimer=null}
 if(toneRound?.status==='playing')toneRound.status='idle'
}
function tonePage(focus=''){
 const r=toneRound;if(!r)return
 const q=r.questions[r.index],is24=r.mode==='24',isInitial=r.mode==='initial',openAction=listeningOpenAction(r)
 const note='Giọng đọc tiếng Trung trên thiết bị · chưa có MP3 riêng. Bài luyện độc lập, không tính FSRS.'
 let body
 if(!q)body=`<p>Đúng lần đầu: <strong>${r.correct}/${r.questions.length}</strong></p><p>Đây là kết quả lượt luyện, không phải điểm phát âm.</p>${btn(openAction,'Luyện lượt mới','primary')}`
 else {
  const done=r.status==='answered',playing=r.status==='playing',heard=r.status==='ready'
  const message={idle:isInitial?'Bấm nghe rồi chọn phụ âm đầu.':'Bấm nghe rồi chọn thanh vừa nghe.',playing:'Đang phát…',ready:isInitial?'Đã phát xong. Bạn nghe âm đầu nào?':'Đã phát xong. Bạn nghe thanh nào?',error:'Chưa nghe được. Kiểm tra giọng tiếng Trung trên thiết bị và thử lại.'}[r.status]||''
  body=`<p>Lượt ${r.index+1}/${r.questions.length}</p>
  <p class="muted">${isInitial?'z/c/s: đầu lưỡi gần răng trên; zh/ch/sh: đầu lưỡi lùi về sau lợi. Cặp có cùng thanh và phần vần viết bằng pinyin; âm i có thể khác theo âm đầu.':is24?'Thanh 2: đi lên. Thanh 4: đi xuống dứt khoát.':'Thanh 1: cao, ngang. Thanh 3: xuống thấp; khi đọc riêng có thể lên lại.'}</p>
  ${done?'':`<button class="btn primary" data-action="tone-play" ${playing?'disabled':''}>${playing?'Đang phát…':heard?'Nghe lại':'Nghe âm'}</button>
   <p id="tone-status" role="status">${message}</p>
   <div class="grid" role="group" aria-label="${isInitial?'Chọn phụ âm đầu':'Chọn thanh điệu'}">
   ${listeningOptions(r,q).map(t=>`<button class="outline" data-action="tone-answer" data-v="${t}" ${heard?'':'disabled'}>${listeningLabel(r,t)}</button>`).join('')}</div>`}
  ${done?`<p class="${r.chosen===listeningChoice(q)?'good':'bad'}" role="status">${r.chosen===listeningChoice(q)?'Đúng':'Chưa đúng'} · Âm vừa phát: ${zh(q.zh)} · ${escapeHTML(q.pinyin)} · ${isInitial?'âm đầu '+q.initial:'thanh '+q.tone}</p>
   <div class="stack">${q.pair.map(x=>`<div class="between wraprow"><p>${zh(x.zh)} · ${escapeHTML(x.pinyin)} · ${escapeHTML(x.vi)}</p>${btn('tone-compare',isInitial?'Nghe '+x.initial:'Nghe thanh '+x.tone,'outline',listeningChoice(x))}</div>`).join('')}</div>
   <small>Âm và nghĩa đối chiếu AI từ danh sách chữ HSK; chưa duyệt bản ngữ.</small>
   ${btn('tone-next','Câu tiếp','primary')}`:''}`
 }
 modal(isInitial?'Phân biệt âm đầu':is24?'Phân biệt thanh 2 và 4':'Phân biệt thanh 1 và 3',`<div class="stack" id="tone-drill"><small>${note}</small>${body}</div>`)
 if(focus)$(`#tone-drill [data-action="${focus}"]`)?.focus()
}
function openToneRound(mode='13'){
 if((session&&!session.done)||!['13','24','initial'].includes(mode))return
 stop();toneRound={mode,tones:mode==='initial'?[]:mode==='24'?[2,4]:[1,3],questions:mode==='initial'?initialQuestions():mode==='24'?tone24Questions():tone13Questions(),index:0,status:'idle',correct:0,chosen:null};tonePage('tone-play')
}
function tonePlay(){
 const r=toneRound;if(!r||!r.questions[r.index]||['playing','answered'].includes(r.status)||!$('#tone-drill'))return
 stop()
 const ticket=++toneTicket,q=r.questions[r.index],synth=window.speechSynthesis
 const finish=ok=>{
  if(ticket!==toneTicket||toneRound!==r||!dlg.open||!$('#tone-drill'))return
  if(toneTimer!==null){clearTimeout(toneTimer);toneTimer=null}
  r.status=ok?'ready':'error';toneTicket++;tonePage(ok?'tone-answer':'tone-play')
 }
 try{
  const voice=(synth?.getVoices?.()||[]).find(v=>/^(?:zh(?:[-_]Hans)?[-_]CN|zh[-_]Hans|cmn(?:[-_]Hans)?[-_]CN|cmn)$/i.test(v.lang))
  // Strict for tone drills: never guess the language when an explicit Mandarin voice is absent.
  if(!voice||!synth){finish(false);return}
  const u=new SpeechSynthesisUtterance(q.zh);u.lang='zh-CN';u.voice=voice;u.rate=1
  r.status='playing';tonePage();u.onend=()=>finish(true);u.onerror=()=>finish(false)
  toneTimer=setTimeout(()=>{if(ticket===toneTicket){finish(false);synth.cancel()}},8000)
  synth.speak(u)
 }catch{finish(false)}
}
function toneAnswer(value){
 const r=toneRound;if(!r||r.status!=='ready'||!$('#tone-drill'))return
 const q=r.questions[r.index],n=listeningValue(r,value);if(!q||!listeningOptions(r,q).includes(n))return
 r.chosen=n;if(n===listeningChoice(q))r.correct++;r.status='answered';tonePage('tone-next')
}
function toneCompare(value,b){
 const r=toneRound;if(!r||r.status!=='answered'||!$('#tone-drill'))return
 const q=r.questions[r.index],n=listeningValue(r,value);if(!q||!listeningOptions(r,q).includes(n))return
 const item=q.pair.find(x=>listeningChoice(x)===n)
 const voice=(window.speechSynthesis?.getVoices?.()||[]).find(v=>/^(?:zh(?:[-_]Hans)?[-_]CN|zh[-_]Hans|cmn(?:[-_]Hans)?[-_]CN|cmn)$/i.test(v.lang))
 if(!voice){toast('Chưa có giọng tiếng Trung trên thiết bị.');return}
 say(item.zh,b)
}
function toneNext(){
 const r=toneRound;if(!r||r.status!=='answered'||!$('#tone-drill'))return
 stop();r.index++;r.status='idle';r.chosen=null;tonePage(r.questions[r.index]?'tone-play':listeningOpenAction(r))
}

// L-04: independent timed oral recall; no grading, microphone, audio, or study writes.
const reflexItems=[{"id":"v_hsk25_0683","target":"会","pinyin":"huì","prompt_vi":"Chiều nay có cuộc họp.","answer_zh":"今天下午有个会。","native_reviewed":false},{"id":"v_hsk25_0678","target":"还","pinyin":"huán","prompt_vi":"Tôi sẽ trả sách cho bạn.","answer_zh":"我会把书还给你。","native_reviewed":false},{"id":"v_hsk25_0506","target":"把","pinyin":"bǎ","prompt_vi":"Hãy đặt cốc lên bàn.","answer_zh":"请把杯子放在桌子上。","native_reviewed":false},{"id":"v_hsk25_0583","target":"得","pinyin":"dé","prompt_vi":"Cô ấy đạt giải nhất.","answer_zh":"她得了第一名。","native_reviewed":false},{"id":"v_hsk25_0587","target":"得","pinyin":"děi","prompt_vi":"Tôi phải đi ngay.","answer_zh":"我得马上走。","native_reviewed":false},{"id":"v_hsk25_0819","target":"如果","pinyin":"rúguǒ","prompt_vi":"Nếu trời mưa, tôi sẽ ở nhà.","answer_zh":"如果下雨，我就在家。","native_reviewed":false},{"id":"v_hsk25_0975","target":"只","pinyin":"zhǐ","prompt_vi":"Tôi chỉ uống một cốc nước.","answer_zh":"我只喝了一杯水。","native_reviewed":false},{"id":"v_hsk25_0519","target":"被","pinyin":"bèi","prompt_vi":"Điện thoại của tôi bị em trai lấy đi.","answer_zh":"我的手机被弟弟拿走了。","native_reviewed":false},{"id":"v_hsk25_0941","target":"用","pinyin":"yòng","prompt_vi":"Hãy viết bằng tiếng Trung.","answer_zh":"请用中文写。","native_reviewed":false},{"id":"v_hsk25_0895","target":"像","pinyin":"xiàng","prompt_vi":"Cậu ấy trông giống bố.","answer_zh":"他长得像他爸爸。","native_reviewed":false},{"id":"v_hsk25_0731","target":"可","pinyin":"kě","prompt_vi":"Hôm nay nóng thật đấy!","answer_zh":"今天可真热啊！","native_reviewed":false},{"id":"v_hsk25_0875","target":"为","pinyin":"wèi","prompt_vi":"Tôi rất vui cho bạn.","answer_zh":"我真为你高兴。","native_reviewed":false},{"id":"v_hsk25_0912","target":"需要","pinyin":"xūyào","prompt_vi":"Tôi cần thêm thời gian.","answer_zh":"我需要更多时间。","native_reviewed":false},{"id":"v_hsk25_0640","target":"干","pinyin":"gàn","prompt_vi":"Anh làm việc ở đây bao lâu rồi?","answer_zh":"你在这儿干了多久了？","native_reviewed":false},{"id":"v_hsk25_0939","target":"应该","pinyin":"yīnggāi","prompt_vi":"Bạn nên nghỉ một lát.","answer_zh":"你应该休息一下。","native_reviewed":false},{"id":"v_hsk25_0544","target":"才","pinyin":"cái","prompt_vi":"Anh ấy mới hai mươi tuổi.","answer_zh":"他才二十岁。","native_reviewed":false},{"id":"v_hsk25_0949","target":"又","pinyin":"yòu","prompt_vi":"Hôm nay anh ấy lại đến rồi.","answer_zh":"他今天又来了。","native_reviewed":false},{"id":"v_hsk25_0981","target":"中","pinyin":"zhōng","prompt_vi":"Trong số những cuốn sách này, tôi thích cuốn này nhất.","answer_zh":"这些书中，我最喜欢这一本。","native_reviewed":false},{"id":"v_hsk25_0635","target":"该","pinyin":"gāi","prompt_vi":"Đến giờ ăn cơm rồi.","answer_zh":"该吃饭了。","native_reviewed":false},{"id":"v_hsk25_0646","target":"更","pinyin":"gèng","prompt_vi":"Hôm nay lạnh hơn hôm qua.","answer_zh":"今天比昨天更冷。","native_reviewed":false},{"id":"v_hsk25_0578","target":"带","pinyin":"dài","prompt_vi":"Mang theo ô nhé.","answer_zh":"记得带伞。","native_reviewed":false},{"id":"v_hsk25_0813","target":"然后","pinyin":"ránhòu","prompt_vi":"Ăn cơm trước, sau đó học.","answer_zh":"先吃饭，然后学习。","native_reviewed":false},{"id":"v_hsk25_0925","target":"一样","pinyin":"yíyàng","prompt_vi":"Chúng ta có sở thích giống nhau.","answer_zh":"我们的爱好一样。","native_reviewed":false},{"id":"v_hsk25_0581","target":"当然","pinyin":"dāngrán","prompt_vi":"Tất nhiên tôi có thể giúp bạn.","answer_zh":"我当然可以帮你。","native_reviewed":false},{"id":"v_hsk25_0908","target":"行","pinyin":"xíng","prompt_vi":"Làm thế này được không?","answer_zh":"这样做行吗？","native_reviewed":false},{"id":"v_hsk25_0892","target":"相信","pinyin":"xiāngxìn","prompt_vi":"Tôi tin bạn.","answer_zh":"我相信你。","native_reviewed":false},{"id":"v_hsk25_0816","target":"认为","pinyin":"rènwéi","prompt_vi":"Tôi cho rằng cách này rất tốt.","answer_zh":"我认为这个办法很好。","native_reviewed":false},{"id":"v_hsk25_0771","target":"明白","pinyin":"míngbai","prompt_vi":"Giờ tôi hiểu rồi.","answer_zh":"我现在明白了。","native_reviewed":false},{"id":"v_hsk25_0934","target":"一直","pinyin":"yìzhí","prompt_vi":"Tôi vẫn luôn đợi bạn.","answer_zh":"我一直在等你。","native_reviewed":false},{"id":"v_hsk25_0591","target":"地方","pinyin":"dìfang","prompt_vi":"Đây là một nơi yên tĩnh.","answer_zh":"这是个安静的地方。","native_reviewed":false},{"id":"v_hsk25_0616","target":"发生","pinyin":"fāshēng","prompt_vi":"Chuyện gì đã xảy ra?","answer_zh":"发生了什么事？","native_reviewed":false},{"id":"v_hsk25_0978","target":"只是","pinyin":"zhǐshì","prompt_vi":"Tôi chỉ hơi mệt thôi.","answer_zh":"我只是有点儿累。","native_reviewed":false},{"id":"v_hsk25_0747","target":"离开","pinyin":"líkāi","prompt_vi":"Anh ấy đã rời công ty.","answer_zh":"他已经离开公司了。","native_reviewed":false},{"id":"v_hsk25_0922","target":"一定","pinyin":"yídìng","prompt_vi":"Ngày mai tôi nhất định đến.","answer_zh":"我明天一定来。","native_reviewed":false},{"id":"v_hsk25_0801","target":"起","pinyin":"qǐ","prompt_vi":"Tôi dậy lúc sáu giờ mỗi ngày.","answer_zh":"我每天六点起。","native_reviewed":false},{"id":"v_hsk25_0617","target":"发现","pinyin":"fāxiàn","prompt_vi":"Tôi phát hiện một vấn đề.","answer_zh":"我发现了一个问题。","native_reviewed":false},{"id":"v_hsk25_0611","target":"而且","pinyin":"érqiě","prompt_vi":"Cô ấy hát hay, hơn nữa còn biết nhảy.","answer_zh":"她唱歌很好听，而且会跳舞。","native_reviewed":false},{"id":"v_hsk25_0525","target":"必须","pinyin":"bìxū","prompt_vi":"Bạn phải đến đúng giờ.","answer_zh":"你必须按时到。","native_reviewed":false},{"id":"v_hsk25_0624","target":"放","pinyin":"fàng","prompt_vi":"Đừng để túi lên ghế.","answer_zh":"别把包放在椅子上。","native_reviewed":false},{"id":"v_hsk25_0876","target":"为了","pinyin":"wèile","prompt_vi":"Để học tốt tiếng Trung, tôi luyện tập mỗi ngày.","answer_zh":"为了学好中文，我每天练习。","native_reviewed":false}]
let reflexRound=null,reflexTimer=null,reflexTicket=0
function cancelReflex(){
 reflexTicket++;if(reflexTimer!==null){clearTimeout(reflexTimer);reflexTimer=null}reflexRound=null
}
function reflexPage(focus=''){
 const r=reflexRound;if(!r)return
 const q=r.set===null?null:reflexItems[r.set*10+r.index]
 let body
 if(r.set===null)body='<p>Chọn một bộ 10 câu. Nói tiếng Trung ngay khi thấy câu tiếng Việt, đặt mục tiêu bắt đầu nói trong 2 giây. Không bắt buộc trả lời trong thời hạn.</p>'+[0,1,2,3].map(i=>btn('reflex-set','Bộ '+(i+1)+' · câu '+(i*10+1)+'–'+(i*10+10),'outline',i)).join('')
 else if(r.index===10)body='<h3>10/10 câu đã xem</h3><p>Đây là lượt tự luyện, không phải điểm nói.</p>'+btn('reflex-open','Chọn bộ khác','primary')
 else if(r.status==='ready')body='<p>Câu '+(r.index+1)+'/10 · Bộ '+(r.set+1)+'</p><p>Bấm bắt đầu để hiện câu tiếng Việt và tính 2 giây.</p>'+btn('reflex-start','Bắt đầu câu','primary')
 else body='<p>Câu '+(r.index+1)+'/10 · Bộ '+(r.set+1)+'</p><p class="section"><strong>'+escapeHTML(q.prompt_vi)+'</strong></p><p id="reflex-clock" role="status">'+(r.status==='revealed'?(r.within?'Bạn mở mẫu trước mốc 2 giây.':'Bạn mở mẫu sau mốc 2 giây.'):(r.status==='expired'?'Đã qua 2 giây · cứ tiếp tục thử nói.':'Bắt đầu nói trong 2 giây.'))+'</p>'+(r.status==='revealed'?'<section class="section" id="reflex-model"><h3>Câu mẫu để đối chiếu</h3><p>'+zh(escapeHTML(q.answer_zh),'sentence')+'</p><p>Từ mục tiêu: '+zh(escapeHTML(q.target))+' · '+escapeHTML(q.pinyin)+'</p><small>AI, chưa duyệt bản ngữ; câu khác đúng nghĩa cũng có thể phù hợp. Không có MP3 riêng.</small></section>'+btn('reflex-next','Câu tiếp','primary'):btn('reflex-reveal','Xem mẫu sau khi thử nói','primary'))
 modal('Phản xạ HSK3 · 2 giây','<div class="stack" id="reflex-drill">'+body+'<small>Thời gian chỉ đo lúc bạn mở mẫu, không đo giọng nói; không chấm đúng/sai, ghi âm hoặc lưu điểm FSRS.</small></div>')
 if(focus)$('#reflex-drill [data-action="'+focus+'"]')?.focus()
}
function openReflex(){
 if(session&&!session.done)return
 stop();cancelReflex();reflexRound={set:null,index:0,status:'ready'};reflexPage('reflex-set')
}
function reflexSet(n){
 if(!reflexRound||reflexRound.set!==null||!Number.isInteger(n)||n<0||n>3||!$('#reflex-drill'))return
 reflexRound={set:n,index:0,status:'ready'};reflexPage('reflex-start')
}
function reflexStart(){
 const r=reflexRound;if(!r||r.set===null||r.index>=10||r.status!=='ready'||!dlg.open||!$('#reflex-drill'))return
 r.status='prompt';reflexPage('reflex-reveal');r.started=performance.now()
 const ticket=++reflexTicket
 reflexTimer=setTimeout(()=>{
  if(ticket!==reflexTicket||reflexRound!==r||!dlg.open||!$('#reflex-drill')||r.status!=='prompt')return
  r.status='expired';reflexTimer=null;const el=$('#reflex-clock');if(el)el.textContent='Đã qua 2 giây · cứ tiếp tục thử nói.'
 },2000)
}
function reflexReveal(){
 const r=reflexRound;if(!r||!['prompt','expired'].includes(r.status)||!dlg.open||!$('#reflex-drill'))return
 r.within=r.status==='prompt'&&performance.now()-r.started<2000;reflexTicket++;if(reflexTimer!==null){clearTimeout(reflexTimer);reflexTimer=null}
 r.status='revealed';reflexPage('reflex-next')
}
function reflexNext(){
 const r=reflexRound;if(!r||r.status!=='revealed'||!dlg.open||!$('#reflex-drill'))return
 r.index++;r.status='ready';reflexPage(r.index===10?'reflex-open':'reflex-start')
}

// L-12: 20 source-exact three-sentence sequences, independent of study data.
const sequencePacks=HS.contexts.slice(33,53)
let sequenceRound=null,sequenceTicket=0
function cancelSequence(){sequenceTicket++;sequenceRound=null}
function sequencePage(focus=''){
 const r=sequenceRound;if(!r)return
 let body
 if(r.set===null)body='<p>Nghe liền 3 câu rồi tự tóm tắt ý chính. Chọn bộ 5 đoạn; mỗi đoạn dùng đúng 3 bản thu gốc.</p>'+[0,1,2,3].map(i=>btn('sequence-set','Bộ '+(i+1)+' · đoạn '+(i*5+1)+'–'+(i*5+5),'outline',i)).join('')
 else if(r.index===5)body='<h3>5/5 đoạn đã nghe</h3><p>Không tính điểm học.</p>'+btn('sequence-open','Chọn bộ khác','primary')
 else{
  const lines=sequencePacks[r.set*5+r.index].items.slice(0,3)
  body='<p>Đoạn '+(r.index+1)+'/5 · Bộ '+(r.set+1)+'</p><p id="sequence-status" role="status">'+(r.status==='playing'?'Đang nghe câu '+r.progress+'/3':r.status==='error'?'Chưa phát đủ 3 câu. Hãy thử lại khi có kết nối.':r.status==='complete'||r.status==='revealed'?'Đã nghe đủ 3 câu. Hãy tự tóm tắt trước khi xem chữ.':'Nghe mù: không hiện chữ hay nghĩa trước khi phát đủ.')+'</p>'
  if(r.status==='playing')body+=btn('sequence-cancel','Dừng lượt nghe','outline')
  else if(r.status==='revealed')body+='<section id="sequence-transcript" class="section" tabindex="-1"><h3>Đối chiếu 3 câu</h3>'+lines.map((l,i)=>'<div class="section"><small>Câu '+(i+1)+'</small><p>'+zh(escapeHTML(l.zh),'sentence')+'</p><p>'+escapeHTML(l.vi)+'</p></div>').join('')+'</section>'+btn('sequence-play','Nghe mù lại','outline')+btn('sequence-next','Đoạn tiếp','primary')
  else if(r.status==='complete')body+=btn('sequence-reveal','Đã thử tóm tắt, xem 3 câu','primary')+btn('sequence-play','Nghe mù lại','outline')
  else body+=btn('sequence-play','Nghe 3 câu liên tiếp','primary')
 }
 modal('Nghe liền 3 câu','<div id="sequence-drill" class="stack">'+body+'<small>Không ghi âm, không tự chấm hay tính vào FSRS. Chỉ dùng MP3 gốc; nếu thiếu một câu, không tự thay bằng giọng máy.</small></div>')
 if(focus==='sequence-transcript')$('#sequence-transcript')?.focus({preventScroll:true});else if(focus)$('#sequence-drill [data-action="'+focus+'"]')?.focus()
}
function openSequence(){
 if(session&&!session.done)return
 stop();cancelSequence();sequenceRound={set:null,index:0,status:'idle',progress:0};sequencePage('sequence-set')
}
function sequenceSet(n){
 if(!sequenceRound||sequenceRound.set!==null||!Number.isInteger(n)||n<0||n>3||!dlg.open||!$('#sequence-drill'))return
 sequenceRound={set:n,index:0,status:'idle',progress:0};sequencePage('sequence-play')
}
function sequencePlay(){
 const r=sequenceRound;if(!r||r.set===null||r.index>=5||r.status==='playing'||!dlg.open||!$('#sequence-drill'))return
 stop();const ticket=++sequenceTicket
 r.status='playing';r.progress=1;sequencePage('sequence-cancel')
 const current=()=>ticket===sequenceTicket&&sequenceRound===r&&dlg.open&&$('#sequence-drill')
 const finish=ok=>{if(!current())return;r.status=ok?'complete':'error';sequencePage(ok?'sequence-reveal':'sequence-play')}
 if(!window.HanziVoice?.playSequence){finish(false);return}
 const ids=sequencePacks[r.set*5+r.index].items.slice(0,3).map(l=>l.line_id)
 window.HanziVoice.playSequence(ids,state.rate,n=>{if(current()){r.progress=n;const e=$('#sequence-status');if(e)e.textContent='Đang nghe câu '+n+'/3'}},()=>finish(true),()=>finish(false))
}
function sequenceCancel(){
 const r=sequenceRound;if(!r||r.status!=='playing'||!$('#sequence-drill'))return
 sequenceTicket++;stop();r.status='idle';sequencePage('sequence-play')
}
function sequenceReveal(){
 const r=sequenceRound;if(!r||r.status!=='complete'||!dlg.open||!$('#sequence-drill'))return
 r.status='revealed';sequencePage('sequence-transcript')
}
function sequenceNext(){
 const r=sequenceRound;if(!r||r.status!=='revealed'||!dlg.open||!$('#sequence-drill'))return
 r.index++;r.status='idle';r.progress=0;sequencePage(r.index===5?'sequence-open':'sequence-play')
}

function say(text,b){
 const toggle=b.classList.contains('playing')
 stop()
 if(toggle)return
 if(window.HanziVoice)return window.HanziVoice.play('',text,b,state.rate,toast)
 if(!window.speechSynthesis){toast('Cần giọng tiếng Trung trên thiết bị.');return}
 const utt=new SpeechSynthesisUtterance(text)
 utt.lang='zh-CN';utt.rate=currentSpeed()
 const voice=speechSynthesis.getVoices().find(v=>/^zh[-_]CN/i.test(v.lang))
 if(voice)utt.voice=voice
 utt.onend=()=>b.classList.remove('playing')
 utt.onerror=e=>{b.classList.remove('playing');if(!['interrupted','canceled'].includes(e.error))toast('Không có giọng Trung phù hợp. Hãy thử Tra Hanzii.')}
 b.classList.add('playing');speechSynthesis.speak(utt)
}
function stop(){
 window.HanziD02?.halt()
 stopTone()
 window.HanziVoice?.stop()
 if(window.speechSynthesis?.speaking)window.speechSynthesis.cancel()
 if(player){player.pause();player=null}
 document.querySelectorAll('.playing').forEach(el=>el.classList.remove('playing'))
}
function play(key,b){
 const toggle=b.classList.contains('playing')
 stop();if(toggle)return
 let a=player=new Audio(`media/${key}.mp3?v=${revision}`)
 b.classList.add('playing');a.playbackRate=currentSpeed()
 a.onended=()=>{if(player===a)stop()}
 a.play().catch(()=>{if(player===a){stop();toast('Không phát được âm thanh. Hãy kiểm tra kết nối.')}})
}
function rows(arr,query='',action='choose'){
 const filtered=arr.filter(x=>norm([title(x),x.pinyin,x.pinyin_clean,meaning(x),x.han_viet].join(' ')).includes(norm(query)))
 const from=Math.max(0,filtered.indexOf(lookup[state.id])-9)
 return filtered.slice(from,arr.length>70?from+70:undefined).map(w=>{
 const current=state.id===w.id,hidden= current&&state.mode==='cards'&&!back,sub=hidden?'Tự nhớ trước khi lật':w.pinyin||'HSK '+w.hsk30_level
 return btn(action,zh(title(w),w.hanzi?'':'long')+`<span class="desc">${sub}<small>${hidden?'':meaning(w)}</small></span>`+(current?I('AudioLines'):state.saved.includes(w.id)?I('Bookmark'):''),'item '+(current?'active':''),w.id)
 }).join('')||'<p class="section muted">Không tìm thấy mục phù hợp.</p>'
}
let groupOverride=''
const group=()=>lookup[state.id].pattern?(Engine.isCore(lookup[state.id])?db.grammarCore:db.grammarFoundation):groupOverride==='words'&&db.words.includes(lookup[state.id])?db.words:Engine.isCore(lookup[state.id])?db.core:db.foundation
const rail=()=>`<div class="railtitle"><h2>Danh sách <span class="count">${group().length}</span></h2><select aria-label="Đổi nhóm thẻ" class="group">${opts([['core','HSK 4 · Học chính'],['foundation','HSK 1–3 · Tra cứu'],['words','Bài công xưởng'],['grammarCore','Ngữ pháp HSK4'],['grammarFoundation','Ngữ pháp nền']],group()===db.core?'core':group()===db.foundation?'foundation':group()===db.grammarCore?'grammarCore':group()===db.grammarFoundation?'grammarFoundation':'words')}</select></div>${search('query','Tìm từ, pinyin, nghĩa Việt…',q)}<div class="list studylist">${rows(group(),q)}</div>`
function body(w,detailOnly=false){
 if(w.extra)return tier2Content(w)+`<div class="section"><h3>Câu ví dụ</h3><p>${zh(escapeHTML(w.example.zh))}</p><p>${escapeHTML(w.example.pinyin)}</p><p class="muted">${escapeHTML(w.example.vi||'Chưa có bản dịch tiếng Việt')}</p>${w.example.vi?'<small>'+(w.v11_example_correction?.vi?'Bản dịch đã hiệu chỉnh AI':w.example_override?'Ví dụ thay thế do AI biên soạn':'Bản dịch AI')+' · chưa duyệt độc lập</small>':'<small>'+escapeHTML(w.example.en)+'</small>'}</div><div class="section"><h3>Nghĩa tiếng Việt</h3>${w.meaning_vi}</div><small>${state.reviews[w.id]?'Đã duyệt trên thiết bị':w.ai_review?'AI đối chiếu · Chưa duyệt độc lập':'CVDICT · Chưa duyệt thủ công'}</small>`
 let t=w.tier2
 if(w.pattern){
 const micro=microGrammar(w,detailOnly);if(micro)return micro;
 let c=t.contrast_pair
 return `<div class="section"><h3>Công thức</h3><p>${t.formula}</p><p>${t.when_to_use}</p><h3>Bẫy dịch Việt–Trung</h3><p>${t.vn_trap}</p></div><div class="section"><p class="bad">Chưa phù hợp · ${zh(c.wrong_zh)}</p><p class="good">Nên dùng · ${zh(c.right_zh)}</p><p>${c.why_vi}</p></div>`
 }
 if(w.char)return `<div class="section"><p>Nghe chữ trong cụm ${zh(db.words.find(v=>v.hanzi.includes(w.char)).hanzi+'的'+w.char)}</p>Hán Việt · ${meaning(w)}<br>Phồn thể · ${w.traditional||'Chưa có'}<br>Bộ thủ · ${w.tier1.radical} · ${w.tier1.stroke_count} nét<br>Phân rã · ${w.tier1.ids_decomposition}<br>${w.handwrite_required?'Cần viết tay':'Chỉ nhận đọc'} trong phạm vi cấp 1–4.</div><p>${t.mnemonic_vi||''}</p><small>${w.audit.review_note}</small>`
 return tier2Content(w)||'<p>Chưa có lớp cụm từ bổ sung.</p>'
}
function detail(w){
 if(w.extra){entry(w.id);return}
 modal('Chi tiết '+(w.char?'chữ Hán':w.hanzi?'từ vựng':'ngữ pháp'),`<div class="between">${zh(title(w),'big')} ${w.pattern?'':wordSound(w,title(w))}</div><p>${w.pinyin||''} · ${meaning(w)} · HSK ${w.hsk30_level}</p>${w.hanzi?`<small>Hán Việt · ${w.han_viet||'Chưa đối chiếu'} · ${pos(w)} · ${w.traditional}</small>`:''}${window.HanziD02?.lookupPanel(w.id)||''}${body(w,true)}${dataAnnotations(w)}${hanzii(w)}${w.hanzi?`<div class="section">Chữ cấu thành ${w.hanzi_ids.map(id=>btn('detail',zh(lookup[id].char),'outline',id)).join('')}</div><small>SUBTLEX-CH · ${w.tier1.subtlex_per_million??'—'} lượt/triệu từ · Hạng ${w.tier1.subtlex_rank??'—'}</small>`:''}${w.char?'':`<div class="row section">${btn('learn',Engine.isCore(w)?'Học thẻ này':'Tra cứu / tự luyện','primary',w.id)}${!Engine.isCore(w)&&!Engine.isOpted(state,w.id)?btn('enroll','Thêm vào ôn','outline',w.id):''}${mark(w)}</div>`}`)
}
function card(w){
 const ex=parentGrammarDrill(w.id,'listening')?.listening||db.ex[w.id].listening
 const audio=wordSound(w,w.hanzi||ex.text_zh)
 if(!back)return `<div class="scene"><div class="front">${zh(title(w),w.hanzi?'word':'big')}${audio}</div></div>`
 const z=w.extra?escapeHTML(w.example.zh):ex.text_zh
 const vi=w.extra?escapeHTML(w.example.vi||''):ex.reference_vi
 const trap=w.tier2?.vn_trap
 return `<div class="back"><div class="between">${zh(title(w),'big')}${audio}</div>
 ${w.pinyin?'<p class="pinyin">'+w.pinyin+'</p>':''}<p class="translation">${meaning(w)}</p>
 <div><div class="between">${zh(z,'sentence')}${sound(z,'tiny')}</div><p class="muted">${vi||''}</p></div>
 ${trap?'<p class="trap"><strong>Dễ nhầm</strong> · '+escapeHTML(trap)+'</p>':''}
 <details id="moreCard"><summary>Xem thêm</summary>
 <div class="row wraprow">${mark(w)}${btn('detail','Chi tiết','outline',w.id)}${!Engine.isCore(w)&&!Engine.isOpted(state,w.id)?btn('enroll','Thêm vào ôn','outline',w.id):''}</div>
 ${w.han_viet?'<p>Hán Việt · '+w.han_viet+'</p>':''}${body(w)}${extraExampleBlock(w.id)}${dataAnnotations(w)}${hanzii(w)}</details></div>`
}
function quiz(w){
 const listen=state.mode==='listening',micro=parentGrammarDrill(w.id,state.mode),ex=micro?{listening:micro.listening,production:micro.production}:db.ex[w.id]
 const reference=listen?ex.listening.text_zh:ex.production.reference_zh
 if(listen&&!answer)return '<div class="quiz blind">'+sound(reference)+'</div>'
 return `<div class="quiz">${micro?'<p class="muted">Điểm ngữ pháp '+micro.position+'/'+micro.total+(listen?'':' · '+zh(escapeHTML(micro.focus)))+'</p>':''}
 ${listen?'':`<h2>${ex.production.prompt_vi}</h2>`}
 ${listen?'':`<textarea rows="2" id="draft" aria-label="Câu trả lời" placeholder="${listen?'Ghi lại nghĩa tiếng Việt':'Nhập câu tiếng Trung'} hoặc tự trả lời thành tiếng…" ${answer?'readonly':''}>${escapeHTML(draft)}</textarea>`}
 ${answer?`<div class="answer"><small>Đáp án tham khảo · Tự đối chiếu câu trả lời</small><div class="playline" style="justify-content:center">${zh(reference,'sentence')}${sound(reference,'tiny')}</div><p>${listen?ex.listening.reference_vi:w.pattern?(micro?escapeHTML(micro.hint_vi)+' · Câu tương đương có thể đúng nghĩa; chỉ tự đánh giá đã dùng được cấu trúc mục tiêu.':'So sánh câu của bạn với đáp án mẫu; câu tương đương có thể đúng.'):w.extra?(w.example.vi?escapeHTML(w.example.vi):w.meaning_vi):w.tier2.vn_trap}</p>${hanzii(w)}</div>`:'<small>Bạn có thể nghe hoặc đọc lại trước khi xem đáp án.</small>'}${micro&&answer?'<small>Điểm luyện: '+zh(escapeHTML(micro.focus))+'</small>':''}</div>`
}
const practiceFrame=(index=-1)=>`<iframe class="practice-frame" allow="microphone 'self'" title="Luyện nói và viết" src="luyen-noi-viet.html?v=${revision}&amp;topic=${index}"></iframe>`
let inlineTopic=-1
function inlinePractice(){return '<div class="returnbar">'+btn('exit-retell','Về ngữ cảnh','outline')+'</div>'+practiceFrame(inlineTopic)}
const talkPacks=[db.dialogue,...(HS.contexts||[])];
let packIndex=1,readingChoice={},readingFirst={},readingNonce=Date.now()>>>0,practiceShow={rewrite:false,speaking:false}
function resetReading(){readingChoice={};readingFirst={};readingNonce=(readingNonce+1)>>>0}
// Shuffle the presentation, never the stored original answer index or content.
// The same packet/visit/question seed is stable through every render and retry.
function readingOrder(size,packId,qi,nonce){
 let h=2166136261;for(const c of `${packId}|${qi}|${nonce}`)h=Math.imul(h^c.charCodeAt(0),16777619)>>>0
 if(!h)h=1;const order=Array.from({length:size},(_,i)=>i)
 for(let i=size-1;i>0;i--){h^=h<<13;h^=h>>>17;h^=h<<5;const j=(h>>>0)%(i+1);[order[i],order[j]]=[order[j],order[i]]}
 return order
}
function readingFirstLabel(first,r){return first===undefined?'':first===r.answer_index?'Lần đầu: đúng (trong lượt luyện này).':'Lần đầu: chưa đúng (trong lượt luyện này).'}
const currentPack=()=>talkPacks[packIndex]||talkPacks[0]
// BEGIN v15 distractor overlay
const practiceReadingOverrides={"ctx_x_protect_team_011:1":["先通知大家再请他自己改时间","让他照旧上班等下个月再调整","只替他找时间没有通知别人","暂时让他离开原来的工作岗位","帮他找合适的时间并通知大家"],"ctx_x_healthy_habits_011:1":["只注意午餐早餐习惯没有变","开始吃早餐但不再每天刷牙","开始每天刷牙但仍不吃早餐","改成只吃快餐饭后不刷牙","更注意吃早餐和口腔卫生"],"ctx_x_water_clean_011:0":["桶底有一层黑色的东西","桶底破了需要先倒水","桶里的水太少要加水","桶里的水太热需要换掉","同事把黑布放进桶里"],"ctx_x_online_shop_011:1":["先请朋友查一下再决定下单","自己不买却把广告发给别人","先买一件试用并提醒朋友慎重","请店家降价后付款并转发广告","不买，也提醒网友不要随便转发"],"ctx_x_business_trip_011:0":["火车票没订到只能换车","大雨导致火车时间推迟","会议地点换了交通不便","公司临时决定取消出差","火车开走了他没有赶上"],"ctx_x_table_tennis_011:1":["同事原来完全不会打乒乓球","自己连续几次都赢了同事","同事只打了一会儿就离开","同事说自己以前从没练过球","同事打球很厉害，他自己输了"],"ctx_x_haircut_011:1":["听完意见后只给顾客看照片","根据意见再次修改头发","根据意见请顾客自己剪","没有修改头发只向顾客道歉","建议顾客改天再来剪头发"],"ctx_x_work_meeting_011:1":["先试用一周，再决定修改方法","先试用一个月再决定修改","先修改方法不安排试用期","直接正式使用不再谈修改","暂时不试用下周继续讨论"],"ctx_x_machine_layout_011:1":["放回原来的地方","先放在公用桌上","交给下一班工人","放进那个空箱子","统一交给管理人员"],"ctx_x_night_camping_011:0":["帐篷旁边","椅子下面","草地边上","背包里面","桌子底下"]};
function readingOptions(pack,qi,r){const original=r.options_zh||r.options_vi,choice=practiceReadingOverrides[pack.pack_id+':'+qi];return choice&&choice.length===original.length&&choice[r.answer_index]===original[r.answer_index]?choice:original}
// END v15 distractor overlay
// BEGIN L09 distractors
const additionalReadingOverrides={"ctx_x_factory_orders_011:0":["订单数量减少了","设备数量不够了","交货时间推迟了","订单数量增加了","准备材料太慢了"],"ctx_x_inspection_table_011:0":["超过规定长度的商品","低于规定长度的商品","刚记录完数字的商品","尺寸符合标准的商品","还没有测量的商品"],"ctx_x_salary_discussion_011:1":["每月的收入减少了","上班的路更近了","每天工作时间短了","每月收入没有变化","每月能多赚一些钱"],"ctx_x_doctor_visit_011:1":["现在就要去打针","不用休息只喝水","明天必须再检查","多喝水，好好休息","多喝水继续工作"],"ctx_x_clinic_help_011:1":["很感谢他，但认为这样做太麻烦","觉得他应该先送少年回到家里","很感谢他，但不想学习他的做法","很感动，认为他的爱心值得学习","感谢他的帮助，但觉得他来晚了"],"ctx_x_rented_flat_011:1":["请房东修好第一间厕所","过两天再看另一间房子","过几天来签租房合同","当天签第一间的合同","先搬进去再签租房合同"],"ctx_x_online_shop_011:0":["买家拍的图片看不清","广告没写商品的价格","照片都是店家自己拍的","商品价格高于平时","图片跟别家完全相同"],"ctx_x_commute_bus_011:1":["没赶上车，要等下辆","上了车，却没有座位","上了车，发现坐错了","坐上了，还有空位子","没赶上车，只能走路"],"ctx_x_language_club_011:0":["嫌别人说得太慢了","怕老师不讲笑话","怕同学们不愿交流","觉得自己不必练习","怕生，又怕打扰别人"],"ctx_x_school_award_011:0":["顺利讲完，但没能获奖","太放松，把内容全讲完","没准备好，就没去比赛","顺利讲完，得了第一名","太紧张，忘了一部分内容"],"ctx_x_school_award_011:1":["获奖以后就不必再努力","觉得自己永远是第一名","没有得意，认为还应努力","很得意，不想继续努力","认为自己已经学得很好"],"ctx_x_football_fans_011:0":["自己的队进了一球","双方都没有再进球","对方的进球被取消","自己的队首次得分","对方又进了一个球"],"ctx_x_zoo_family_011:0":["很吃惊，觉得它很大","有些害怕，想回家","觉得老虎没有特点","很高兴，觉得它很小","觉得老虎玩水有趣"],"ctx_x_film_radio_011:1":["男演员长得特别帅","听众谈论故事的方式","人物对家人的感情","人物的生活用品","电视剧的播放时间"],"ctx_x_lost_wallet_011:1":["让他说出钱包里的东西并检查","只请他说出丢钱包的时间和地点","请他找出以前拍的钱包照片","让他联系银行去确认账户的余额","请找到钱包的顾客帮忙确认身份"],"ctx_x_skin_health_011:0":["洗脸时闻到商品的味道后开始咳嗽","换了洗脸商品以后眼睛开始疼","发现旧商品的味道比以前更浓","使用以前的商品以后开始头痛","使用新的商品以后皮肤不舒服"],"ctx_x_skin_health_011:1":["先看看商品广告再用","换味道更浓的商品用","先购买另一种新商品","先停止使用这个商品","继续用几天看看效果"],"ctx_x_museum_history_011:0":["说明商店营业时间","写出商品的价格","介绍商店的地址","记录来店的客人","说明商店的名字"],"ctx_x_museum_history_011:1":["只能通过介绍牌了解物品","请工作人员把物品带回家","先参加活动才可以看图片","只能看物品，不能问工作人员","看图片或请工作人员介绍"],"ctx_x_late_evening_011:1":["愿意借东西，但不愿再见他","不介意邻居晚上来打扰","不讨厌，但希望别太晚打扰","不想借东西，希望邻居搬走","希望每天晚上去找邻居"]};
function expandedReadingOptions(pack,qi,r){const original=readingOptions(pack,qi,r),choice=additionalReadingOverrides[pack.pack_id+':'+qi];return choice&&choice.length===original.length&&choice[r.answer_index]===original[r.answer_index]?choice:original}
// END L09 distractors
// L-05: optional oral transfer, not another rated FSRS activity. No original source/TTS edits.
const contextTransferItems={"ctx_x_factory_orders_011":{"target_id":"v_hsk25_1336","target":"加快","pinyin":"jiākuài","scenario_vi":"Đi bộ ngoài trời","prompt_vi":"Mưa sắp đến, hãy nói: Chúng ta phải bước nhanh hơn.","answer_zh":"马上要下雨了，我们得加快脚步。","check_vi":"加快 + tốc độ hoặc nhịp độ của một hành động.","native_reviewed":false},"ctx_x_inspection_table_011":{"target_id":"v_hsk25_1845","target":"严格","pinyin":"yángé","scenario_vi":"Thư viện","prompt_vi":"Nói rằng quy định của thư viện rất nghiêm và không được nói to.","answer_zh":"图书馆的规定很严格，不能大声说话。","check_vi":"严格 miêu tả sự nghiêm ngặt của quy định.","native_reviewed":false},"ctx_x_heat_break_011":{"target_id":"v_hsk25_1916","target":"暂时","pinyin":"zànshí","scenario_vi":"Điện thoại hỏng","prompt_vi":"Nói rằng điện thoại hỏng nên tạm thời dùng máy cũ.","answer_zh":"我的手机坏了，暂时用旧手机吧。","check_vi":"暂时 là tạm thời, không phải mãi mãi.","native_reviewed":false},"ctx_x_machine_layout_011":{"target_id":"v_hsk25_1384","target":"节约","pinyin":"jiéyuē","scenario_vi":"Vệ sinh cá nhân","prompt_vi":"Nói rằng tắt vòi nước khi đánh răng có thể tiết kiệm nước.","answer_zh":"刷牙时关上水龙头，可以节约用水。","check_vi":"节约用水: tiết kiệm nước trong sinh hoạt.","native_reviewed":false},"ctx_x_fire_notice_011":{"target_id":"v_hsk25_1575","target":"千万","pinyin":"qiānwàn","scenario_vi":"Đi leo núi","prompt_vi":"Dặn bạn khi leo núi nhất định đừng đi một mình.","answer_zh":"爬山的时候千万不要一个人走。","check_vi":"千万不要 nhấn mạnh lời dặn đừng làm việc gì.","native_reviewed":false},"ctx_x_salary_discussion_011":{"target_id":"v_hsk25_1671","target":"适合","pinyin":"shìhé","scenario_vi":"Mua giày","prompt_vi":"Nói rằng đôi giày này phù hợp để đi bộ trong thời gian dài.","answer_zh":"这双鞋很适合长时间走路。","check_vi":"适合 + mục đích hoặc hoạt động phù hợp.","native_reviewed":false},"ctx_x_training_day_011":{"target_id":"v_hsk25_1856","target":"养成","pinyin":"yǎngchéng","scenario_vi":"Buổi sáng ở nhà","prompt_vi":"Nói rằng bạn muốn hình thành thói quen đọc sách mười phút mỗi sáng.","answer_zh":"我想养成每天早上读十分钟书的习惯。","check_vi":"养成…的习惯: hình thành thói quen.","native_reviewed":false},"ctx_x_shift_clock_011":{"target_id":"v_hsk25_1451","target":"来得及","pinyin":"láidejí","scenario_vi":"Đi xem phim","prompt_vi":"Nói rằng còn hai mươi phút mới chiếu phim, chúng ta vẫn kịp.","answer_zh":"离电影开始还有二十分钟，我们来得及。","check_vi":"来得及 diễn đạt vẫn còn đủ thời gian.","native_reviewed":false},"ctx_x_doctor_visit_011":{"target_id":"v_hsk25_1731","target":"提醒","pinyin":"tíxǐng","scenario_vi":"Nộp bài tập","prompt_vi":"Nhờ bạn nhắc mình nộp bài tập tối nay.","answer_zh":"请提醒我今晚交作业。","check_vi":"提醒 + người + việc cần nhớ.","native_reviewed":false},"ctx_x_clinic_help_011":{"target_id":"v_hsk25_1947","target":"值得","pinyin":"zhídé","scenario_vi":"Tham quan","prompt_vi":"Nói rằng bảo tàng này rất đáng để tham quan.","answer_zh":"这家博物馆很值得参观。","check_vi":"值得 + hành động đáng làm.","native_reviewed":false},"ctx_x_healthy_habits_011":{"target_id":"v_hsk25_1204","target":"丰富","pinyin":"fēngfù","scenario_vi":"Đọc sách","prompt_vi":"Nói rằng đọc sách có thể làm phong phú cuộc sống của chúng ta.","answer_zh":"阅读能丰富我们的生活。","check_vi":"丰富 dùng như động từ: làm phong phú.","native_reviewed":false},"ctx_x_rented_flat_011":{"target_id":"v_hsk25_1111","target":"答应","pinyin":"dāying","scenario_vi":"Gọi điện cho bạn","prompt_vi":"Nói rằng anh ấy đã đồng ý gọi điện cho bạn tối nay.","answer_zh":"他答应今晚给我打电话。","check_vi":"答应 + việc đồng ý thực hiện.","native_reviewed":false},"ctx_x_kitchen_cooking_011":{"target_id":"v_hsk25_1206","target":"否则","pinyin":"fǒuzé","scenario_vi":"Đi tàu","prompt_vi":"Dặn rằng phải xuất phát ngay, nếu không sẽ không kịp tàu.","answer_zh":"我们得马上出发，否则就赶不上火车了。","check_vi":"否则 nối hậu quả nếu không làm điều ở vế trước.","native_reviewed":false},"ctx_x_market_trip_011":{"target_id":"v_hsk25_1806","target":"相同","pinyin":"xiāngtóng","scenario_vi":"Kiểm tra bài tập","prompt_vi":"Nói rằng đáp án của hai câu hỏi này giống nhau.","answer_zh":"这两道题的答案相同。","check_vi":"相同 biểu thị giống nhau.","native_reviewed":false},"ctx_x_online_shop_011":{"target_id":"v_hsk25_1670","target":"是否","pinyin":"shìfǒu","scenario_vi":"Thi đấu","prompt_vi":"Nói rằng thầy giáo hỏi bạn có tham gia cuộc thi hay không.","answer_zh":"老师问我是否参加比赛。","check_vi":"是否 diễn đạt câu hỏi gián tiếp có hay không.","native_reviewed":false},"ctx_x_commute_bus_011":{"target_id":"v_hsk25_1070","target":"差点儿","pinyin":"chàdiǎnr","scenario_vi":"Nấu ăn","prompt_vi":"Nói rằng bạn suýt quên tắt bếp.","answer_zh":"我差点儿忘了关火。","check_vi":"差点儿 + việc suýt xảy ra.","native_reviewed":false},"ctx_x_business_trip_011":{"target_id":"v_hsk25_1756","target":"推迟","pinyin":"tuīchí","scenario_vi":"Cuộc họp","prompt_vi":"Nói rằng người phụ trách bị ốm nên cuộc họp lùi sang tuần sau.","answer_zh":"负责人病了，会议推迟到下周。","check_vi":"推迟到 + thời điểm muộn hơn.","native_reviewed":false},"ctx_x_school_exams_011":{"target_id":"v_hsk25_1114","target":"达到","pinyin":"dádào","scenario_vi":"Mục tiêu thể thao","prompt_vi":"Nói rằng cuối cùng bạn đạt mục tiêu chạy năm ki-lô-mét mỗi ngày.","answer_zh":"我终于达到了每天跑五公里的目标。","check_vi":"达到 + mục tiêu hoặc tiêu chuẩn.","native_reviewed":false},"ctx_x_school_new_term_011":{"target_id":"v_hsk25_1613","target":"任何","pinyin":"rènhé","scenario_vi":"Giúp bạn từ xa","prompt_vi":"Dặn rằng có bất kỳ vấn đề nào thì cũng có thể gọi điện cho bạn.","answer_zh":"你有任何问题，都可以给我打电话。","check_vi":"任何…都 biểu thị không loại trừ trường hợp nào.","native_reviewed":false},"ctx_x_language_club_011":{"target_id":"v_hsk25_1265","target":"鼓励","pinyin":"gǔlì","scenario_vi":"Tập thể thao","prompt_vi":"Nói rằng huấn luyện viên khuyến khích bạn thử lại một lần nữa.","answer_zh":"教练鼓励我再试一次。","check_vi":"鼓励 + người + việc nên làm.","native_reviewed":false},"ctx_x_school_award_011":{"target_id":"v_hsk25_1429","target":"可惜","pinyin":"kěxī","scenario_vi":"Ăn tối bên ngoài","prompt_vi":"Nói rằng nhà hàng này hôm nay không mở cửa, thật tiếc.","answer_zh":"这家饭店今天不开门，真可惜。","check_vi":"真可惜 diễn đạt cảm giác tiếc nuối.","native_reviewed":false},"ctx_x_football_fans_011":{"target_id":"v_hsk25_1645","target":"甚至","pinyin":"shènzhì","scenario_vi":"Ngày làm việc bận rộn","prompt_vi":"Nói rằng bạn quá bận, đến mức thậm chí quên ăn trưa.","answer_zh":"我太忙了，甚至忘了吃午饭。","check_vi":"甚至 bổ sung tình huống vượt mức thường thấy.","native_reviewed":false},"ctx_x_table_tennis_011":{"target_id":"v_hsk25_1660","target":"实际上","pinyin":"shíjìshàng","scenario_vi":"Dùng máy mới","prompt_vi":"Nói rằng máy này trông có vẻ khó dùng nhưng thực ra rất đơn giản.","answer_zh":"这台机器看起来很难用，实际上很简单。","check_vi":"实际上 đối chiếu vẻ ngoài với thực tế.","native_reviewed":false},"ctx_x_zoo_family_011":{"target_id":"v_hsk25_1873","target":"印象","pinyin":"yìnxiàng","scenario_vi":"Gặp đồng nghiệp mới","prompt_vi":"Nói rằng đồng nghiệp mới để lại cho bạn ấn tượng rất tốt.","answer_zh":"新同事给我留下了很好的印象。","check_vi":"给…留下…印象: để lại ấn tượng cho ai.","native_reviewed":false},"ctx_x_dating_evening_011":{"target_id":"v_hsk25_1301","target":"互相","pinyin":"hùxiāng","scenario_vi":"Hàng xóm","prompt_vi":"Nói rằng hàng xóm nên giúp đỡ lẫn nhau.","answer_zh":"邻居之间应该互相帮助。","check_vi":"互相 đứng trước động từ, diễn tả làm cho nhau.","native_reviewed":false},"ctx_x_family_homecoming_011":{"target_id":"v_hsk25_1784","target":"无论","pinyin":"wúlùn","scenario_vi":"Tự học","prompt_vi":"Nói rằng dù bận đến đâu, bạn vẫn kiên trì đọc tiếng Trung mỗi ngày.","answer_zh":"无论多忙，我都坚持每天读中文。","check_vi":"无论…都: dù điều kiện nào thì kết quả vẫn giữ nguyên.","native_reviewed":false},"ctx_x_film_radio_011":{"target_id":"v_hsk25_1728","target":"提到","pinyin":"tídào","scenario_vi":"Cuộc họp","prompt_vi":"Nói rằng anh ấy đã nhắc đến kế hoạch mới trong cuộc họp.","answer_zh":"他在会议上提到了新的计划。","check_vi":"提到 + nội dung được nhắc đến.","native_reviewed":false},"ctx_x_haircut_011":{"target_id":"v_hsk25_1792","target":"细心","pinyin":"xìxīn","scenario_vi":"Điền hồ sơ","prompt_vi":"Dặn rằng khi điền biểu mẫu cần cẩn thận.","answer_zh":"填写表格时要细心。","check_vi":"细心 nói về sự cẩn thận, chú ý chi tiết.","native_reviewed":false},"ctx_x_legal_advice_011":{"target_id":"v_hsk25_1416","target":"拒绝","pinyin":"jùjué","scenario_vi":"Lời mời đi chơi","prompt_vi":"Nói rằng ngày mai bạn phải thi, nên đã từ chối lời mời của anh ấy.","answer_zh":"我明天要考试，所以拒绝了他的邀请。","check_vi":"拒绝 + lời mời hoặc đề nghị.","native_reviewed":false},"ctx_x_lost_wallet_011":{"target_id":"v_hsk25_1582","target":"巧","pinyin":"qiǎo","scenario_vi":"Gặp bạn tại sân bay","prompt_vi":"Nói rằng thật trùng hợp, bạn gặp bạn học cũ ở sân bay.","answer_zh":"真巧，我在机场遇到了老同学。","check_vi":"真巧 dùng khi tình cờ gặp hoặc xảy ra việc trùng hợp.","native_reviewed":false},"ctx_x_park_weather_011":{"target_id":"v_hsk25_1389","target":"尽管","pinyin":"jǐnguǎn","scenario_vi":"Mua sách","prompt_vi":"Nói rằng mặc dù cuốn sách hơi đắt, bạn vẫn mua.","answer_zh":"尽管这本书有点儿贵，我还是买了。","check_vi":"尽管…还是 nêu nhượng bộ với kết quả không đổi.","native_reviewed":false},"ctx_x_night_camping_011":{"target_id":"v_hsk25_1398","target":"经历","pinyin":"jīnglì","scenario_vi":"Thi đấu","prompt_vi":"Nói rằng lần thi đấu đó là một trải nghiệm khó quên của bạn.","answer_zh":"那次比赛是我难忘的经历。","check_vi":"经历 dùng như danh từ: trải nghiệm đã qua.","native_reviewed":false},"ctx_x_work_meeting_011":{"target_id":"v_hsk25_1569","target":"起到","pinyin":"qǐdào","scenario_vi":"Nhắc uống nước","prompt_vi":"Nói rằng chiếc đồng hồ báo này có tác dụng nhắc bạn uống nước.","answer_zh":"这个闹钟能起到提醒我喝水的作用。","check_vi":"起到…作用: phát huy tác dụng gì.","native_reviewed":false},"ctx_x_water_clean_011":{"target_id":"v_hsk25_1351","target":"减少","pinyin":"jiǎnshǎo","scenario_vi":"Trước khi đi ngủ","prompt_vi":"Nói rằng trước khi ngủ bạn muốn giảm thời gian sử dụng điện thoại.","answer_zh":"睡觉前，我想减少使用手机的时间。","check_vi":"减少 + lượng hoặc thời gian cần giảm.","native_reviewed":false},"ctx_x_skin_health_011":{"target_id":"v_hsk25_1798","target":"羡慕","pinyin":"xiànmù","scenario_vi":"Học ngoại ngữ","prompt_vi":"Nói rằng bạn rất ngưỡng mộ việc người kia nói tiếng Trung lưu loát.","answer_zh":"我真羡慕你能说一口流利的汉语。","check_vi":"羡慕 + người hoặc khả năng đáng ngưỡng mộ.","native_reviewed":false},"ctx_x_online_course_011":{"target_id":"v_hsk25_1804","target":"相反","pinyin":"xiāngfǎn","scenario_vi":"Sở thích của em trai","prompt_vi":"Nói rằng bạn tưởng em trai thích náo nhiệt, trái lại em ấy thích yên tĩnh.","answer_zh":"我以为弟弟喜欢热闹，恰恰相反，他喜欢安静。","check_vi":"相反 diễn đạt điều ngược với suy nghĩ ban đầu.","native_reviewed":false},"ctx_x_embassy_form_011":{"target_id":"v_hsk25_1912","target":"允许","pinyin":"yǔnxǔ","scenario_vi":"Phòng triển lãm","prompt_vi":"Nói rằng phòng triển lãm này không cho phép chụp ảnh.","answer_zh":"这个展厅不允许拍照。","check_vi":"允许 + hành động được phép thực hiện.","native_reviewed":false},"ctx_x_museum_history_011":{"target_id":"v_hsk25_1062","target":"参观","pinyin":"cānguān","scenario_vi":"Công việc","prompt_vi":"Nói rằng ngày mai chúng ta sẽ tham quan một nhà máy mới.","answer_zh":"明天我们要参观一家新工厂。","check_vi":"参观 + địa điểm tham quan.","native_reviewed":false},"ctx_x_late_evening_011":{"target_id":"v_hsk25_1118","target":"打扰","pinyin":"dǎrǎo","scenario_vi":"Hỏi đồng nghiệp","prompt_vi":"Xin lỗi vì làm phiền một chút và nói bạn có một câu hỏi.","answer_zh":"不好意思，打扰你一下，我有个问题。","check_vi":"打扰你一下 là cách mở lời lịch sự.","native_reviewed":false},"ctx_x_careful_choices_011":{"target_id":"v_hsk25_1956","target":"至少","pinyin":"zhìshǎo","scenario_vi":"Ôn từ mới","prompt_vi":"Nói rằng bạn ôn ít nhất mười từ mới mỗi ngày.","answer_zh":"我每天至少复习十个生词。","check_vi":"至少 + số lượng tối thiểu.","native_reviewed":false},"ctx_x_radio_episode_011":{"target_id":"v_hsk25_1419","target":"开玩笑","pinyin":"kāiwánxiào","scenario_vi":"Nói chuyện với đồng nghiệp","prompt_vi":"Dặn một người đừng giận, anh ấy chỉ đang nói đùa.","answer_zh":"别生气，他只是在开玩笑。","check_vi":"开玩笑: nói đùa, không phải nói nghiêm túc.","native_reviewed":false},"ctx_x_factory_stock_011":{"target_id":"v_hsk25_1087","target":"重新","pinyin":"chóngxīn","scenario_vi":"Điền địa chỉ","prompt_vi":"Nói rằng địa chỉ đã viết sai, hãy điền lại.","answer_zh":"地址写错了，请重新填写。","check_vi":"重新 + động từ: thực hiện lại từ đầu.","native_reviewed":false},"ctx_x_town_tour_011":{"target_id":"v_hsk25_1508","target":"免费","pinyin":"miǎnfèi","scenario_vi":"Phòng trưng bày","prompt_vi":"Nói rằng triển lãm này có thể tham quan miễn phí.","answer_zh":"这个展览可以免费参观。","check_vi":"免费 + hành động không phải trả phí.","native_reviewed":false},"ctx_x_protect_team_011":{"target_id":"v_hsk25_1729","target":"提供","pinyin":"tígōng","scenario_vi":"Dùng bữa","prompt_vi":"Nói rằng nhà hàng này cung cấp nước nóng cho khách.","answer_zh":"这家饭店为客人提供热水。","check_vi":"为 + người + 提供 + thứ được cung cấp.","native_reviewed":false}}
let transferView=null
function contextTransferButton(pack){
 if(stage===0||!contextTransferItems[pack.pack_id])return ''
 return '<section class="section"><h3>4. Dùng từ ở tình huống mới</h3>'+btn('transfer-open','Thử nói một câu mới','outline')+'<small> Tự chọn · không tính vào tiến độ FSRS.</small></section>'
}
function renderContextTransfer(focus=''){
 const t=transferView,item=t&&contextTransferItems[t.id]
 if(!item||stage===0||currentPack().pack_id!==t.id)return
 modal('Dùng từ trong cảnh mới',`<div class="stack" id="context-transfer">
  <small>Bài chuyển giao · ${escapeHTML(item.scenario_vi)}</small>
  <p><strong>${escapeHTML(item.prompt_vi)}</strong></p>
  <p>Tự nói một câu tiếng Trung, dùng từ vừa học. Mở gợi ý nếu cần.</p>
  ${t.hint||t.sample?`<div class="section"><strong>Từ mục tiêu:</strong> ${zh(escapeHTML(item.target))} · ${escapeHTML(item.pinyin)}</div>`:btn('transfer-hint','Gợi ý từ mục tiêu','outline')}
  ${t.sample?`<section class="section" id="transfer-sample"><h3>Câu mẫu để tự đối chiếu</h3><p>${zh(escapeHTML(item.answer_zh),'sentence')}</p><p>${escapeHTML(item.check_vi)}</p><small>So sánh ý, trật tự từ và cách dùng từ mục tiêu; câu khác đúng nghĩa cũng có thể phù hợp. AI biên soạn · chưa duyệt bản ngữ · chưa có MP3 riêng.</small></section>
  ${btn('transfer-retry','Thử nói lại, ẩn mẫu','outline')}`:btn('transfer-sample','Đã thử nói, xem câu mẫu','primary')}
  <small>Không chấm đúng/sai tự động, không lưu điểm hoặc ghi âm.</small></div>`)
 if(focus)$(`#context-transfer [data-action="${focus}"]`)?.focus()
}
function openContextTransfer(){
 const id=currentPack().pack_id
 if(stage===0||!contextTransferItems[id])return
 stop();transferView={id,hint:false,sample:false};renderContextTransfer('transfer-hint')
}
function changeContextTransfer(action){
 const t=transferView;if(!t||stage===0||currentPack().pack_id!==t.id||!$('#context-transfer'))return
 if(action==='hint'&&!t.sample){t.hint=true;renderContextTransfer('transfer-sample')}
 else if(action==='sample'){t.hint=t.sample=true;renderContextTransfer('transfer-retry')}
 else if(action==='retry'){t.hint=t.sample=false;renderContextTransfer('transfer-hint')}
}
function contextExercises(pack){
 // v1.2: do not render any source text, questions, rewrite or speaking keys during blind listening, even in hidden details.
 if(stage===0)return '';
 const read=pack.reading,rewrite=pack.rewrite,speak=pack.speaking;const questions=pack.reading_questions?.length?pack.reading_questions:[read]
 if(!read||!rewrite||!speak)return ''
 return `<div class="panel stack" id="output-practice"><h2>Đầu ra thực chiến</h2>
 <details ${session?.phase===2?'open':''}><summary>1. Đọc hiểu</summary><div class="stack section">
 ${questions.map((r,qi)=>`<div class="section"><p>${qi+1}. ${zh(escapeHTML(r.question_zh||r.question_vi))}</p>
 ${readingOrder(expandedReadingOptions(pack,qi,r).length,pack.pack_id,qi,readingNonce).map(i=>btn('readingoption',zh(escapeHTML(expandedReadingOptions(pack,qi,r)[i])),'outline '+(readingChoice[qi]===i?'selected '+(i===r.answer_index?'state-correct':'state-wrong'):''),qi+':'+i,'',readingChoice[qi]===i)).join('')}
 <p id="reading-feedback-${qi}" aria-live="polite" class="reading-feedback${readingChoice[qi]===undefined?'':readingChoice[qi]===r.answer_index?' good':' bad'}">${readingChoice[qi]===undefined?'':`${readingChoice[qi]===r.answer_index?'Đúng':'Chưa đúng'} · ${escapeHTML(r.explanation_vi)}`}</p><small id="reading-first-${qi}" class="reading-first muted">${readingFirstLabel(readingFirst[qi],r)}</small></div>`).join('')}</div></details>
 <details ${session?.phase===3?'open':''}><summary>2. Sắp xếp / viết lại</summary><div class="stack section"><p>${escapeHTML(rewrite.prompt_vi)}</p><p>${(rewrite.chunks_zh||[]).map(x=>zh(escapeHTML(x))).join(' / ')}</p>
 <textarea id="contextRewriteDraft" rows="2" placeholder="Viết câu của bạn…" aria-label="Câu viết lại">${escapeHTML(contextDraft(pack.pack_id))}</textarea>
 ${btn('contextreveal',practiceShow.rewrite?'Ẩn đáp án':'Xem đáp án','outline','rewrite')}
 <div id="contextRewriteFeedback" aria-live="polite">${practiceShow.rewrite?`<p>${zh(escapeHTML(rewrite.answer_zh))}</p><p>${escapeHTML(rewrite.answer_vi)}</p>${lookup[rewrite.grammar_id]?btn('detail','Xem ngữ pháp','outline',rewrite.grammar_id):''}`:''}</div></div></details>
 ${speak.follow_up_zh?`<section class="section"><h3>3. Kể lại và trả lời</h3>${btn('retell','Bắt đầu nói','primary',packIndex-34)}</section>`:`<details ${session?.phase===3?'open':''}><summary>3. Nói 45–60 giây</summary><div class="stack section"><p>${escapeHTML(speak.prompt_vi)}</p><p>Từ khóa: ${(speak.required_phrases||[]).map(x=>zh(escapeHTML(typeof x==='string'?x:x.zh))+' '+escapeHTML(typeof x==='string'?'':x.vi||'')).join(' · ')}</p>
 ${btn('contextreveal',practiceShow.speaking?'Ẩn câu mẫu':'Xem bài nói mẫu sau khi tự nói','outline','speaking')}
 ${practiceShow.speaking?`<p>${zh(escapeHTML(speak.model_zh))}</p><p>${escapeHTML(speak.model_vi)}</p>${sound(speak.model_zh)}`:''}</div></details>`}
 ${contextTransferButton(pack)}
 <small>Ngữ liệu AI chưa qua người bản ngữ.</small></div>`
}
function updateReadingAnswer(section,qi,oi,r,first){
 for(const option of section.querySelectorAll('[data-action="readingoption"]')){
  const [question,index]=option.dataset.v.split(':').map(Number);if(question!==qi)continue
  option.classList.toggle('state-correct',index===oi&&oi===r.answer_index);option.classList.toggle('state-wrong',index===oi&&oi!==r.answer_index);option.classList.toggle('selected',index===oi);option.setAttribute('aria-pressed',String(index===oi))
 }
 const msg=section.querySelector('#reading-feedback-'+qi);if(msg){const correct=oi===r.answer_index;msg.className='reading-feedback '+(correct?'good':'bad');msg.textContent=(correct?'Đúng':'Chưa đúng')+' · '+r.explanation_vi}
 if(first!==undefined){const firstNote=section.querySelector('#reading-first-'+qi);if(firstNote)firstNote.textContent=readingFirstLabel(first,r)}
}
function conversation(){
 const pack=currentPack(),l=pack.items[dialogStep]||pack.items[0]
 const units=[];l.tokens.forEach((t,i)=>{
  if(!t.p&&/^\p{P}+$/u.test(t.t)&&units.length){units[units.length-1].suffix+=t.t;return}
  units.push({t,i,suffix:''})
 });const token=({t,i,suffix})=>'<span class="tone-unit">'+(t.p?btn('token-info','<small>'+escapeHTML(t.p)+'</small>'+zh(escapeHTML(t.t)),'token tone-chunk',i):zh(escapeHTML(t.t)))+(suffix?'<span class="tone-punctuation">'+zh(escapeHTML(suffix))+'</span>':'')+'</span>'
 return `<div class="panel stack" style="margin-top:18px">
 <div class="between"><h2>Hội thoại</h2>${rateSelect()}</div>
 <label>Chủ đề <select id="contextPack" ${session&&page==="hoc"&&hasCourse?"disabled":""}>${opts(talkPacks.map((x,i)=>[i,escapeHTML(i===0?'Gói mẫu cũ (chỉ hội thoại) · '+x.topic:x.topic)]),packIndex)}</select></label>
 <div class="row wraprow">${['Nghe mù','Xem chữ','Tách âm','Nhại câu'].map((s,n)=>btn('step',`${n+1}. ${s}`,n===stage?'primary':'outline',n)).join('')}</div>
 <div class="bubble stack">
 <div class="between"><strong><span class="turn-number">${String(dialogStep+1).padStart(2,'0')}</span> ${escapeHTML(l.speaker)} · ${dialogStep+1}/${pack.items.length}</strong>${packIndex?btn('clip',I('Volume2')+'Nghe','primary','','Nghe phát âm'):sound(l.zh)}</div>
 ${stage===0?'Hãy nghe và đoán ý trước khi xem lời thoại.':stage===1?zh(escapeHTML(l.zh),'sentence'):`<div><div class="tokens">${units.map(token).join('')}</div><p>${escapeHTML(l.vi)}</p></div><details class="tone-notes"><summary>Ghi chú phát âm & bẫy dịch</summary><p>${escapeHTML(l.phonetic_notes||'Chưa có ghi chú phát âm.')}</p><small class="study-note">${escapeHTML(l.sct2_trap_hint||'')}</small></details>`}
 ${stage===3?'<p>Nghe từng nhịp, bấm phát lại rồi nói cùng người đọc. Thử giảm tốc độ nếu cần.</p>':''}</div>
 <div class="between"><div class="row">${dialogStep>0?btn('talkline','Lượt trước','outline',dialogStep-1):''}${dialogStep<pack.items.length-1?btn('talkline','Lượt sau','outline',dialogStep+1):''}</div>${btn('step',stage===3?'Nghe lại từ đầu':'Bước tiếp theo','primary',(stage+1)%4)}</div></div>${stage>0?`<details class="panel context-transcript"><summary>Toàn văn hội thoại · ${pack.items.length} lượt</summary>${pack.items.map((l,i)=>`<div class="reading-turn transcript-turn"><p class="transcript-line"><span class="turn-number">${String(i+1).padStart(2,'0')}</span> ${escapeHTML(l.speaker)} · ${zh(escapeHTML(l.zh))}</p>${btn('transcript-audio',I('Volume2')+' Nghe','outline transcript-audio',i,'Nghe lượt '+String(i+1).padStart(2,'0'))}</div>`).join('')}</details>`:''}${contextExercises(pack)}`
}
let stage=0
function study(){
 if(session?.done)return sessionPanel()
 if(inlineTopic>=0)return (session?sessionPanel():'')+inlinePractice()
 const w=lookup[state.id],cards=state.mode==='cards'
 let content
 if(session?.phase===0&&!queueForDay().due.length)content='<section class="panel stack empty"><h2>Chưa có lượt đến hạn</h2>'+btn('session-next','Sang từ mới / ngữ pháp','primary')+'</section>'
 else if(sessionDrill)content=drillPanel()
 else if(state.mode==='talk')content=conversation()
 else {
  const lock=!Engine.isCore(w)&&!Engine.isOpted(state,w.id)?'':Engine.check(state,w.id,state.mode)
  const recall=session?.phase===1&&session.activeNew===w.id&&back
  const action=cards?(recall?btn('session-recall','Bắt đầu truy hồi: Nghe','primary'):btn('flip',I('RotateCw')+(back?'Mặt trước':'Lật thẻ'),'primary')):!answer?btn('answer','Xem đáp án','primary'):lock?'<small class="muted lock">'+lock+'</small>':rating()
  const arrows=session?'':'<div class="navbtn">'+btn('prev',I('ChevronLeft'),'round','','Thẻ trước')+btn('next',I('ChevronRight'),'round','','Thẻ tiếp theo')+'</div>'
  content=(session?'':tabs(modes.slice(0,3),state.mode,'mode'))+`<div class="deck">${cards?card(w):quiz(w)}<div class="controls">${action}${arrows}</div></div>`
 }
 const course=session&&hasCourse
 if(course&&session.phase===0&&!queueForDay().due.length)content+=Course.overview()
 if(course&&session.phase===1&&cards&&!state.records[w.id]&&w.hanzi&&Engine.isCore(w)&&!sessionDrill)content+='<div class="row">'+btn('lesson-skip','Đã biết · bỏ qua','outline',w.id)+'</div>'
 if(course&&session.phase===3&&stage>0)content=Course.exercises()+'<details><summary>Hội thoại và bài nói mở rộng</summary>'+content+'</details>'
 if(course&&session.phase>=2)content=(window.HanziD02?.sessionPanelFor(session,stage===0)||'')+content
 return sessionPanel()+'<div class="learning">'+(course?'<p class="eyebrow">'+escapeHTML(Course.titleText())+'</p>':'')+content+'</div>'
}

function oldAudit(){
 const rows=db.dialogue.items,T=rows.flatMap(x=>x.tokens).filter(x=>!['。','？','，'].includes(x.t))
 const matched=T.filter(t=>db.hsk.some(k=>k.word===t.t&&k.pinyin===t.p&&k.level<=Number(db.dialogue.level.split('_')[1])))
 const ids=arr=>new Set(arr.map(x=>x.id||x.line_id)).size===arr.length
 const checks=[
 ['ID không trùng',ids([...all,...db.chars,...rows])],
 ['Liên kết chữ Hán',db.words.every(x=>x.hanzi_ids.map(id=>lookup[id]?.char||'?').join('')===x.hanzi)],
 ['Từ dễ nhầm',db.words.every(x=>x.tier2.confusable_ids.every(id=>catalog.has(id)&&catalog.get(id)?.hanzi))],
 ['Ghép token thành câu',rows.every(x=>x.tokens.map(t=>t.t).join('')===x.zh)],
 ['Liên kết từ và ngữ pháp',rows.every(x=>x.grammar_ids.every(id=>lookup[id]?.pattern)&&x.tokens.every(t=>!t.v_id||(x.vocab_ids.includes(t.v_id)&&lookup[t.v_id]?.hanzi===t.t))&&x.vocab_ids.every(id=>x.tokens.some(t=>t.v_id===id)))],
 ['Độ phủ HSK từ 95%',matched.length>=T.length*.95],
 ['Có tần suất SUBTLEX-CH',db.words.every(x=>x.tier1.subtlex_rank>0&&Number.isFinite(x.tier1.subtlex_per_million))]]
 const pass=checks.filter(x=>x[1]).length
 return header('FlaskConical','Chinese Learning OS · v0.2','Kiểm thử dữ liệu',btn('audit',I('RefreshCw')+'Kiểm tra lại','outline'))+`<div class="stack"><div class="grid">${[['Kiểm tra trên web',pass+'/'+checks.length],['Lượt từ thuộc HSK 1–4',matched.length+'/'+T.length],['Cảnh báo dữ liệu',db.warnings.length],['Bài kiểm thử Python đã đạt',db.tests.length]].map(([a,b])=>`<div class="panel"><span class="stat">${b}</span>${a}</div>`).join('')}</div><div class="panel stack"><h2>Kiểm tra trực tiếp</h2>${checks.map(([a,b])=>`<div class="between">${a}<strong class="${b?'good':'bad'}">${b?'Đạt':'Cần sửa'}</strong></div>`).join('')}</div>
 <div class="panel stack"><h2>Báo cáo khi dựng bản v0.2</h2><p>Phần này lưu kết quả từ bộ kiểm thử Python. Các lần kiểm tra trên web chỉ chạy lại bảy quy tắc phía trên.</p>
 <details><summary>${db.warnings.length} cảnh báo cần rà soát</summary>${db.warnings.map(s=>`<p>${s}</p>`).join('')}</details>
 <details><summary>Mô phỏng 30 ngày</summary>${Object.values(db.simulation).map((s,n)=>`<p>${['Nhớ tốt','Đúng sai xen kẽ','Nghỉ năm ngày','Chỉ giỏi nghe'][n]} · ${s.correct}/${s.attempts} lượt đúng. Thành thạo ${s.mastered.listening} mục nghe và ${s.mastered.production} mục dịch.</p>`).join('')}<small>Các số liệu mô phỏng không được tính vào hồ sơ.</small></details>
 <details><summary>${db.tests.length} bài kiểm thử Python</summary><ul>${db.tests.map(t=>`<li>${t}</li>`).join('')}</ul></details>
 <details><summary>Nguồn và ghi công</summary><p>Đề cương HSK 11/2025 · SUBTLEX-CH (Cai & Brysbaert, 2010) · <a class="good" href="https://www.mdbg.net/chinese/dictionary?page=cc-cedict">CC-CEDICT</a> do MDBG phát hành, trích lọc và chuyển pinyin theo <a class="good" href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</p><p>Chữ và phân rã từ <a class="good" href="https://github.com/skishore/makemeahanzi">Make Me a Hanzi</a> (dictionary.txt) · <a href="licenses/LGPL" class="good">LGPL 3+</a>. Giọng tổng hợp <a class="good" href="licenses/melo.txt">MeloTTS</a> qua sherpa-onnx. Nội dung chưa được giáo viên bản ngữ duyệt.</p></details></div></div>`
}


function modal(label,content){
 const modalKind=label==='Tra nhanh'?'quick':label==='Cài đặt & Thông tin'?'settings':''
 dlg.setAttribute?.('data-modal-kind',modalKind)
 popup.innerHTML=`<div class="between modal-heading"><h2>${label}</h2>${btn('close',I('X'),'icon','','Đóng')}</div>`+content+(modalKind==='settings'?'<div class="settings-footer">'+btn('close','Đóng cài đặt','outline')+'</div>':'')
 if(!dlg.open)dlg.showModal()
 dlg.scrollTop=0
}
let lastRoute='',freeMode=false,theme='auto',effects=true
try{theme=localStorage.getItem('hanzi-lab:theme')||'auto';effects=localStorage.getItem('hanzi-lab:effects')!=='off'}catch{}
function applyTheme(){
 const dark=theme==='dark'||(theme==='auto'&&window.matchMedia?.('(prefers-color-scheme: dark)').matches)
 if(document.documentElement)document.documentElement.dataset.theme=dark?'dark':'light'
}
applyTheme()
let fxContext
function feedback(ok){
 const root=document.documentElement
 if(root){root.dataset.result=ok?'good':'bad';setTimeout(()=>delete root.dataset.result,450)}
 if(!effects||!window.AudioContext)return
 try{
 const c=fxContext??=new window.AudioContext(),o=c.createOscillator(),g=c.createGain()
 o.frequency.value=ok?740:330
 g.gain.setValueAtTime(.055,c.currentTime);g.gain.exponentialRampToValueAtTime(.0001,c.currentTime+.115)
 o.connect(g);g.connect(c.destination);o.start();o.stop(c.currentTime+.12)
 }catch{}
}
function streakDays(){
 const d=new Date()
 const real=()=>state.days[Engine.iso(d.getTime())]?.count>0
 if(!real())d.setDate(d.getDate()-1)
 let n=0
 while(real()){n++;d.setDate(d.getDate()-1)}
 return n
}
function phasesBar(active=-1){
 return '<div class="phases">'+['Ôn tập','Học mới','Nghe đọc','Viết nói'].map((label,i)=>{
 const m=[8,6,6,5][i],pct=i===active?Math.max(0,Math.min(100,100*(1-sessionRemaining()/(60000*m)))):i<active?100:0
 return '<div class="'+(i===active?'current':'')+'"><span><i id="phase'+i+'" style="width:'+pct+'%"></i></span><strong>'+label+'</strong><small>'+m+' phút</small></div>'
 }).join('')+'</div>'
}
function home(){
 const n=new Set(queueForDay().due.map(o=>o.w.id)).size
 return '<section class="today"><div class="vista"><div class="eyebrow">'+I('BookOpen')+' HSK 4</div><h1>Buổi học hôm nay</h1><div class="todaystats"><div>'+I('Clock')+'<strong>'+n+'</strong> mục đến hạn</div><div>'+I('Flame')+'<strong>'+streakDays()+'</strong> ngày liên tiếp</div></div></div><div class="plan">'+phasesBar()+'<div class="launch">'+(hasCourse?Course.picker()+'<a class="btn outline" href="#bai-hoc">Mở bài học</a>':'')+btn('session-start','Bắt đầu phiên 25 phút '+I('ChevronRight'),'primary')+'</div></div></section>'+(window.HanziL2?.link()||'')
}
function referenceHub(){
 const controls='<div class="between wraprow"><div class="row wraprow">'+btn('saved',I('Bookmark')+'Đã lưu','outline')+'<a class="btn outline" href="#tien-do">'+I('ChartNoAxesColumn')+'Tiến độ</a></div><a class="btn outline" href="#thong-tin">'+I('Settings')+'Cài đặt</a></div>'
 return controls+library()+'<section id="thong-tin" class="panel stack"><h2>Cài đặt &amp; Thông tin</h2><div class="row wraprow">'+btn('settings','Cài đặt và sao lưu','outline')+'<a class="btn outline" href="#kiem-thu">Dữ liệu và kiểm thử</a>'+btn('queue','Mục cần đối chiếu','outline')+'</div>'+sourceInfo()+'</section>'
}
function render(){
 stop()
 const route=location.hash.slice(1)
 page=['bai-hoc','tien-do','kiem-thu','thong-tin','luyen-sau'].includes(route)?route:paths.find(x=>x[0]===route)?.[0]||'hoc'
 const tab=page==='bai-hoc'?'hoc':page==='luyen-sau'?'noi-viet':['tien-do','kiem-thu','thong-tin'].includes(page)?'kho':page
 $('nav').innerHTML=paths.map(([id,ic,name])=>`<a href="#${id}" ${tab===id?'class="on" aria-current="page"':''}>${I(ic)}${name}</a>`).join('')
 const content={
  'bai-hoc':()=>Course.pageView(),
  hoc:()=>session||sessionDrill||freeMode?study():home(),
  'ngu-canh':()=>inlineTopic>=0?inlinePractice():'<div class="reader">'+conversation()+(window.HanziD02?.context(currentPack().pack_id,stage===0)||'')+(!session||session.done?'<details class="panel phonetics"><summary>Luyện phát âm</summary><div class="row wraprow">'+btn('tone-open','Luyện nghe thanh 1/3','outline')+btn('tone24-open','Luyện nghe thanh 2/4','outline')+btn('initial-open','Luyện âm đầu z/zh, c/ch, s/sh','outline')+btn('sequence-open','Nghe liền 3 câu','outline')+'</div><details class="foundation"><summary>Ôn nền HSK 3 (tùy chọn)</summary>'+btn('reflex-open','Ôn nền riêng · Phản xạ HSK3 · 2 giây','outline')+'</details></details>':'')+'</div>',
  'noi-viet':()=>'<div class="l2-practice-link">'+(window.HanziL2?.link()||'')+'</div>'+practiceFrame(),'luyen-sau':()=>window.HanziL2?.page()||'<p>Chưa tải được bài luyện bổ trợ.</p>',kho:referenceHub,'thong-tin':referenceHub,
  'tien-do':()=>'<a class="btn outline back-link" href="#kho">Tra cứu</a>'+progress(),
  'kiem-thu':()=>'<a class="btn outline back-link" href="#thong-tin">Cài đặt &amp; Thông tin</a>'+report()
 }
 const keepMore=$('#moreCard')?.open&&back
 main.innerHTML=content[page]()+(!persisted?'<p class="bad">Trình duyệt không cho phép lưu tiến độ trên thiết bị này.</p>':'')
 if(keepMore&&$('#moreCard'))$('#moreCard').open=true
 if(page==='thong-tin'&&route!==lastRoute)$('#thong-tin')?.scrollIntoView?.()
 lastRoute=route
 const list=$('main .studylist')
 if(list){
 list.scrollTop=railY
 const row=list.querySelector('.active')
 if(row){let top=row.getBoundingClientRect().top-list.getBoundingClientRect().top;if(top<0||top+row.offsetHeight>list.clientHeight)list.scrollTop+=top-72}
 }
}
function sessionPanel(){
 if(!session)return ''
 if(session.done)return '<section class="panel session-box stack"><h2>Đã kết thúc phiên</h2><p>Thời gian học '+clockText(session.elapsed)+' · vượt chặng '+clockText(session.overshoot||0)+'</p><p class="muted">Tổng 25 phút: '+(session.elapsed>25*60000?'vượt '+clockText(session.elapsed-25*60000):'còn '+clockText(25*60000-session.elapsed))+' · vượt chặng không nhất thiết vượt tổng.</p>'+phasesBar(4)+btn('session-end','Về trang học','primary')+'</section>'
 const x=sessionPhases[session.phase]
 return '<section class="panel session-box stack"><div class="between"><h2>'+x.title+'</h2><strong id="session-clock" aria-live="off">'+sessionClockLabel()+'</strong></div>'+phasesBar(session.phase)+'<p class="muted" id="session-total-clock" aria-live="off">'+sessionTotalLabel()+'</p><p id="session-clock-note" role="status">'+sessionPacingNote()+'</p><div class="row wraprow session-actions">'+btn('session-pause',session.paused?'Tiếp tục':'Tạm dừng','outline')+btn('session-end','Dừng phiên','outline')+(session.phase===1?btn('drill-open','Điền khuyết','outline')+btn('session-new','Mục khác','outline'):'')+btn('session-next',session.phase===3?'Kết thúc phiên':'Sang chặng tiếp','outline')+'</div></section>'
}


function resetView(){back=false;draft='';answer=false;frontHint=false;grammarUnit=grammarDrill=0;grammarDraft='';grammarReveal=false;microMode='production';microRated=false}
function choose(id,mode=state.mode){
 if(!session)freeMode=true
 if(!db.ex[id])return
 if(!group().includes(lookup[id])){railY=0;groupOverride=''}
 state.id=id;state.mode=mode;q='';sessionDrill=false;resetView();save()
 if(dlg.open)dlg.close()
 if(page!=='hoc')location.hash='hoc';else render()
}
function change(dir){const a=group();choose(a[(a.indexOf(lookup[state.id])+dir+a.length)%a.length].id)}
function saved(){
 const w=state.saved.map(id=>lookup[id]).filter(Boolean)
 modal('Thẻ đã lưu',w.length?`<div class="list">${rows(w,'','learn')}</div>`:'<p>Chạm vào biểu tượng dấu trang trên thẻ để lưu lại.</p>')
}
document.addEventListener('click',e=>{
 const b=e.target.closest('[data-action]')
 if(!b&&e.target.closest('a[href="#hoc"]')){freeMode=false;inlineTopic=-1;if(!session)sessionDrill=false;if(page==='hoc')render()}
 if(!b){if(e.target===dlg)dlg.close();return}
 const {action:a,v}=b.dataset
 if(hasCourse&&a.startsWith('lesson-')){Course.handle(a,v,b);return}
 railY=$('main .studylist')?.scrollTop||0
 switch(a){
 case 'sequence-open':openSequence();return
 case 'sequence-set':sequenceSet(Number(v));return
 case 'sequence-play':sequencePlay();return
 case 'sequence-cancel':sequenceCancel();return
 case 'sequence-reveal':sequenceReveal();return
 case 'sequence-next':sequenceNext();return
 case 'reflex-open':openReflex();return
 case 'reflex-set':reflexSet(Number(v));return
 case 'reflex-start':reflexStart();return
 case 'reflex-reveal':reflexReveal();return
 case 'reflex-next':reflexNext();return
 case 'tone-open':openToneRound();return
 case 'tone24-open':openToneRound('24');return
 case 'initial-open':openToneRound('initial');return
 case 'tone-play':tonePlay();return
 case 'tone-answer':toneAnswer(v);return
 case 'tone-next':toneNext();return
 case 'tone-compare':toneCompare(v,b);return
 case 'word-audio':{const w=lookup[v];window.HanziVoice.play(v,HS.v11?.vocab?.audio_by_id?.[v]?.zh||w.hanzi,b,state.rate,toast);return}
 case 'clip':{const toggle=b.classList.contains?.('playing');stop();if(toggle)return;const line=currentPack().items[dialogStep];if(window.HanziVoice)window.HanziVoice.play(line.line_id,line.zh,b,state.rate,toast);else say(line.zh,b);return}
 case 'transcript-audio':{if(stage===0)return;const i=Number(v),line=Number.isInteger(i)&&currentPack().items[i];if(!line)return; if(!packIndex){if(db.audio[line.zh])play(db.audio[line.zh],b);else say(line.zh,b);return}const toggle=b.classList.contains?.('playing');stop();if(toggle)return;if(window.HanziVoice)window.HanziVoice.play(line.line_id,line.zh,b,state.rate,toast);else say(line.zh,b);return}
 case 'speak':say(v,b);return
 case 'play':play(v,b);return
 case 'filter':scope=v;offset=0;kq='';break
 case 'queue':scope='pending';offset=0;band=4;kq='';if(page!=='kho'){location.hash='kho';return}break
 case 'page':offset=Math.max(0,offset+Number(v));$('#bookList').innerHTML=bookList();return
 case 'hz':inspectChar(v);return
 case 'token-info':{
  const items=currentPack().items
  const line=items[dialogStep]||items[0];quickLookup(line.tokens[Number(v)],line)
  return
 }
 case 'entry':if(b.closest?.('#bookList'))quickLookup({v_id:v});else entry(v);return
 case 'entry-full':entry(v);return
 case 'resolve':resolveEntry(v);return
 case 'pick':selectCandidate(v);return
 case 'cap-preset':{const n=Number(v);if([35,60,80].includes(n)&&$('#cap'))$('#cap').value=String(n);return}
 case 'limits':{
 const a=Number($('#cap').value),n=Number($('#newcap').value)
 if(!Number.isInteger(a)||a<1||a>200||!Number.isInteger(n)||n<0||n>50||!$('#newcap').value){$('#limitsNote').textContent='Chọn trần 1–200 và số mục mới 0–50.';return}
 const issue=Engine.configureLimits(state,a,n);if(issue){$('#limitsNote').textContent=issue;return}save();dlg.close();toast(persisted?'Đã lưu giới hạn':'Chưa lưu được. Hãy xuất hồ sơ.');break}
 case 'resume':{const [m,id]=v.split(':');const error=Engine.release(state,id,m);if(error){toast(error);return}save();break}
 case 'enroll':{if(!db.ex[v])return;const quick=b.closest?.('.quick-lookup');Engine.enroll(state,v);save();if(quick&&dlg.open){b.textContent='✓ Đã thêm vào ôn';b.disabled=true;b.className='outline state-correct';b.removeAttribute('data-action');quick.querySelector('.quick-actions')?.setAttribute('aria-live','polite');return}if(dlg.open){if(catalog.has(v))entry(v);else detail(lookup[v])}toast('Đã đưa vào lịch ôn.');break}
 case 'export':exportProfile();return
 case 'practice-export':exportPracticeBackup();return
 case 'practice-import':{const file=$('#practiceImporter');if(file){file.value='';file.click()}return}
 case 'practice-accept':acceptPracticeBackup();return
 case 'export-stored':exportStoredProfile();return
 case 'import':$('#importer').value='';$('#importer').click();return
 case 'accept':acceptBackup();return
 case 'prev':change(-1);return
 case 'next':change(1);return
 case 'flip':flipStudyCard();break
 case 'session-recall':sessionRecall();return
 case 'front-hint':frontHint=!frontHint;break
 case 'session-start':startSession();return
 case 'session-next':inlineTopic=-1;nextSessionPhase();return
 case 'session-pause':sessionPause();return
 case 'session-end':inlineTopic=-1;freeMode=false;session=null;sessionDrill=false;break
 case 'session-new':sessionNew();return
 case 'drill-open':selectDrill(Math.floor(Date.now()/86400000)%Math.max(1,activeDrills().length));break
 case 'drill-audit':selectDrill(activeDrills().findIndex(d=>d.kind==='audit_probe'));break
 case 'drill-original':selectDrill(0);break
 case 'drill-close':sessionDrill=false;break
 case 'drill-next':selectDrill(drillIndex+1);break
 case 'drill-options':drillOptions=!drillOptions;break
 case 'drill-choice':drillChoice=v;drillDraft=v;drillReveal=false;break
 case 'drill-reveal':if(!hasAnswerContent(drillChoice||drillDraft)){drillReveal=false;clearDrillFeedback();toast('Hãy thử trả lời trước.');return}drillReveal=true;break
 case 'grammar-unit':grammarUnit=Number(v);grammarDrill=0;resetMicroPractice();break
 case 'grammar-drill':grammarDrill=Number(v);resetMicroPractice();break
 case 'grammar-mode':if(['listening','production'].includes(v)){microMode=v;resetMicroPractice()}break
 case 'grammar-reveal':grammarReveal=!grammarReveal;break
 case 'grammar-rate':{const w=lookup[state.id],pick=selectedMicro(w);if(!pick||!grammarReveal||microRated||!['pass','hint','fail'].includes(v))return;const ok=saveMicroGrade(w.id,pick.d,microMode,v);microRated=true;toast(ok?'Đã lưu tiến độ nhóm nhỏ.':'Tiến độ chỉ ở bộ nhớ tạm; hãy xuất để sao lưu.');break}
 case 'grammar-repeat':resetMicroPractice();break
 case 'grammar-export':exportMicroGrammar();return
 case 'grammar-import':$('#grammarImporter')?.click();return
 case 'answer':answer=true;break
 case 'rate':if(checkStudyConflict()){toast('Hồ sơ đã đổi ở tab khác. Hãy tải lại trước khi ghi lượt ôn.');return}feedback(v==='pass');record(v);return
 case 'choose':choose(v,state.mode==='talk'?'cards':state.mode);return
 case 'learn':choose(v,'cards');return
 case 'practice':{let [m,id]=v.split(':');choose(id,m);return}
 case 'mode':if(session&&!session.done&&session.phase===0&&!queueForDay().due.length){toast('Không có lượt đến hạn; sang chặng tiếp theo.');return}if(state.mode===v&&!sessionDrill)return;stage=dialogStep=0;choose(state.id,v);return
 case 'cat':cat=v;kq='';break
 case 'mark':{
 let has=state.saved.includes(v)
 state.saved=has?state.saved.filter(x=>x!==v):[...state.saved,v];save()
 if(dlg.open){if(catalog.has(v))entry(v);else detail(lookup[v])}
 toast(!persisted?'Không thể lưu trên trình duyệt này':has?'Đã bỏ lưu':'Đã lưu thẻ')
 break}
 case 'detail':detail(lookup[v]);return
 case 'transfer-open':openContextTransfer();return
 case 'transfer-hint':changeContextTransfer('hint');return
 case 'transfer-sample':changeContextTransfer('sample');return
 case 'transfer-retry':changeContextTransfer('retry');return
 case 'retell':if(stage>0&&currentPack().speaking?.follow_up_zh){inlineTopic=packIndex-34;render();$('.returnbar')?.scrollIntoView?.();return}break
 case 'exit-retell':inlineTopic=-1;break
 case 'step':stage=Number(v);break
 case 'talkline':dialogStep=Math.max(0,Math.min(Number(v),currentPack().items.length-1));break
 case 'readingoption':{if(stage===0)return;const [qi,oi]=v.split(':').map(Number);const pack=currentPack(),r=(pack.reading_questions?.length?pack.reading_questions:[pack.reading])[qi];if(!r||!Number.isInteger(oi)||oi<0||oi>=(r.options_zh||r.options_vi).length)return;if(readingFirst[qi]===undefined)readingFirst[qi]=oi;readingChoice[qi]=oi;feedback(r.answer_index===oi);const section=b.closest('details');if(section){updateReadingAnswer(section,qi,oi,r,readingFirst[qi]);return}break}
 case 'contextreveal':{if(stage===0)return;if(v==='rewrite'||v==='speaking'){if(v==='rewrite'&&!practiceShow.rewrite&&!hasAnswerContent(contextDraft(currentPack().pack_id))){clearRewriteFeedback();toast('Hãy thử viết câu trước.');return}practiceShow[v]=!practiceShow[v];const section=b.closest('details');if(section){const typed=section.querySelector('textarea')?.value;const temp=document.createElement('div');temp.innerHTML=contextExercises(currentPack());section.innerHTML=temp.querySelectorAll('details')[v==='rewrite'?1:2].innerHTML;if(typed!==undefined&&section.querySelector('textarea'))section.querySelector('textarea').value=typed;section.open=true;return}}break}
 case 'audit':toast('Đã kiểm tra lại dữ liệu HSK.');break
 case 'close':dlg.close();return
 case 'saved':saved();return
 case 'list':modal('Danh sách học',rail().replace('id="query"','id="queryMobile"'));return
 case 'refresh': if(!draft||confirm('Câu trả lời đang nhập sẽ bị xóa. Tải lại trang?'))location.reload();return
 case 'settings':settings();return
 }
 render()
})
document.addEventListener('input',e=>{
 if(hasCourse)Course.input(e.target)
 const {id,value}=e.target
 if(id==='contextRewriteDraft'){saveContextDraft(currentPack().pack_id,value);practiceShow.rewrite=false;clearRewriteFeedback();return}
 if(id==='draft')draft=value
 if(id==='grammarDraft')grammarDraft=value
 if(id==='drillDraft'){drillDraft=value;drillChoice=null;drillReveal=false;clearDrillFeedback()}
 if(id==='query'||id==='queryMobile'){
 q=value;document.querySelectorAll('.studylist').forEach(l=>l.innerHTML=rows(group(),q))
 }
 if(id==='catalogSearch'){kq=value;offset=0;$('#bookList').innerHTML=scope==='grammar'?grammarList():bookList()}
})
document.addEventListener('change',e=>{
 if(e.target.id==='lesson-index'){Course.set(Number(e.target.value));render();return}
 if(e.target.id==='theme-choice'){theme=e.target.value;applyTheme();try{localStorage.setItem('hanzi-lab:theme',theme)}catch{};return}
 if(e.target.id==='effects'){effects=e.target.checked;try{localStorage.setItem('hanzi-lab:effects',effects?'on':'off')}catch{};return}
 if(e.target.id==='contextPack'){packIndex=Number(e.target.value);dialogStep=stage=0;resetReading();practiceShow={rewrite:false,speaking:false};render();return}
 if(e.target.id==='band'){band=Number(e.target.value);offset=0;render()}
 if(e.target.id==='grammarImporter'){importMicroGrammar(e.target.files[0]);return}
 if(e.target.id==='importer'){importProfile(e.target.files[0]);return}
 if(e.target.id==='practiceImporter'){importPracticeBackup(e.target.files[0]);return}
 if(e.target.matches('.rate')){window.HanziVoice?.set(Number(e.target.value));if(player)player.playbackRate=currentSpeed();document.querySelectorAll('.rate').forEach(s=>s.value=currentSpeed())}
 if(e.target.matches('.group')){const key=e.target.value;groupOverride=key==='words'?'words':'';const w=db[key][0];if(w){choose(w.id,'cards');groupOverride=key==='words'?'words':'';render()}}
})
document.addEventListener('keydown',e=>{
 if((!session&&!freeMode)||page!=='hoc'||state.mode!=='cards'||dlg.open||e.target.matches('input,textarea,select')||e.altKey||e.metaKey||e.ctrlKey)return
 if(!session&&(e.key==='ArrowRight'||e.key==='ArrowLeft')){change(e.key==='ArrowLeft'?-1:1);e.preventDefault()}
 if(!sessionDrill&&session?.phase!==0&&e.code==='Space'&&!e.target.matches('button,a,summary')){e.preventDefault();flipStudyCard();render()}
})
dlg.addEventListener('close',stop)
dlg.addEventListener('close',cancelReflex)
dlg.addEventListener('close',cancelSequence)
document.addEventListener('visibilitychange',()=>{if(document.hidden&&sequenceRound){cancelSequence();stop();if(dlg.open&&$('#sequence-drill'))dlg.close()}})
document.addEventListener('visibilitychange',()=>{if(document.hidden&&reflexRound){cancelReflex();if(dlg.open&&$('#reflex-drill'))dlg.close()}})
window.addEventListener('hashchange',()=>{
 const next=location.hash.slice(1)||'hoc';inlineTopic=-1;if(dlg.open)dlg.close();
 if(session&&!session.done&&page==='hoc'&&next!=='hoc'){
  if(!session.paused){session.remaining=sessionRemainingRaw();session.paused=true;session.autoPaused=true}
  if(state.mode==='talk')session.contextView={packIndex,dialogStep,stage,readingChoice:{...readingChoice},readingFirst:{...readingFirst},readingNonce,practiceShow:{...practiceShow}}
 }
 if(page==='ngu-canh'||next==='ngu-canh'){stage=0;resetReading();practiceShow={rewrite:false,speaking:false}}
 if(session&&!session.done&&next==='hoc'&&page!=='hoc'&&session.contextView){
  ({packIndex,dialogStep,stage,readingChoice,readingFirst,readingNonce,practiceShow}=session.contextView);delete session.contextView
 }
 if(!session)resetView();render();if(page!=='thong-tin')window.scrollTo(0,0)
})
// v1.0: time-budgeted session, separate from FSRS, no fabricated review events.
const sessionPhases=[
 {title:'Ôn tập',minutes:8,desc:'Chỉ các lượt đến hạn; tự trả lời trước khi xem đáp án.'},
 {title:'Từ mới / ngữ pháp',minutes:6,desc:'Nghĩa và pinyin ẩn. Thử nhớ hoặc điền từ rồi xem lời giải.'},
 {title:'Nghe / đọc',minutes:6,desc:'Chọn một ngữ cảnh, nghe mù trước rồi đọc và làm câu hỏi.'},
 {title:'Viết / nói',minutes:5,desc:'Tự viết hoặc nói trước khi mở câu mẫu. Tự đối chiếu, chưa có chấm bản ngữ.'}
]
let session=null,sessionDrill=false,drillIndex=0,drillChoice=null,drillDraft='',drillReveal=false,drillOptions=false
let grammarUnit=0,grammarDrill=0,grammarDraft='',grammarReveal=false,frontHint=false
const activityStorageKey='hanzi-lab:session-v11';
let localActivity={seen:{},drafts:{}},activityPending={seen:{},drafts:{}};
function parseActivity(rawText){const parsed=JSON.parse(rawText||'null'),result={seen:{},drafts:{}};
 if(parsed&&typeof parsed==='object'){
  if(parsed.seen&&typeof parsed.seen==='object')for(const [id,date] of Object.entries(parsed.seen))if(known.has(id)&&typeof date==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(date))result.seen[id]=date;
  if(parsed.drafts&&typeof parsed.drafts==='object')for(const [id,value] of Object.entries(parsed.drafts))if(talkPacks.some(p=>p.pack_id===id)&&typeof value==='string'&&value.length<=50000)result.drafts[id]=value;
 }return result
}
function mergedActivity(rawText){const stored=parseActivity(rawText);return {seen:{...stored.seen,...activityPending.seen},drafts:{...stored.drafts,...activityPending.drafts}}}
try{localActivity=mergedActivity(localStorage.getItem(activityStorageKey))}catch{}
window.addEventListener('storage',e=>{if(e.key===storageKey&&e.newValue!==lastStudyRaw)flagStudyConflict();if(e.key===activityStorageKey){try{localActivity=mergedActivity(e.newValue)}catch{}}})
function persistActivity(){try{localStorage.setItem(activityStorageKey,JSON.stringify(localActivity));activityPending={seen:{},drafts:{}};return true}catch{return false}}
function persistActivityEntry(kind,id,value){
 localActivity[kind][id]=value;activityPending[kind][id]=value
 try{localActivity=mergedActivity(localStorage.getItem(activityStorageKey));return persistActivity()}catch{return false}
}
function contextDraft(id){return localActivity.drafts[id]||''}
function saveContextDraft(id,value){if(!talkPacks.some(p=>p.pack_id===id))return;if(!persistActivityEntry('drafts',id,String(value)))toast('Nháp giữ trong phiên này; trình duyệt không lưu được.')}
function todayKey(){return Engine.iso(Date.now())}
function markSessionViewed(id){if(!session||session.done||session.phase!==1||session.activeNew!==id)return;if(localActivity.seen[id]!==todayKey()&&!persistActivityEntry('seen',id,todayKey()))toast('Đã xem trong phiên; trình duyệt không lưu được trạng thái.')}
function flipStudyCard(){back=!back;if(back)markSessionViewed(state.id)}
function sessionRecall(){if(!session||session.done||session.phase!==1||session.activeNew!==state.id||!back)return;markSessionViewed(state.id);choose(state.id,'listening')}
const sessionRemainingRaw=()=>!session?0:session.paused?session.remaining:session.deadline-Date.now()
const sessionRemaining=()=>Math.max(0,sessionRemainingRaw())
const sessionOvershoot=()=>Math.max(0,-sessionRemainingRaw())
const clockText=ms=>{const sec=Math.ceil(ms/1000);return Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0')}
const sessionClockLabel=()=>sessionOvershoot()>0?'+'+clockText(sessionOvershoot()):clockText(sessionRemaining())
// Preserve fixed phase budgets while showing the actual overall 25-minute budget.
const sessionTotalElapsed=()=>!session?0:session.done?session.elapsed:session.elapsed+Math.max(0,sessionPhases[session.phase].minutes*60000-sessionRemainingRaw())
function sessionTotalLabel(){const diff=25*60000-sessionTotalElapsed();return diff<0?'Đã vượt tổng '+clockText(-diff):diff===0?'Đã hết tổng 25 phút':'Còn '+clockText(diff)+' / 25 phút'}
function sessionPacingNote(){
 if(!session||session.done)return ''
 if(session.autoPaused)return 'Đã tạm dừng khi rời tab Học. Bấm Tiếp tục khi sẵn sàng.'
 if(session.paused)return 'Tạm dừng. Thời gian không tính cho đến khi bấm Tiếp tục.'
 if(sessionTotalElapsed()>=25*60000)return 'Đã đủ 25 phút. Hoàn thành câu đang làm, kết thúc phiên khi sẵn sàng.'
 if(sessionRemaining()<=0)return 'Hết thời lượng chặng. Hoàn thành câu đang làm rồi sang chặng kế tiếp; kiểm tra thời gian tổng ở trên.'
 if(sessionRemaining()<=45000)return 'Còn tối đa 45 giây chặng này. Ưu tiên hoàn thành mục đang làm, không vội mở thêm mục mới.'
 return ''
}


function tickSession(){
 if(!session||session.done)return
 const fill=$('#phase'+session.phase)
 if(fill?.style)fill.style.width=Math.max(0,Math.min(100,100*(1-sessionRemaining()/(60000*sessionPhases[session.phase].minutes))))+'%'
 const el=$('#session-clock'),note=$('#session-clock-note'),total=$('#session-total-clock')
 if(el)el.textContent=sessionClockLabel()
 if(total)total.textContent=sessionTotalLabel()
 // Do not repeatedly re-announce the same aria-live note each tick.
 const message=sessionPacingNote();if(note&&note.textContent!==message)note.textContent=message
}
function sessionNew(){
 if(!session||session.done||session.phase!==1)return
 sessionDrill=false;session.activeNew=null
 const q=queueForDay(),today=todayKey()
 if(sessionRemaining()<=0||q.left<=0){sessionDrill=true;render();return}
 // Complete a genuinely answered first skill before taking a new item.
 const second=q.second.find(e=>!session.seen.has(e.w.id)&&q.plan.some(p=>p.w.id===e.w.id&&p.mode===e.mode))
 if(second){session.activeNew=second.w.id;session.seen.add(second.w.id);choose(second.w.id,second.mode);return}
 const seenToday=new Set([...Object.entries(localActivity.seen).filter(([,d])=>d===today).map(([id])=>id),...(q.log.introduced||[])]);
 const candidate=all.filter(w=>(!hasCourse||Course.eligible(w))&&(Engine.isCore(w)||Engine.isOpted(state,w.id))&&!state.records[w.id]&&!session.seen.has(w.id)&&!Engine.check(state,w.id,'listening')).sort((a,b)=>Number(Engine.isOpted(state,b.id))-Number(Engine.isOpted(state,a.id))||(a.simOrder??1e9)-(b.simOrder??1e9))
 const mayIntroduce=q.newLeft>0&&q.plan.some(e=>!state.records[e.w.id]);
 let next=null;
 if(mayIntroduce&&seenToday.size<state.daily_new_cap)next=candidate.find(w=>!localActivity.seen[w.id])||candidate.find(w=>localActivity.seen[w.id]!==today)||null;
 if(!next&&mayIntroduce)next=candidate.find(w=>localActivity.seen[w.id]===today)||null;
 if(next){session.activeNew=next.id;session.seen.add(next.id);choose(next.id,'cards');return}
 toast('Đã đủ mục mới theo giới hạn. Có thể tự luyện hoặc sang nghe/đọc.');sessionDrill=true;render()
}
function enterSessionPhase(i){
 if(!session)return
 session.phase=i;session.paused=false;session.autoPaused=false;delete session.contextView;session.remaining=sessionPhases[i].minutes*60000;session.deadline=Date.now()+session.remaining;sessionDrill=false;session.activeNew=null
 if(i===0){let next=queueForDay().due[0];if(next){choose(next.w.id,next.mode);return}state.mode='cards';resetView();render();return}
 if(i===1){sessionNew();return}
 if(i>=2){
  if(i===2){packIndex=hasCourse?Course.number():1+(Math.floor(Date.now()/86400000)%Math.max(1,talkPacks.length-1));if(packIndex>=talkPacks.length)packIndex=0;dialogStep=stage=0;resetReading();practiceShow={rewrite:false,speaking:false}}
  if(i===3&&stage===0)stage=1; // the next session phase explicitly unlocks output after blind listening
  state.mode='talk';resetView();render();if(i===3)document.querySelector(hasCourse?'.d02[data-kind=session],.course-ex':'#output-practice')?.scrollIntoView?.({block:'start'})
 }
}
function startSession(){if(hasCourse){Course.rank();Course.reset()}session={phase:0,paused:false,deadline:0,remaining:0,elapsed:0,overshoot:0,seen:new Set(),activeNew:null,done:false};enterSessionPhase(0)}
function nextSessionPhase(){if(!session||session.done)return;session.elapsed+=Math.max(0,sessionPhases[session.phase].minutes*60000-sessionRemainingRaw());session.overshoot+=sessionOvershoot();if(session.phase===3){session.done=true;render();return}enterSessionPhase(session.phase+1)}
function sessionPause(){if(!session||session.done)return;session.autoPaused=false;if(session.paused){session.deadline=Date.now()+session.remaining;session.paused=false}else{session.remaining=sessionRemainingRaw();session.paused=true}render()}
// v1.3 writing rubric. Original catalog and review engine are unchanged.
const writingRubric={
 "v11_probe_01": {
  "prompt_zh": "Dịch: Trưởng ca sắp xếp cho tôi kiểm tra lô hàng này.",
  "accepted_zh": [
   "班长安排我检查这批货。",
   "班长安排我检查这一批货。",
   "班长安排我去检查这批货。",
   "班长安排我来检查这批货。"
  ],
  "feedback_by_answer": {
   "班长安排我检查这批货。": {
    "status": "correct",
    "message": "安排+người+V; không dùng 整理 người."
   },
   "班长安排我去检查这批货。": {
    "status": "variant",
    "message": "去 trước 检查 tự nhiên, không đổi nội dung."
   }
  }
 },
 "v11_probe_02": {
  "prompt_zh": "Điền: 机器出了问题，请___通知维修人员。",
  "accepted_zh": [
   "及时",
   "马上"
  ],
  "feedback_by_answer": {
   "按时": {
    "status": "incorrect",
    "message": "Không có giờ hẹn, cần phản ứng kịp thời. 按时 chỉ có thể hợp nếu đã xác định một mốc giờ riêng; ở đề hiện tại chọn 及时."
   },
   "马上": {
    "status": "variant",
    "message": "马上 nhấn mạnh làm ngay. 及时 nhấn mạnh làm kịp lúc. Cả hai đều có thể dùng ở đây."
   }
  }
 },
 "v11_probe_03": {
  "prompt_zh": "Dịch: Tôi phụ trách kiểm tra số lượng.",
  "accepted_zh": [
   "我负责检查数量。",
   "我负责核对数量。",
   "我来负责检查数量。"
  ],
  "feedback_by_answer": {
   "我负责检查数量。": {
    "status": "correct",
    "message": "负责 có thể trực tiếp đi với cụm động từ + tân ngữ: 负责检查数量 (phụ trách việc kiểm tra số lượng)."
   },
   "我来负责检查数量。": {
    "status": "variant",
    "message": "来负责 tự nhiên và giữ mục tiêu 负责."
   }
  }
 },
 "v11_probe_04": {
  "prompt_zh": "Dịch: Hôm qua tôi đã chào anh ấy một tiếng.",
  "accepted_zh": [
   "我昨天跟他打了个招呼。",
   "昨天我向他打了个招呼。",
   "我昨天给他打招呼了。",
   "昨天我跟他打了个招呼。"
  ],
  "feedback_by_answer": {
   "我昨天打招呼了他。": {
    "status": "incorrect",
    "message": "Động từ ly hợp; người đi với 跟/向, không kéo tân ngữ trực tiếp ra sau."
   },
   "昨天我向他打了个招呼。": {
    "status": "variant",
    "message": "Có thể nêu người được chào trước 打招呼 bằng 向, 跟 hoặc 给."
   },
   "我昨天给他打招呼了。": {
    "status": "variant",
    "message": "Có thể nêu người được chào trước 打招呼 bằng 向, 跟 hoặc 给."
   },
   "我昨天打招呼他了。": {
    "status": "incorrect",
    "message": "Không kéo tân ngữ người trực tiếp sau 打招呼."
   }
  }
 },
 "v11_probe_05": {
  "prompt_zh": "Dịch: Xe buýt hết chuyến nên tôi đành đi bộ về.",
  "accepted_zh": [
   "公交车没了，我不得不走回家。",
   "末班公交车已经开走了，我不得不走回家。",
   "末班车已经开走了，我只好走路回家。"
  ],
  "feedback_by_answer": {
   "公交车没了，我不得不走回家。": {
    "status": "correct",
    "message": "Hoàn cảnh buộc phải làm."
   },
   "末班车已经开走了，我只好走路回家。": {
    "status": "variant",
    "message": "只好 thể hiện không còn cách nào khác. Câu mẫu dùng 不得不."
   }
  }
 },
 "v11_probe_06": {
  "prompt_zh": "Viết pinyin của 重 trong câu 这份报告得重写。",
  "accepted_zh": [
   "chóng",
   "chong2"
  ],
  "feedback_by_answer": {
   "zhòng": {
    "status": "incorrect",
    "message": "重写 = viết lại. Âm đọc cần đoạn ngữ cảnh, không kiểm tra bằng một chữ."
   },
   "zhong4": {
    "status": "incorrect",
    "message": "重写 là chóng, không zhòng. Bản số của lỗi đã phát hiện."
   }
  }
 },
 "v11_probe_07": {
  "prompt_zh": "Viết pinyin của 重 trong câu 这个箱子特别重。",
  "accepted_zh": [
   "zhòng",
   "zhong4"
  ],
  "feedback_by_answer": {
   "zhòng": {
    "status": "correct",
    "message": "Nặng/mức độ dùng zhòng."
   },
   "chong2": {
    "status": "incorrect",
    "message": "特别重 là nặng, zhòng."
   }
  }
 },
 "v11_probe_08": {
  "prompt_zh": "Dịch: Cô ấy không chỉ biết lái xe mà còn biết sửa xe.",
  "accepted_zh": [
   "她不仅会开车，还会修车。",
   "她不仅会开车，而且会修车。",
   "她不但会开车，还会修车。",
   "她不但会开车，而且还会修车。"
  ],
  "feedback_by_answer": {
   "她不仅会开车，还会修车。": {
    "status": "correct",
    "message": "不仅…还…; một chủ ngữ."
   },
   "她不但会开车，还会修车。": {
    "status": "variant",
    "message": "不但 và 不仅 đều có thể đi với 还."
   }
  }
 },
 "v11_probe_09": {
  "prompt_zh": "Dịch: Tôi đã đăng ký khóa học đó rồi.",
  "accepted_zh": [
   "我已经报名参加那门课了。",
   "那门课我已经报过名了。",
   "我已经报名参加那个课程了。",
   "那门课我已经报名了。"
  ],
  "feedback_by_answer": {
   "我已经报名了那个课程。": {
    "status": "incorrect",
    "message": "报名 là động từ ly hợp. Dùng 报名参加 + khóa học, hoặc đưa khóa học lên đầu câu: 那门课我已经报过名了。 Không kéo khóa học làm tân ngữ trực tiếp sau 报名了."
   },
   "那门课我已经报名了。": {
    "status": "variant",
    "message": "Đưa tên khóa học lên đầu làm chủ đề là một cách diễn đạt tự nhiên."
   },
   "我报名了那门课。": {
    "status": "review",
    "message": "Theo mục tiêu ly hợp trong app, mẫu này dùng 报名 trực tiếp tân ngữ. tự nhiên hơn 我报名参加了那门课. Lưu ý cách dùng khẩu ngữ có mở rộng."
   }
  }
 },
 "v11_probe_10": {
  "prompt_zh": "Dịch: Chị ấy tốt nghiệp đại học năm ngoái.",
  "accepted_zh": [
   "她去年大学毕业。",
   "她去年从大学毕业。",
   "她是去年大学毕业的。"
  ],
  "feedback_by_answer": {
   "她去年大学毕业。": {
    "status": "correct",
    "message": "大学毕业 / 从大学毕业, không 毕业大学."
   },
   "她是去年大学毕业的。": {
    "status": "variant",
    "message": "是…的 làm nổi thời gian, giữ 大学毕业."
   },
   "她去年毕业了大学。": {
    "status": "incorrect",
    "message": "毕业 không nhận 大学 như tân ngữ trực tiếp. dùng 从大学毕业."
   }
  }
 },
 "v11_probe_11": {
  "prompt_zh": "Dịch: Tôi thường tập thể hình sau giờ làm.",
  "accepted_zh": [
   "我下班后经常健身。",
   "我经常下班后健身。",
   "下班以后我常常健身。",
   "我经常在下班后健身。"
  ],
  "feedback_by_answer": {
   "我下班后经常健身。": {
    "status": "correct",
    "message": "Động từ trong bối cảnh rèn luyện."
   },
   "下班以后我常常健身。": {
    "status": "variant",
    "message": "以后/后 và 常常/经常 đều phù hợp."
   }
  }
 },
 "v11_probe_12": {
  "prompt_zh": "Dịch: Bác sĩ đã tiêm cho em bé một mũi.",
  "accepted_zh": [
   "医生给孩子打了一针。",
   "医生给小孩子打了一针。",
   "医生给宝宝打了一针。",
   "医生给小宝宝打了一针。"
  ],
  "feedback_by_answer": {
   "医生给孩子打了一针。": {
    "status": "correct",
    "message": "Giới từ 给 + người; 打了一针."
   },
   "医生给宝宝打了一针。": {
    "status": "variant",
    "message": "宝宝 sát nghĩa em bé hơn 孩子. ly hợp 打了一针."
   }
  }
 },
 "v11_probe_13": {
  "prompt_zh": "Điền: 他虽然年纪不大，但修机器的___很丰富。",
  "accepted_zh": [
   "经验"
  ],
  "feedback_by_answer": {
   "经历": {
    "status": "review",
    "message": "修机器的经历很丰富 có thể chỉ trải nghiệm, nhưng kỹ năng tích lũy chọn 经验."
   }
  }
 },
 "v11_probe_14": {
  "prompt_zh": "Dịch: Tôi cần xin thị thực trước khi xuất ngoại.",
  "accepted_zh": [
   "出国前我得申请签证。",
   "出国之前我必须申请签证。",
   "出国以前，我需要申请签证。",
   "我出国前需要申请签证。"
  ],
  "feedback_by_answer": {
   "出国前我得申请签证。": {
    "status": "correct",
    "message": "申请签证 = xin thị thực. Đặt 出国前 ở đầu câu để chỉ thời hạn, 得 (děi) nghĩa là cần/phải."
   },
   "出国以前，我需要申请签证。": {
    "status": "variant",
    "message": "需要 nghĩa là cần. 出国以前 đồng nghĩa 出国前."
   }
  }
 },
 "v11_probe_15": {
  "prompt_zh": "Viết pinyin và nghĩa tiếng Việt của 熟 trong câu 饭煮熟了，快来吃吧。",
  "accepted_zh": [
   "shú, chín",
   "shu2, chín"
  ],
  "feedback_by_answer": {
   "shú, chín": {
    "status": "correct",
    "message": "熟 shú là chín trong ngữ cảnh nấu ăn, khác 熟悉 (quen thuộc). Trả lời cả âm và nghĩa."
   },
   "shú, quen thuộc": {
    "status": "incorrect",
    "message": "熟 trong 饭煮熟 là chín, không phải quen thuộc."
   }
  }
 },
 "v11_probe_16": {
  "prompt_zh": "Điền: 新设备可以___能耗。",
  "accepted_zh": [
   "降低",
   "减少"
  ],
  "feedback_by_answer": {
   "减少": {
    "status": "variant",
    "message": "减少能耗 cũng có thể dùng; không chấm sai tuyệt đối nếu đề không hạn chế lựa chọn."
   },
   "提高": {
    "status": "review",
    "message": "Tăng tiêu hao năng lượng ngược mục tiêu câu. tuy nhiên câu “新设备可以提高能耗” có thể đúng trong tình huống bất lợi, đề không khóa ngữ cảnh nên không gọi sai ngữ pháp."
   }
  }
 },
 "v11_probe_17": {
  "prompt_zh": "Dịch: Cá hôm nay rất tươi.",
  "accepted_zh": [
   "今天的鱼很新鲜。"
  ],
  "feedback_by_answer": {
   "今天的鱼很新鲜。": {
    "status": "variant",
    "message": "Câu tự nhiên, dùng 新鲜 thay 鲜; nếu mục tiêu là chữ 鲜 cần ghi riêng."
   }
  }
 },
 "v11_probe_18": {
  "prompt_zh": "Dịch: Tôi không chịu nổi tiếng máy cả đêm.",
  "accepted_zh": [
   "我受不了机器整夜发出的噪音。",
   "我受不了机器整夜的噪音。",
   "我受不了机器整夜的噪声。"
  ],
  "feedback_by_answer": {
   "我受不了机器整夜发出的噪音。": {
    "status": "correct",
    "message": "受不了 + sự vật/hiện tượng."
   },
   "我受不了机器整夜的噪声。": {
    "status": "variant",
    "message": "噪声/噪音 đều tiếng ồn. giữ 受不了."
   }
  }
 },
 "v11_probe_19": {
  "prompt_zh": "Điền: 我不常喝咖啡，___喝一杯。",
  "accepted_zh": [
   "偶尔",
   "有时候"
  ],
  "feedback_by_answer": {
   "偶尔": {
    "status": "correct",
    "message": "Phân biệt thói quen hiếm và 向来/从来."
   },
   "有时候": {
    "status": "variant",
    "message": "有时候 phù hợp với câu này. 偶尔 nhấn mạnh tần suất thấp hơn."
   }
  }
 },
 "v11_probe_20": {
  "prompt_zh": "Dịch: Trời càng lạnh bọn tôi thường càng đến sớm.",
  "accepted_zh": [
   "天越冷，我们往往来得越早。",
   "天气越冷，我们往往到得越早。",
   "天气越冷，我们往往就来得越早。"
  ],
  "feedback_by_answer": {
   "天越冷，我们往往来得越早。": {
    "status": "correct",
    "message": "往往 thường là xu hướng khi có điều kiện."
   },
   "天气越冷，我们往往就来得越早。": {
    "status": "variant",
    "message": "就 nhấn mạnh kết quả, giữ xu hướng 往往 và 越…越…."
   }
  }
 },
 "v11_probe_21": {
  "prompt_zh": "Dịch: Hãy xem tình trạng của đơn hàng sáng nay.",
  "accepted_zh": [
   "请查看一下今天上午的订单状态。",
   "请查看今天上午的订单状态。",
   "请查看今早的订单状态。",
   "请看一下今天上午的订单状态。"
  ],
  "feedback_by_answer": {
   "请查看一下今天上午的订单状态。": {
    "status": "correct",
    "message": "查看 để xem/kiểm tra thông tin sẵn có."
   },
   "请查看今早的订单状态。": {
    "status": "variant",
    "message": "今早 nghĩa là 今天上午 trong ngữ cảnh buổi sáng hôm nay."
   }
  }
 },
 "v11_probe_22": {
  "prompt_zh": "Dịch: Cuộc họp này do phòng nhân sự sắp xếp.",
  "accepted_zh": [
   "这次会议由人事部安排。",
   "这次会议是由人事部安排的。",
   "这次会议是由人事部来安排的。"
  ],
  "feedback_by_answer": {
   "这次会议是由人事部安排的。": {
    "status": "variant",
    "message": "是…的 hợp lệ; tự chấm khó biết."
   },
   "这次会议是由人事部来安排的。": {
    "status": "variant",
    "message": "来安排 làm rõ bên chịu trách nhiệm, không đổi nghĩa."
   }
  }
 },
 "v11_probe_23": {
  "prompt_zh": "Dịch: Anh ấy rất bận, thế mà vẫn đến giúp tôi.",
  "accepted_zh": [
   "他很忙，却还是来帮我了。",
   "他很忙，却仍然来帮我。",
   "他很忙，却还来帮我。"
  ],
  "feedback_by_answer": {
   "他很忙，却还是来帮我了。": {
    "status": "correct",
    "message": "却 đặt sau chủ ngữ/đầu vị ngữ."
   },
   "他很忙，却还来帮我。": {
    "status": "variant",
    "message": "却还 nghĩa là thế mà vẫn, 来帮我 tự nhiên."
   }
  }
 },
 "v11_probe_24": {
  "prompt_zh": "Điền: 通知说，大楼___停电两小时。",
  "accepted_zh": [
   "将要",
   "即将",
   "将"
  ],
  "feedback_by_answer": {
   "将要": {
    "status": "correct",
    "message": "Thông tin sắp xảy ra; 将要/即将 đều phù hợp."
   }
  }
 },
 "v11_probe_25": {
  "prompt_zh": "Viết pinyin của 数 trong câu 你帮我数一数这些零件。",
  "accepted_zh": [
   "shǔ",
   "shu3"
  ],
  "feedback_by_answer": {
   "shù": {
    "status": "incorrect",
    "message": "Động từ đếm đọc shǔ, danh từ số đọc shù."
   },
   "shu4": {
    "status": "incorrect",
    "message": "数一数 động từ đọc shǔ. biến thể số của lỗi shù đã phát hiện."
   }
  }
 },
 "v11_probe_26": {
  "prompt_zh": "Viết pinyin của 弹 trong câu 妹妹正在弹钢琴。",
  "accepted_zh": [
   "tán",
   "tan2"
  ],
  "feedback_by_answer": {
   "tán": {
    "status": "correct",
    "message": "弹钢琴 đọc tán; 弹药 dàn."
   },
   "dan4": {
    "status": "incorrect",
    "message": "弹钢琴 động từ đọc tán."
   }
  }
 },
 "v11_probe_27": {
  "prompt_zh": "Dịch: Chúng tôi sắp trễ, không kịp ăn sáng.",
  "accepted_zh": [
   "我们快迟到了，来不及吃早饭。",
   "我们快迟到了，来不及吃早餐。",
   "我们快要迟到了，来不及吃早餐了。"
  ],
  "feedback_by_answer": {
   "我们快迟到了，来不及吃早饭。": {
    "status": "correct",
    "message": "来不及 + động từ chỉ không còn đủ thời gian làm việc đó; 吃早饭 là ăn sáng."
   },
   "我们快要迟到了，来不及吃早餐了。": {
    "status": "variant",
    "message": "快要 và 了 cuối câu tự nhiên."
   }
  }
 },
 "v11_probe_28": {
  "prompt_zh": "Dịch: Hãy quét mã rồi thanh toán.",
  "accepted_zh": [
   "请扫码付款。",
   "请扫码支付。",
   "请扫描二维码付款。",
   "请先扫码，再付款。"
  ],
  "feedback_by_answer": {
   "请扫码付款。": {
    "status": "correct",
    "message": "扫码付款 = quét mã để trả tiền, có thể thay 付款 bằng 支付 nếu vẫn chỉ thanh toán."
   },
   "请扫描二维码付款。": {
    "status": "variant",
    "message": "扫描二维码 nghĩa là quét mã QR. trong bối cảnh thanh toán hợp nghĩa."
   }
  }
 },
 "v11_probe_29": {
  "prompt_zh": "Dịch: Vì cửa hàng đóng rồi nên tôi đành về nhà.",
  "accepted_zh": [
   "商店关门了，我只好回家。",
   "因为商店关门了，我只好回家。",
   "商店已经关门了，所以我只好回家。"
  ],
  "feedback_by_answer": {
   "商店关门了，我只好回家。": {
    "status": "correct",
    "message": "Chấp nhận phương án còn lại."
   },
   "商店已经关门了，所以我只好回家。": {
    "status": "variant",
    "message": "所以 làm rõ kết quả, giữ 只好."
   }
  }
 },
 "v11_probe_30": {
  "prompt_zh": "Điền: 米饭还___一点儿。",
  "accepted_zh": [
   "剩",
   "剩下"
  ],
  "feedback_by_answer": {
   "剩": {
    "status": "correct",
    "message": "剩 + số lượng còn lại."
   },
   "剩下": {
    "status": "variant",
    "message": "米饭还剩下一点儿 tự nhiên."
   }
  }
 },
 "v11_probe_31": {
  "prompt_zh": "Viết pinyin và nghĩa tiếng Việt của 生 trong câu 鸡蛋还是生的，不能吃。",
  "accepted_zh": [
   "shēng, sống/chưa chín",
   "shēng, chưa chín",
   "shēng, sống",
   "sheng1, sống/chưa chín",
   "sheng1, chưa chín"
  ],
  "feedback_by_answer": {
   "shēng, sống/chưa chín": {
    "status": "correct",
    "message": "Phải phân biệt các mục cùng chữ."
   },
   "sheng1, chưa chín": {
    "status": "variant",
    "message": "Viết thanh điệu bằng số và nêu nghĩa chưa chín. không nhất thiết nhập hai đồng nghĩa."
   }
  }
 },
 "v11_probe_32": {
  "prompt_zh": "Viết pinyin của 假 trong câu 这张票是假的。",
  "accepted_zh": [
   "jiǎ",
   "jia3"
  ],
  "feedback_by_answer": {
   "jià": {
    "status": "incorrect",
    "message": "Giả đối lập 真; nghỉ trong 放假 đọc jià."
   },
   "jia4": {
    "status": "incorrect",
    "message": "假的 nghĩa là giả, jiǎ. biến thể số của lỗi jià."
   }
  }
 },
 "v11_probe_33": {
  "prompt_zh": "Viết pinyin và nghĩa tiếng Việt của 省 trong câu 他刚从南方的一个省搬到这里。",
  "accepted_zh": [
   "shěng, tỉnh",
   "sheng3, tỉnh"
  ],
  "feedback_by_answer": {
   "shěng, tỉnh": {
    "status": "correct",
    "message": "Đúng nghĩa chính của mục. Cùng chữ 省钱 = tiết kiệm; 反省 = xǐng."
   },
   "sheng3, tiết kiệm": {
    "status": "incorrect",
    "message": "一个省: tỉnh, không phải tiết kiệm."
   }
  }
 },
 "v11_probe_34": {
  "prompt_zh": "Dịch: Máy in cứ bị hỏng hoài.",
  "accepted_zh": [
   "打印机老是坏。",
   "打印机老是出故障。",
   "打印机总是坏。"
  ],
  "feedback_by_answer": {
   "打印机老是坏。": {
    "status": "correct",
    "message": "老是 thiên khẩu ngữ, thường hàm ý phiền."
   },
   "打印机总是坏。": {
    "status": "variant",
    "message": "总是坏 nghĩa là cứ hỏng. không sắc thái khó chịu mạnh như 老是 nhưng đề không khóa mục tiêu."
   }
  }
 },
 "v11_probe_35": {
  "prompt_zh": "Dịch: Tiếng ồn gây ra nhiều phàn nàn.",
  "accepted_zh": [
   "噪音引起了许多投诉。",
   "噪音引起了不少人的抱怨。"
  ],
  "feedback_by_answer": {
   "噪音引起了很多人的不满。": {
    "status": "review",
    "message": "不满 là bất mãn, chưa xác nhận đã phàn nàn; 投诉 thể hiện khiếu nại/phàn nàn cụ thể, đề cần chỉ định sắc thái."
   },
   "噪音引起了不少人的抱怨。": {
    "status": "variant",
    "message": "抱怨 thiên về lời phàn nàn, còn 投诉 thường là khiếu nại chính thức."
   }
  }
 },
 "v11_probe_36": {
  "prompt_zh": "Dịch: Tôi muốn giảm thời gian xem điện thoại.",
  "accepted_zh": [
   "我想减少看手机的时间。",
   "我想减少使用手机的时间。"
  ],
  "feedback_by_answer": {
   "我想降低看手机的时间。": {
    "status": "incorrect",
    "message": "时间 là lượng; giảm thời gian dùng 减少; đúng trọng tâm v1.0."
   },
   "我想降低使用手机的时间。": {
    "status": "incorrect",
    "message": "Theo mục tiêu collocation giảm lượng thời gian dùng 减少. 降低 đi với mức/tần suất."
   }
  }
 },
 "v11_probe_37": {
  "prompt_zh": "Dịch: Ngay cả người mới cũng biết cách làm.",
  "accepted_zh": [
   "连新来的同事也知道怎么做。",
   "连新员工都知道怎么做。",
   "连刚来的同事都知道怎么做。"
  ],
  "feedback_by_answer": {
   "连新来的同事也知道怎么做。": {
    "status": "correct",
    "message": "连…也… phạm vi bao hàm bất ngờ."
   },
   "连刚来的同事都知道怎么做。": {
    "status": "variant",
    "message": "刚来的同事 nghĩa là người mới. 连…都… hợp lệ."
   }
  }
 },
 "v11_probe_38": {
  "prompt_zh": "Dịch: Đã muộn, đành đổi lịch họp sang ngày mai.",
  "accepted_zh": [
   "太晚了，我们只好把会议改到明天。",
   "太晚了，我们不得不把会议改到明天。",
   "太晚了，我们只能把会议改到明天。"
  ],
  "feedback_by_answer": {
   "太晚了，我们不得不把会议改到明天。": {
    "status": "variant",
    "message": "不得不 cũng hợp nghĩa bắt buộc; bài kiểm tra mục tiêu 只好 phải yêu cầu rõ."
   },
   "太晚了，我们只能把会议改到明天。": {
    "status": "variant",
    "message": "只能 trong tình huống bắt buộc đúng ý đành. nếu khóa 只好 thì nêu."
   }
  }
 },
 "v11_probe_39": {
  "prompt_zh": "Dù máy hỏng, chúng tôi vẫn sẽ giao đúng hạn.",
  "accepted_zh": [
   "即使机器坏了，我们也会按时交货。",
   "即使设备坏了，我们也会按时交货。",
   "即使机器坏了，我们仍然会按时交货。"
  ],
  "feedback_by_answer": {
   "即使机器坏了，我们但是会按时交货。": {
    "status": "incorrect",
    "message": "即使 không ghép 但是 thay 也 một cách máy móc."
   },
   "即使机器坏了，我们仍然会按时交货。": {
    "status": "variant",
    "message": "即使 kết hợp 仍然 tự nhiên, vẫn giao đúng hạn. nếu bài kiểm cặp 即使…也… cần nêu."
   }
  }
 },
 "v11_probe_40": {
  "prompt_zh": "Tôi chưa bao giờ đến muộn cuộc họp.",
  "accepted_zh": [
   "我开会从来没迟到过。",
   "我开会从来没有迟到过。",
   "开会我从来没迟到过。",
   "开会的时候我从来没有迟到过。"
  ],
  "feedback_by_answer": {
   "我开会从来没有迟到过。": {
    "status": "variant",
    "message": "没有 và 没 đều hợp lệ."
   },
   "开会的时候我从来没有迟到过。": {
    "status": "variant",
    "message": "Từ chỉ phạm vi 从来 và 没有...过 đúng nghĩa chưa từng trễ họp."
   }
  }
 },
 "v11_probe_41": {
  "prompt_zh": "Xin điều chỉnh nhiệt độ cao lên một chút.",
  "accepted_zh": [
   "请把温度稍微调高一点儿。",
   "请稍微把温度调高一点儿。",
   "请把温度调高一点。",
   "请把温度调高一点儿。"
  ],
  "feedback_by_answer": {
   "请把温度稍微调高一点儿。": {
    "status": "correct",
    "message": "稍微 trước động tác; 一点儿 bổ mức."
   },
   "请把温度调高一点。": {
    "status": "variant",
    "message": "一点 đã mang mức một chút, không bắt buộc 稍微 nếu không khóa trọng tâm."
   }
  }
 },
 "v11_probe_42": {
  "prompt_zh": "Vì kiểm tra sai, hãy kiểm tra lại dữ liệu từ đầu.",
  "accepted_zh": [
   "检查错了，请重新核对数据。",
   "检查错了，请从头再核对一下数据。"
  ],
  "feedback_by_answer": {
   "检查错了，请再次核对数据。": {
    "status": "review",
    "message": "再次 chỉ lại một lần; 重新 bắt đầu lại, hợp yêu cầu."
   },
   "检查错了，请从头再核对一下数据。": {
    "status": "variant",
    "message": "从头再核对 nghĩa là kiểm lại từ đầu. giữ điều kiện 检查错了."
   }
  }
 },
 "v11_probe_43": {
  "prompt_zh": "Tài liệu chưa đầy đủ, vì vậy tôi chưa gửi.",
  "accepted_zh": [
   "材料还不齐全，因此我还没发。",
   "材料还不齐全，所以我还没发。",
   "由于材料还不齐全，我还没发。"
  ],
  "feedback_by_answer": {
   "材料还不齐全，由于我还没发。": {
    "status": "incorrect",
    "message": "由于 dẫn nguyên nhân,  因此 dẫn kết quả."
   },
   "由于材料还不齐全，我还没发。": {
    "status": "variant",
    "message": "由于 dẫn nguyên nhân khi đặt đầu câu. đúng ý."
   },
   "材料还不齐全，因为我还没发。": {
    "status": "incorrect",
    "message": "Đảo quan hệ nhân quả so với đề. Câu tự thân có thể ngữ pháp nhưng không dịch đúng."
   }
  }
 },
 "v11_probe_44": {
  "prompt_zh": "Nhiều kiện hàng thế này, một người bê không nổi.",
  "accepted_zh": [
   "这么多箱货，一个人搬不了。",
   "这么多箱货，一个人搬不动。"
  ],
  "feedback_by_answer": {
   "这么多箱货，一个人搬不动。": {
    "status": "variant",
    "message": "搬不动 tự nhiên và chính xác; kiểm tra riêng mục tiêu 不了."
   },
   "这么多箱货，一个人搬不过来。": {
    "status": "review",
    "message": "搬不过来 có thể nói không chuyển hết/không đủ sức xử lý khối lượng, nhưng không nhất thiết nặng. cần phân ngữ cảnh."
   }
  }
 },
 "v11_probe_45": {
  "prompt_zh": "Tôi đã vứt hết những nhãn cũ đó rồi.",
  "accepted_zh": [
   "我把那些旧标签都扔了。",
   "我已经把那些旧标签全部扔掉了。",
   "那些旧标签我已经全扔了。"
  ],
  "feedback_by_answer": {
   "我把那些旧标签都扔了。": {
    "status": "correct",
    "message": "Đối tượng xác định, 都 sau tân ngữ."
   },
   "那些旧标签我已经全扔了。": {
    "status": "variant",
    "message": "Có thể đưa những chiếc nhãn lên đầu câu. Để luyện 把, hãy thử thêm cách trong đáp án."
   }
  }
 },
 "v11_probe_46": {
  "prompt_zh": "Nếu máy chạy bình thường thì bắt đầu sản xuất; nếu không tiếp tục kiểm tra.",
  "accepted_zh": [
   "要是机器运转正常，我们就开始生产，否则继续检查。",
   "要是机器运转正常，我们就开始生产，否则就继续检查。",
   "如果机器运转正常，我们就开始生产；不然就继续检查。"
  ],
  "feedback_by_answer": {
   "要是机器运转正常，我们就开始生产，否则就继续检查。": {
    "status": "variant",
    "message": "Thêm 就 ở vế，否则 không làm sai nghĩa."
   },
   "如果机器运转正常，我们就开始生产；不然就继续检查。": {
    "status": "variant",
    "message": "如果…就…；不然… tương đương điều kiện và nếu không."
   }
  }
 }
}
const writingDrills=(HS.v11?.drills?.length?HS.v11.drills:HS.v10.drills).map(d=>writingRubric[d.id]?{...d,...writingRubric[d.id]}:d)
const activeDrills=()=>writingDrills
// Small, fully anchored patterns. All slots are closed. A non-match remains for review.
const frames={
 '01':/^(?:班长|组长)(?:安排我(?:去|来)?|让我负责|让我去)检查这批(?:货|产品)$/u,
 '03':/^(?:我(?:来)?负责(?:检查|核对)数量|(?:检查|核对)数量(?:的工作)?由我(?:来)?负责)$/u,
 '04':/^(?:昨天我|我昨天)(?:向|跟|和|给)他打了(?:个|一个|声|一声)招呼$/u,
 '08':/^她(?:(?:不仅|不但|不光)会开车(?:而且还|而且也|而且|还|也)会修车|除了会开车(?:以外|之外|外)?(?:也|还)会修车)$/u,
 '10':/^(?:她去年|去年她)(?:从大学|大学)毕业了?$/u,
 '11':/^(?:(?:下班后|下班以后|下了班|下班之后)我|我(?:下班后|下班以后|下了班|下班之后))(?:常|常常|经常)(?:去)?健身$/u,
 '12':/^(?:医生|大夫)给(?:小?宝宝|婴儿|小婴儿|孩子)打了一针$/u,
 '14':/^(?:我(?:需要|得|要)在?出国(?:之?前|以前)|(?:在?出国(?:之?前|以前)我|我在?出国(?:之?前|以前))(?:需要|得|要))申请签证$/u,
 '21':/^(?:请|麻烦你)(?:查看(?:一下)?|查一下|看看|看一看)(?:今天上午|今天早上|今早)的订单状态$/u,
 '27':/^我们(?:快要|就要|快)迟到了(?:没时间|来不及)吃(?:早饭|早餐)了?$/u,
 '28':/^(?:请|麻烦你)(?:先)?(?:扫码|扫一下码|扫描二维码)(?:然后再|再|然后|后再|后)付款$/u,
 '41':/^(?:请|请你|麻烦|麻烦你)把温度(?:稍微)?(?:调高|往上调)一点儿?$/u
}
function frameMatch(d,v){
 const re=frames[d.id.slice(-2)]
 return re&&re.test(v)
}

// Closed, explicitly authored accepted forms. Never infer unseen free text is wrong.
const normalizeDrill=s=>String(s||'').normalize('NFKC').toLowerCase().replace(/[\s，,。.!！?？；;：:、]/gu,'').trim()
// The same guard controls evaluation and opening either key; punctuation-only or whitespace-only is not an attempt.
const hasAnswerContent=s=>/[\p{L}\p{N}]/u.test(normalizeDrill(s))
function clearDrillFeedback(){
 const feedback=$('#drillFeedback');if(feedback)feedback.textContent='';
 // Do not re-render the textarea: preserve focus, selection and IME composition.
 document.querySelectorAll('[data-action="drill-choice"].primary').forEach(b=>{b.classList?.remove('primary');b.classList?.add('outline')})
}
function clearRewriteFeedback(){
 const feedback=$('#contextRewriteFeedback');if(feedback)feedback.textContent='';
 const button=$('[data-action="contextreveal"][data-v="rewrite"]');if(button)button.textContent='Xem đáp án'
}
// BEGIN v15 pinyin rubric
// Bounded evaluator only for eight existing contextual pinyin probes. It does not
// generalize free-form sentences, infer missing tones, or invent gloss synonyms.
function contextualPinyinFeedback(d,input){
 if(!/^v11_probe_(06|07|15|25|26|31|32|33)$/.test(d.id))return null
 const forms=(d.accepted_zh||[]).map(s=>String(s).normalize('NFKC').toLowerCase().trim().split(/\s*[,，]\s*/u));
 const marked=String(d.answer_zh).normalize('NFKC').toLowerCase().split(/\s*[,，]\s*/u)[0];
 const numbered=forms.map(a=>a[0]).find(s=>/^[a-z]+[1-5]$/.test(s));if(!numbered)return null
 const expectedBase=numbered.slice(0,-1),expectedTone=Number(numbered.at(-1));const raw=String(input||'').normalize('NFKC').toLowerCase().trim();
 const m=raw.match(/^([\p{Script=Latin}\p{M}]+[0-5]?)(?:[\s,，:：\-–—]+(.+))?$/u);if(!m)return null
 const word=m[1],gloss=m[2]||'',num=word.match(/[0-5]$/u),chars=word.replace(/[0-5]$/u,'').normalize('NFD');
 const tones={'\u0304':1,'\u0301':2,'\u030c':3,'\u0300':4};let base='',tone=0,last='';
 for(const c of chars){if(/^[a-z]$/u.test(c)){base+=c;last=c}else if(tones[c]&&/^[aeiou]$/.test(last)&&!tone){tone=tones[c];last=''}else return null}
 if(num){if(tone)return null;tone=Number(num[0]);if(tone===0)tone=5}
 const explain=d.reason_vi||'';
 if(!tone)return {status:'review',message:'Thiếu thanh điệu. Hãy nhập dấu thanh hoặc số 1–4 theo ngữ cảnh. '+explain}
 if(base!==expectedBase||tone!==expectedTone)return {status:'incorrect',message:'Âm hoặc thanh điệu chưa đúng trong câu này. '+explain}
 if(word!==marked&&word!==numbered)return {status:'review',message:'Hãy kiểm tra vị trí dấu thanh, hoặc nhập pinyin kèm số. '+explain}
 const normalizeGloss=s=>String(s).normalize('NFKC').toLowerCase().replace(/\s+/gu,'').trim();
 const meanings=forms.filter(a=>a.length>1).map(a=>normalizeGloss(a.slice(1).join(',')));
 if(meanings.length){if(!gloss)return {status:'review',message:'Âm đọc đúng; còn thiếu nghĩa tiếng Việt trong câu này. '+explain};if(!meanings.includes(normalizeGloss(gloss)))return {status:'review',message:'Âm đọc đúng; hãy đối chiếu nghĩa tiếng Việt theo câu này. '+explain}}
 else if(gloss)return {status:'review',message:'Đề chỉ yêu cầu pinyin. Hãy nhập riêng âm đọc. '+explain}
 return {status:'variant',message:'Âm và yêu cầu của đề khớp. '+explain}
}
// END v15 pinyin rubric
// BEGIN v15 closed translation variants
const additionalWritingVariants={"v11_probe_01":["这批货，班长安排我负责检查。"],"v11_probe_03":["检查数量是我的工作。"],"v11_probe_04":["我昨天跟他打了招呼。"],"v11_probe_05":["末班车走了，我只能走回家。"],"v11_probe_09":["那门课，我已经报了名。"],"v11_probe_10":["她是去年从大学毕业的。"],"v11_probe_11":["我往往在下班以后健身。"],"v11_probe_12":["医生给宝宝注射了一针。"],"v11_probe_14":["我必须在出国之前申请签证。"],"v11_probe_17":["今天的鱼特别新鲜。"],"v11_probe_18":["机器发出的噪音持续了一整夜，我实在受不了。"],"v11_probe_20":["天气越冷，我们通常来得越早。"],"v11_probe_21":["麻烦查一查今天上午的订单状态。"],"v11_probe_22":["人事部负责安排这次会议。"],"v11_probe_23":["他很忙，可是还是来帮我了。"],"v11_probe_27":["我们要迟到了，没时间吃早饭了。"],"v11_probe_28":["请扫完码再付款。"],"v11_probe_29":["由于商店已经关门，我只能回家。"],"v11_probe_34":["打印机一直出故障。"],"v11_probe_35":["很多人的抱怨是噪音引起的。"],"v11_probe_36":["我想少花点时间看手机。"],"v11_probe_37":["就连新来的同事也知道该怎么做。"],"v11_probe_38":["因为时间太晚，我们只好把会议改在明天举行。"],"v11_probe_39":["就算机器坏了，我们还是会按时交货。"],"v11_probe_40":["我从未在开会时迟到过。"],"v11_probe_41":["请稍微提高一下温度。"],"v11_probe_42":["因为刚才检查有误，请从头核对数据。"],"v11_probe_43":["由于材料还不完整，我还没有发出去。"],"v11_probe_44":["这么多箱货，一个人是搬不动的。"],"v11_probe_45":["那些旧标签我全都扔掉了。"],"v11_probe_46":["如果机器正常运转，我们就开始生产；否则继续检查。"]};
function explicitTranslationVariant(d,input,normalize){const known=additionalWritingVariants[d.id];if(!known||!known.some(s=>normalize(s)===normalize(input)))return null;return {status:'variant',message:'Cách diễn đạt tương đương về nghĩa. Hãy so sánh cấu trúc mục tiêu trong mẫu. '+(d.reason_vi||'')}}
// END v15 closed translation variants
function evaluateDrill(d,input){
 const normalized=normalizeDrill(input),answers=d.accepted_zh||[d.answer_zh]
 if(!hasAnswerContent(input))return {status:'empty',message:'Hãy thử trả lời trước.'}
 const specific=Object.entries(d.feedback_by_answer||{}).find(([a])=>normalizeDrill(a)===normalized)?.[1]
 if(specific)return {...specific}
 if(answers.some(a=>normalizeDrill(a)===normalized))return {status:normalizeDrill(answers[0])===normalized?'correct':'variant',message:d.reason_vi}
 const explicit=explicitTranslationVariant(d,input,normalizeDrill);if(explicit)return explicit
 const phonetic=contextualPinyinFeedback(d,input);if(phonetic)return phonetic
 if(d.kind==='audit_probe'&&frameMatch(d,normalized))return {status:'variant',message:'Cách diễn đạt này phù hợp với đề bài. Hãy thử thêm cấu trúc trong mẫu.'}
 return {status:'review',message:'Chưa có câu này trong danh sách đối chiếu. Có thể đúng theo ngữ cảnh khác; không tự kết luận sai. '+d.reason_vi}
}
function selectDrill(index){const size=activeDrills().length;drillIndex=(index+size)%size;drillChoice=null;drillDraft='';drillReveal=false;drillOptions=false;sessionDrill=true}
function drillPanel(){
 const d=activeDrills()[drillIndex];if(!d)return '<p>Chưa có bài tập.</p>'
 const evaluated=evaluateDrill(d,drillChoice||drillDraft),labels={correct:'Khớp đáp án',variant:'Đáp án tương đương được chấp nhận',incorrect:'Cần sửa theo mục tiêu',review:'Cần đối chiếu thêm (không tự chấm sai)',empty:'Hãy thử trả lời trước'}
 const accepted=d.accepted_zh||[d.answer_zh],options=d.options||[]
 return '<section class="panel stack"><div class="between"><h2>Phân biệt & điền khuyết</h2>'+btn('drill-close','Về thẻ','outline')+'</div><div class="row wraprow">'+btn('drill-original','Bài phân biệt','outline')+btn('drill-audit','46 câu ngữ cảnh mới','outline')+'</div><p>'+zh(escapeHTML(d.prompt_zh),'sentence')+'</p><small>Hãy tự trả lời, không hiện đáp án trước. Nhập chữ Hán hoặc pinyin theo đề.</small><label>Trả lời <textarea id="drillDraft" rows="2" autocomplete="off" aria-label="Điền từ khuyết">'+escapeHTML(drillDraft)+'</textarea></label>'+(options.length?btn('drill-options',drillOptions?'Ẩn lựa chọn':'Cần gợi ý: mở lựa chọn','outline')+(drillOptions?'<div class="row wraprow">'+options.map(x=>btn('drill-choice',zh(escapeHTML(x)),drillChoice===x?'primary':'outline',x)).join('')+'</div>':''):'')+
 btn('drill-reveal','Đối chiếu đáp án','primary')+'<div id="drillFeedback" aria-live="polite">'+(drillReveal&&evaluated.status!=='empty'?'<p class="'+(['correct','variant'].includes(evaluated.status)?'good':'warn')+'">'+escapeHTML(labels[evaluated.status]||labels.review)+'</p><p>'+escapeHTML(evaluated.message||d.reason_vi)+'</p><p>Đáp án tham khảo: '+accepted.map(a=>zh(escapeHTML(a))).join(' / ')+'</p>':'')+'</div>'+
 '<div class="between"><small>'+String(drillIndex+1)+' / '+activeDrills().length+'</small>'+btn('drill-next','Câu khác','outline')+'</div></section>'
}
// v1.1 grammar micro practice: independent, user self-graded progress.
const microGrammarStorageKey='hanzi-lab:micro-grammar:v1'
let microMode='production',microRated=false,microStorageFailure=false,microStorageReadError=false
const grammarUnits=id=>HS.v12?.grammar_units?.[id]||HS.v11?.grammar_units?.[id]||HS.v10?.grammar_units?.[id]||[]
const grammarFocuses=id=>grammarUnits(id).flatMap(u=>u.drills.map(d=>({...d,unit_id:u.unit_id,unit_title:u.title})))
const grammarFocusKey=(id,d)=>id+':'+d.unit_id+':'+d.focus_id
const microKnownKeys=()=>new Set(Object.keys({...HS.v11?.grammar_units,...HS.v12?.grammar_units}).flatMap(id=>grammarFocuses(id).map(d=>grammarFocusKey(id,d))))
const microBlank=()=>({version:1,records:{}})
function parseMicroGrammar(raw){
 const data=JSON.parse(raw)
 if(!data||typeof data!=='object'||Array.isArray(data)||data.version!==1||!data.records||typeof data.records!=='object'||Array.isArray(data.records))throw Error('Hồ sơ nhóm nhỏ không hợp lệ')
 const keys=microKnownKeys(),clean=microBlank()
 for(const [key,record] of Object.entries(data.records)){
  if(!keys.has(key)||!record||typeof record!=='object'||Array.isArray(record))throw Error('Nhóm nhỏ không tồn tại ở bản này')
  const out={}
  for(const [m,r] of Object.entries(record)){
   if(!['listening','production'].includes(m)||!r||typeof r!=='object'||Array.isArray(r))throw Error('Kỹ năng không hợp lệ')
   const fields=['attempts','pass','hint','fail']
   if(fields.some(f=>!Number.isSafeInteger(r[f])||r[f]<0)||r.attempts<=0||r.pass+r.hint+r.fail!==r.attempts||!['pass','hint','fail'].includes(r.last_grade)||!r[r.last_grade]||!Number.isSafeInteger(r.last_at)||r.last_at<=0)throw Error('Kết quả nhóm nhỏ không hợp lệ')
   out[m]={attempts:r.attempts,pass:r.pass,hint:r.hint,fail:r.fail,last_grade:r.last_grade,last_at:r.last_at}
  }
  clean.records[key]=out
 }
 return clean
}
let microProgress=microBlank()
try{
 const raw=localStorage.getItem(microGrammarStorageKey)
 if(raw!==null&&raw!==undefined)microProgress=parseMicroGrammar(raw)
}catch{microStorageReadError=true}
function persistMicroGrammar(next=microProgress){
 if(microStorageReadError)return false
 try{localStorage.setItem(microGrammarStorageKey,JSON.stringify(next));microStorageFailure=false;return true}catch{microStorageFailure=true;return false}
}
function saveMicroGrade(id,d,mode,result){
 if(!d||!['listening','production'].includes(mode)||!['fail','hint','pass'].includes(result))return false
 const key=grammarFocusKey(id,d)
 if(!microKnownKeys().has(key))return false
 const r=(microProgress.records[key]??={})[mode]??={attempts:0,pass:0,hint:0,fail:0}
 if(!Number.isSafeInteger(r.attempts+1))return false
 r.attempts++;r[result]++;r.last_grade=result;r.last_at=Date.now()
 return persistMicroGrammar()
}
function parentGrammarDrill(id,mode,afterGrade=false){
 const ds=grammarFocuses(id)
 if(!ds.length||!['listening','production'].includes(mode))return null
 const count=state.records?.[id]?.[mode]?.attempts
 const n=Math.max(0,(Number.isSafeInteger(count)?count:0)-(afterGrade?1:0))
 // Rotate by actual grade count; viewing/reopening a prompt cannot skip focus or record a grade.
 const i=n%ds.length
 return {...ds[i],position:i+1,total:ds.length}
}
function recordMicroFromParent(id,mode,result){
 // Caller invokes only AFTER Engine.apply has succeeded, on an actual parent answer.
 const d=parentGrammarDrill(id,mode,true)
 if(!d)return false
 return saveMicroGrade(id,d,mode,result)
}
function resetMicroPractice(){grammarDraft='';grammarReveal=false;microRated=false}
function selectedMicro(w){
 const units=grammarUnits(w.id),u=units[Math.max(0,Math.min(grammarUnit,units.length-1))]
 if(!u)return null
 const d=u.drills[Math.max(0,Math.min(grammarDrill,u.drills.length-1))]
 return {u,d:{...d,unit_id:u.unit_id,unit_title:u.title}}
}
function microSkill(id,d,mode){return microProgress.records[grammarFocusKey(id,d)]?.[mode]}
const microGradeLabel=g=>({pass:'Tự báo đúng',hint:'Cần gợi ý',fail:'Chưa đúng'}[g]||'Chưa thử')
function microGroupStatus(id,u,mode){
 const total=u.drills.length;let tried=0,pass=0
 for(const d of u.drills){
  const r=microSkill(id,{...d,unit_id:u.unit_id},mode)
  if(r?.attempts){tried++;if(r.last_grade==='pass')pass++}
 }
 return {total,tried,pass}
}
function microGroupText(id,u){
 return ['listening','production'].map(m=>{const s=microGroupStatus(id,u,m);return (m==='listening'?'Nghe':'Dịch')+' '+s.tried+'/'+s.total+' đã thử · '+s.pass+' tự báo đúng lần gần nhất'}).join(' | ')
}
function exportMicroGrammar(){
 let raw=JSON.stringify(microProgress,null,2)
 if(microStorageReadError){try{raw=localStorage.getItem(microGrammarStorageKey)??raw}catch{}}
 const a=document.createElement('a'),url=URL.createObjectURL(new Blob([raw],{type:'application/json'}))
 a.download=microStorageReadError?'hanzi_micro_grammar_original.json':'hanzi_micro_grammar.json';a.href=url;document.body.append(a);a.click();a.remove()
 setTimeout(()=>URL.revokeObjectURL(url),3500)
}
async function importMicroGrammar(file){
 if(!file)return
 try{
  if(file.size>2*1024*1024)throw Error('Tệp quá lớn')
  const parsed=parseMicroGrammar(await file.text())
  if(!confirm('Chỉ thay thế tiến độ nhóm ngữ pháp nhỏ bằng tệp đã chọn. Hồ sơ FSRS bài mẹ không thay đổi. Tiếp tục?'))return
  localStorage.setItem(microGrammarStorageKey,JSON.stringify(parsed))
  microProgress=parsed;microStorageReadError=false;microStorageFailure=false;resetMicroPractice();render();toast('Đã nhập tiến độ nhóm nhỏ; lịch mẹ giữ nguyên.')
 }catch{toast('Không nhập được tiến độ nhóm nhỏ; dữ liệu cũ không bị xóa.')}
}
function microGrammar(w,detailOnly=false){
 const units=grammarUnits(w.id)
 if(!units.length)return ''
 if(detailOnly)return '<div class="section stack"><h3>Từng nhóm nhỏ · ' + units.length + ' nhóm</h3>' + units.map(u=>'<p>'+zh(escapeHTML(u.title))+'<br><small>'+escapeHTML(microGroupText(w.id,u))+'</small></p>').join('')+'<small>Mở Học thẻ này để làm bài nghe/dịch và tự đánh giá từng điểm.</small></div>'
 const {u,d}=selectedMicro(w)
 const listen=microMode==='listening'
 const result=microSkill(w.id,d,microMode)
 const status=(microStorageReadError?'Không đọc được bản lưu nhóm nhỏ, dữ liệu cũ không bị ghi đè. Hãy xuất bản gốc. ':microStorageFailure?'Không lưu được tiến độ nhóm nhỏ. ': '')+(microRated?'Đã ghi kết quả tự đánh giá lượt này.':'')
 const answerHTML=grammarReveal?'<div class="answer"><p>'+zh(escapeHTML(listen?d.listening.text_zh:d.production.reference_zh),'sentence')+'</p><p>'+escapeHTML(listen?d.listening.reference_vi:d.hint_vi)+'</p>'+sound(listen?d.listening.text_zh:d.production.reference_zh,'tiny')+'<small>Đáp án tham khảo, không phải chấm tự động. Câu tương đương có thể đúng nghĩa; chú ý cấu trúc cần luyện.</small></div>':''
 return '<div class="section stack"><h3>Từng nhóm nhỏ · '+u.drills.length+' điểm</h3><div class="stack">'+units.map((x,i)=>'<div>'+btn('grammar-unit',zh(escapeHTML(x.title)),grammarUnit===i?'primary':'outline',i)+'<small>'+escapeHTML(microGroupText(w.id,x))+'</small></div>').join('')+'</div><strong>'+escapeHTML(u.name_vi)+'</strong><p>'+escapeHTML(u.formula)+'</p><p>'+escapeHTML(u.note_vi)+'</p><div class="row wraprow">'+u.drills.map((x,i)=>btn('grammar-drill',zh(escapeHTML(x.focus)),i===grammarDrill?'primary':'outline',i)).join('')+'</div><div class="row wraprow">'+btn('grammar-mode','Nghe',listen?'primary':'outline','listening')+btn('grammar-mode','Dịch Việt – Trung',listen?'outline':'primary','production')+'</div><p class="muted">Tiến độ điểm này · '+escapeHTML(microGradeLabel(result?.last_grade))+' · '+(result?.attempts||0)+' lượt tự đánh giá '+(listen?'nghe':'dịch')+'.</p>'+
 (listen?'<div class="row">'+sound(d.listening.text_zh)+rateSelect()+'</div><p>Nghe trước, tự nói hoặc ghi lại nghĩa tiếng Việt.</p>':'<p>'+escapeHTML(d.production.prompt_vi)+'</p>')+
 '<textarea id="grammarDraft" aria-label="Câu luyện nhóm nhỏ" rows="2" placeholder="'+(listen?'Tự ghi ý tiếng Việt…':'Tự viết tiếng Trung…')+'">'+escapeHTML(grammarDraft)+'</textarea>'+btn('grammar-reveal',grammarReveal?'Ẩn lời giải':'Xem lời giải','outline')+answerHTML+
 (grammarReveal&&!microRated?'<div class="practice">'+btn('grammar-rate','Lại','fail','fail')+btn('grammar-rate','Cần gợi ý','hint','hint')+btn('grammar-rate','Tốt','','pass')+'</div>':'')+(microRated?btn('grammar-repeat','Làm lại câu này','outline'):'')+
 (status?'<small role="status">'+escapeHTML(status)+'</small>':'')+
 '</div>'
}


window.setInterval(tickSession,1000)
$('.tools button').innerHTML=I('Settings')
render()
updateStorageWarning()
globalThis.HanziAppReady=true


async function checkRelease(){
  if(document.visibilityState!=='visible'||location.protocol==='file:')return
  try{
    const res=await fetch('./revision.txt',{cache:'no-store'})
    if(!res.ok)return
    const id=(await res.text()).trim()
    if(/^[a-f0-9]{12}$/.test(id)&&id!==revision&&!$('#release')){
      const notice=document.createElement('div')
      notice.id='release'
      notice.innerHTML='Đã có bản cập nhật '+btn('refresh','Mở bản mới','primary')
      document.body.prepend(notice)
    }
  }catch{}
}
document.addEventListener('visibilitychange', checkRelease)
window.setInterval(checkRelease,180000)
