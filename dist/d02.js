/* Context transfer. The exercise never calls the scheduler or grades speech. */
window.HanziD02=(()=>{
 'use strict'
 const rows=new Map(),byPack=new Map()
 const knownDraftIds=new Set(window.HanziD02DraftIds||(window.HanziSituations||[]).map(r=>r.word_id))
 for(const r of window.HanziSituations||[]){
  if(!r.ai_reviewed||r.native_reviewed||r.qa_indirect||!['PASS','FIXED'].includes(r.status))continue
  rows.set(r.word_id,r)
  if(!byPack.has(r.source_pack_id))byPack.set(r.source_pack_id,[])
  byPack.get(r.source_pack_id).push(r)
 }
 const esc=s=>escapeHTML(String(s)), han=s=>'<span lang="zh-CN" class="zh">'+esc(s)+'</span>'
 const note=s=>esc(s).replace(/[\u3400-\u9fff]+/gu,x=>han(x))
 const button=(key,text,style='outline')=>'<button type="button" class="'+style+'" data-d02="'+key+'">'+text+'</button>'
 const draftKey=id=>'hanzi-lab:d02:v1:'+id
 const pending=new Map()
 function validate(drafts){
  if(!drafts||typeof drafts!=='object'||Array.isArray(drafts))throw Error('Sai nhóm nháp tình huống')
  for(const [id,v] of Object.entries(drafts)){
   if(!knownDraftIds.has(id)||typeof v!=='string'||v.length>1600)throw Error('Sai nháp tình huống')
  }
  return drafts
 }
 function snapshot(){
  const data=Object.create(null)
  for(let i=0;i<localStorage.length;i++){
   const key=localStorage.key(i)
   if(!key?.startsWith('hanzi-lab:d02:v1:'))continue
   const id=key.slice('hanzi-lab:d02:v1:'.length)
   if(knownDraftIds.has(id))data[id]=localStorage.getItem(key)
  }
  for(const [id,v] of pending)data[id]=v
  return validate(data)
 }
 function restore(drafts,result){
  validate(drafts)
  for(const [id,v] of Object.entries(drafts)){
   if(!v)continue
   try{
    const key=draftKey(id),current=localStorage.getItem(key)
    if(current||pending.has(id)){
     if((pending.get(id)??current)!==v)result.conflicts++
     continue
    }
    if(localStorage.getItem(key)!==current)throw Error('Nháp vừa đổi')
    localStorage.setItem(key,v)
    if(localStorage.getItem(key)!==v)throw Error('Không thể lưu')
    result.d02Added++
   }catch{result.d02Saved=false}
  }
 }
 function draft(id){
  if(pending.has(id))return pending.get(id)
  try{return localStorage.getItem(draftKey(id))||''}catch{return ''}
 }
 const states=new WeakMap()
 function save(s,text){
  try{
   const key=draftKey(s.r.word_id)
   if((localStorage.getItem(key)||'')!==s.saved)throw Error('Nháp ở tab khác đã đổi. Giữ bản trong ô này để sao chép.')
   if(text)localStorage.setItem(key,text)
   else localStorage.removeItem(key)
   if((localStorage.getItem(key)||'')!==text)throw Error('Chưa lưu được nháp.')
   pending.delete(s.r.word_id)
   s.saved=text
   return ''
  }catch(err){
   pending.set(s.r.word_id,text)
   return err.message.startsWith('Nháp ở')?err.message:'Nháp tạm thời. Hãy sao chép câu trả lời trước khi đóng trang.'
  }
 }
 function panel(kind,ids,title,blind=false){
  if(!ids.length)return ''
  return '<details class="d02 '+(kind==='lookup'?'d02-compact':'panel')+'" data-kind="'+kind+'" data-blind="'+Number(blind)+'" data-ids="'+ids.join(' ')+'"><summary>'+title+'</summary><div class="d02-body"></div></details>'
 }
 const lesson=pack=>panel('lesson',(byPack.get(pack)||[]).map(x=>x.word_id),'Học từ trong tình huống mới')
 const lookupPanel=id=>rows.has(id)?panel('lookup',[id],'Ví dụ mới & luyện phản xạ'):''
 function context(pack,blind){
  const learned=[...rows.keys()].filter(id=>state.records[id]||localActivity.seen[id])
  const local=(byPack.get(pack)||[]).map(x=>x.word_id)
  const ids=[...new Set([...learned.filter(id=>local.includes(id)),...(learned.length?learned:local)])]
  return panel('context',ids.length?ids:[...rows.keys()].slice(0,12),learned.length?'Luyện lại từ đã học · tình huống mới':'Phản xạ trong tình huống mới',blind)
 }
 function sessionPanelFor(current,blind){
  if(current.paused||current.phase<2||current.phase>3||sessionRemaining()<15000)return ''
  const ids=[...current.seen].filter(id=>rows.has(id)&&(state.records[id]||localActivity.seen[id]===todayKey())).slice(0,2)
  const id=ids[current.phase-2]
  return id?panel('session',[id],'Phản xạ với từ vừa học · '+(current.phase-1)+'/'+ids.length,blind):''
 }
 let media=null,active=null,ticket=0,timer
 function halt(){
  ticket++
  clearTimeout(timer)
  if(media){media.onended=media.onerror=null;media.pause();media=null}
  if(active){active.classList.remove('playing');active.textContent=active.dataset.label;active=null}
 }
 function play(s,role,b){
  const toggle=active===b
  stop()
  if(toggle)return
  const turn=++ticket,txt=s.r[role+'_zh'],file=s.r[role+'_audio']
  active=b;b.dataset.label=b.textContent;b.classList.add('playing');b.textContent='Dừng'
  const status=s.el.querySelector('.d02-status')
  const finish=(msg='')=>{
   if(turn!==ticket)return
   halt();status.textContent=msg
   if(role==='question'&&!msg)s.heard=true
  }
  const fallback=()=>{
   if(turn!==ticket)return
   if(media){media.onended=media.onerror=null;media.pause();media=null}
   clearTimeout(timer)
   const fail=()=>finish('Không có giọng tiếng Trung phù hợp. Bạn có thể chọn luyện đọc.')
   try{
    const voice=window.speechSynthesis?.getVoices().find(v=>/^(?:zh(?:[-_]Hans)?[-_]CN|zh[-_]Hans|cmn(?:[-_]Hans)?[-_]CN|cmn)$/i.test(v.lang))
    if(!voice)return fail()
    const u=new SpeechSynthesisUtterance(txt)
    u.voice=voice;u.lang='zh-CN';u.rate=HanziVoice.rate(state.rate)
    u.onend=()=>finish();u.onerror=fail
    status.textContent='Đang dùng giọng tiếng Trung trên thiết bị.'
    timer=setTimeout(()=>{if(turn===ticket){fail();speechSynthesis.cancel()}},25000)
    speechSynthesis.speak(u)
   }catch{fail()}
  }
  status.textContent=''
  const key=s.r.item_id+'-'+role+'-'
  if(!file||!file.startsWith(key)||!/^D02-B\d{2}-\d{3}-(question|model)-[a-f0-9]{12}\.mp3$/.test(file))return fallback()
  try{
   const a=media=new Audio('d02-audio/'+file)
   a.playbackRate=HanziVoice.rate(state.rate)
   const error=()=>{if(media===a)fallback()}
   a.onended=()=>finish();a.onerror=error
   timer=setTimeout(error,18000)
   a.play().catch(error)
  }catch{fallback()}
 }
 function start(el,index=0,blind=el.dataset.blind==='1'){
  const ids=el.dataset.ids.split(' '),r=rows.get(ids[index])
  if(!r)return
  const s={el,ids,index,r,blind,heard:false,hint:false,answer:false,writing:false,saved:draft(r.word_id)}
  states.set(el,s);paint(s)
 }
 function paint(s,focus){
  const {el,ids,index,r,blind,hint,answer,writing}=s
  const picker=ids.length>1?'<label class="d02-select">Tình huống<select aria-label="Chọn tình huống">'+ids.map((id,i)=>'<option value="'+i+'" '+(i===index?'selected':'')+'>'+(i+1)+' / '+ids.length+(blind?'':' · '+esc(rows.get(id).hanzi))+'</option>').join('')+'</select></label>':''
  const topic={daily:'Đời thường',work:'Công việc',hsk:'Luyện thi HSK 4'}[r.topic_group]
  const target='<div class="d02-topic"><strong>'+han(r.hanzi)+'</strong><span>'+topic+' · '+esc(r.new_context_vi)+'</span></div>'
  const prompt=blind?'<p>Nghe câu hỏi rồi đáp lại bằng tiếng Trung.</p>':target+'<div class="d02-question">'+han(r.question_zh)+(hint||answer?'<p class="turn-pinyin">'+esc(r.question_pinyin)+'</p><p>'+esc(r.question_vi)+'</p>':'')+'</div>'
  const response=writing?'<label>Viết câu trả lời<textarea rows="2" maxlength="1600" lang="zh-CN" placeholder="Nhập câu bạn muốn nói…">'+esc(s.saved)+'</textarea></label><small class="d02-save">'+(pending.has(r.word_id)?'Nháp tạm trong trang. Hãy sao chép trước khi đóng.':'Nháp tự lưu trên thiết bị.')+'</small>':''
  const demo='<div class="d02-sample" tabindex="-1"><strong>Câu tham khảo</strong>'+han(r.model_zh)+'<p class="turn-pinyin">'+esc(r.model_pinyin)+'</p><p>'+esc(r.model_vi)+'</p>'+button('model','Nghe câu mẫu')+'<p>'+note(r.usage_note_vi)+'</p>'+(r.morpheme_note_vi?'<p>'+note(r.morpheme_note_vi)+'</p>':'')+(r.qa_indirect?'<p>Đây là lời đáp gián tiếp. Hãy đối chiếu ý người nói muốn truyền đạt.</p>':'')+'<small>Cách nói khác vẫn có thể phù hợp. Hãy kiểm tra ý, phủ định và cách dùng từ. Không chấm tự động. Chưa duyệt bản ngữ.</small></div>'
  const old=s.el.querySelector('textarea')
  const text=old&&old.dataset.forWord===r.word_id?old.value:null
  const box=el.querySelector('.d02-body')
  box.innerHTML=picker+prompt+
   '<div class="d02-actions">'+button('question','Nghe câu hỏi','primary')+(blind?button('read','Chuyển sang luyện đọc'):hint||answer?'':button('hint','Hiện gợi ý'))+'</div>'+
   (answer?'':(writing?'':'<p class="muted">Thử nói thành câu hoặc viết lời đáp. Có thể dùng cách diễn đạt tương đương.</p>')+
    '<div class="d02-actions">'+(writing?button('speak','Trả lời miệng'):button('write',s.saved?'Mở nháp viết':'Viết câu trả lời'))+'</div>')+
   response+'<div class="d02-status" role="status"></div>'+
   (answer?demo:button('show',writing?'Xem đáp án và giải thích':'Đã nói · Xem đáp án và giải thích','primary'))+
   '<div class="d02-actions">'+button('retry','Thử lại')+(ids.length>1?button('next','Tình huống tiếp'):'')+'</div>'
  const input=box.querySelector('textarea')
  if(input){input.dataset.forWord=r.word_id;if(text!==null)input.value=text}
  if(focus)box.querySelector(focus)?.focus({preventScroll:true})
  if(answer)box.querySelector('.d02-sample').scrollIntoView({block:'nearest'})
 }
 document.addEventListener('toggle',e=>{
  const el=e.target
  if(!el.matches?.('details.d02'))return
  if(el.open)start(el)
  else{if(active&&el.contains(active))stop();states.delete(el);el.querySelector('.d02-body').replaceChildren()}
 },true)
 document.addEventListener('input',e=>{
  const s=states.get(e.target.closest('.d02'))
  if(!s||!e.target.matches('textarea'))return
  s.el.querySelector('.d02-save').textContent=save(s,e.target.value)||'Đã lưu trên thiết bị.'
 })
 document.addEventListener('change',e=>{
  const el=e.target.closest('.d02')
  if(el&&e.target.matches('select')){stop();start(el,Number(e.target.value),states.get(el).blind)}
 })
 document.addEventListener('click',e=>{
  const b=e.target.closest('[data-d02]')
  if(!b){if(active&&e.target.closest('button,a,summary'))stop();return}
  const s=states.get(b.closest('.d02'))
  if(!s)return
  const key=b.dataset.d02
  if(key==='question'||key==='model'&&s.answer){play(s,key,b);return}
  stop()
  if(key==='retry'||key==='next'){
   start(s.el,key==='retry'?s.index:(s.index+1)%s.ids.length)
   s.el.querySelector('summary').scrollIntoView({block:'nearest'})
   return
  }
  if(key==='show'){
   const status=s.el.querySelector('.d02-status')
   if(s.blind&&!s.heard){status.textContent='Hãy nghe hết câu hỏi hoặc chuyển sang luyện đọc trước.';return}
   if(s.writing&&!/\p{Script=Han}/u.test(s.el.querySelector('textarea').value)){status.textContent='Hãy viết câu trả lời bằng tiếng Trung trước.';return}
   s.blind=false;s.answer=true
  }
  if(key==='read')s.blind=false
  if(key==='hint')s.hint=true
  if(key==='write'&&s.blind&&s.saved){s.el.querySelector('.d02-status').textContent='Đã có nháp. Chuyển sang luyện đọc để xem lại.';return}
  if(key==='write')s.writing=true
  if(key==='speak')s.writing=false
  paint(s,s.answer?'.d02-sample':key==='write'?'textarea':'[data-d02="question"]')
 },true)
 window.addEventListener('pagehide',halt)
 return {lesson,lookupPanel,context,sessionPanelFor,halt,validate,snapshot,restore}
})()
