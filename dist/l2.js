/* Optional L2 practice: reading, selection, self-compare only. No scheduler,
   audio calls, storage keys, grading, review events, or learner-state writes. */
window.HanziL2=(()=>{
 'use strict'
 const data=window.HanziL2Data
 const groups=data.pairs, grammar=data.grammar
 const topics={daily:'Đời thường',work:'Công việc',hsk:'HSK 4'}
 const s={mode:'d05',pair:0,gram:0,d05Index:0,d06Index:0}
 const tried=new Map(),written=new Map(),revealed=new Set()
 const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))
 const zh=x=>'<span class="l2-zh" lang="zh-CN">'+esc(x)+'</span>'
 const py=x=>'<div class="l2-pinyin">'+esc(x)+'</div>'
 const text=x=>'<p class="l2-vi">'+esc(x)+'</p>'
 const button=(action,label,css='outline',value='')=>'<button type="button" class="'+css+'" data-l2="'+action+'" data-value="'+esc(value)+'">'+esc(label)+'</button>'
 const allOptions=(arr,current,fn)=>arr.map((v,i)=>'<option value="'+i+'" '+(i===current?'selected':'')+'>'+esc(fn(v,i))+'</option>').join('')
 function link(){return '<a class="btn outline l2-entry" href="#luyen-sau">Luyện bổ trợ · Từ dễ nhầm &amp; Ngữ pháp</a>'}
 function current(){
  if(s.mode==='d05'){const p=groups[s.pair];return {p,r:p.drills[s.d05Index],i:s.d05Index,n:p.drills.length}}
  const g=grammar[s.gram],items=[...g.diagnoses,...g.rewrites]
  return {g,r:items[s.d06Index],i:s.d06Index,n:items.length}
 }
 function pager(d){return '<div class="l2-pager">'+button('prev','Câu trước','outline')+'<span aria-live="polite">'+(d.i+1)+' / '+d.n+'</span>'+button('next','Câu tiếp','outline')+'</div>'}
 function draft(id,label){
  return '<label class="l2-draft-label">'+esc(label)+'<textarea lang="zh-CN" rows="3" maxlength="1600" data-l2-draft="'+esc(id)+'" placeholder="Tự viết bằng tiếng Trung…">'+esc(written.get(id)||'')+'</textarea></label><small class="muted">Nháp giữ trong phiên này khi đổi màn hình, không ghi hồ sơ ôn.</small>'
 }
 function options(r){
  const opts=r.options_zh.split(';').slice()
  // Stable arrangement changes across question IDs, no correct-position cue.
  let seed=[...r.drill_id].reduce((v,c)=>(v*31+c.charCodeAt(0))>>>0,0)
  for(let i=opts.length-1;i>0;i--){seed=(Math.imul(seed,1664525)+1013904223)>>>0;const j=seed%(i+1);[opts[i],opts[j]]=[opts[j],opts[i]]}
  return opts
 }
 function d05(d){
  const {p,r,i}=d,ans=tried.get(r.drill_id)
  const chosen=typeof ans==='string'
  const opts=options(r).map((x,n)=>{
   let cls='outline l2-choice'
   if(chosen&&x===ans)cls+=' '+(x===r.answer_zh?'state-correct':'state-wrong')
   if(chosen&&x===r.answer_zh&&x!==ans)cls+=' state-correct'
   return '<button type="button" class="'+cls+'" data-l2="choose" data-value="'+esc(x)+'" aria-pressed="'+(x===ans)+'"><small>'+String.fromCharCode(65+n)+'</small>'+zh(x)+(chosen&&x===r.answer_zh?'<span aria-hidden="true">✓</span>':chosen&&x===ans?'<span aria-hidden="true">✗</span>':'')+'</button>'
  }).join('')
  const result=chosen?'<div class="l2-result" role="status"><strong>'+(ans===r.answer_zh?'✓ Khớp đáp án gợi ý':'Đáp án gợi ý: '+esc(r.answer_zh))+'</strong>'+zh(r.model_zh)+py(r.model_pinyin)+text(r.model_vi)+text(r.why_others_wrong_vi)+'<small>Câu mẫu là cách dùng phù hợp nhất trong bối cảnh này, không phải quy tắc cấm ở mọi ngữ cảnh.</small>'+button('retry','Thử lại')+'</div>':''
  return '<label class="l2-label">Nhóm từ<select data-l2-select="pair" aria-label="Chọn nhóm từ">'+allOptions(groups,s.pair,(x,j)=>(j+1)+'. '+x.hanzi_group.replace(/;/g,' / ')+' · '+topics[x.topic_group])+'</select></label>'+
   '<div class="l2-card stack" data-l2-id="'+esc(r.drill_id)+'"><div class="l2-kicker">'+esc(topics[p.topic_group])+' · '+esc(r.context_vi)+'</div><h2>'+zh(p.hanzi_group.replace(/;/g,' / '))+'</h2>'+pager(d)+
   '<p>Chọn từ phù hợp nhất để hoàn thành câu.</p><div class="l2-stem">'+zh(r.sentence_blank_zh.replace('___','＿＿'))+'</div><div class="l2-choices">'+opts+'</div>'+result+
   (chosen?'<details class="l2-self"><summary>Phân biệt &amp; tự đặt câu</summary>'+py(p.pinyin_group.replace(/;/g,' / '))+text(p.distinction_vi)+text(p.self_prompt_vi)+draft(p.pair_id,'Câu tự đặt')+'</details>':'')+
   '</div>'
 }
 function d06(d){
  const {g,r}=d,diag=!!r.diagnosis_id,id=r.diagnosis_id||r.rewrite_id,show=revealed.has(id)
  const prompt=diag?'<div class="l2-kicker">'+esc(r.context_vi)+'</div><p><strong>Ý cần diễn đạt:</strong> '+esc(r.intended_meaning_vi)+'</p><div class="l2-stem"><small>Câu cần sửa theo ý định</small>'+zh(r.wrong_zh)+'</div><small class="muted">Có thể là lỗi cấu trúc hoặc câu đúng ngữ pháp nhưng lệch nghĩa.</small>':text(r.prompt_vi)
  const result=show?'<div class="l2-result" role="status"><strong>'+ (diag?'Câu sửa gợi ý':'Câu tham khảo')+'</strong>'+zh(diag?r.correct_zh:r.model_zh)+py(diag?r.correct_pinyin:r.model_pinyin)+text(diag?r.correct_vi:r.model_vi)+
   (diag?text(r.wrong_gloss_vi)+text(r.explanation_vi):text(r.permissive_rubric_vi))+
   '<div class="l2-alt"><strong>Cách diễn đạt khác cũng hợp lệ</strong>'+zh(r.valid_alternative_zh)+text(r.valid_alternative_vi)+'</div><small>Tự đối chiếu nghĩa và cấu trúc, không chấm theo chuỗi ký tự.</small>'+button('retry','Ẩn lời giải · Thử lại')+'</div>':''
  return '<label class="l2-label">Nhóm ngữ pháp<select data-l2-select="gram" aria-label="Chọn nhóm ngữ pháp">'+allOptions(grammar,s.gram,(x,j)=>(j+1)+'. '+x.label)+'</select></label>'+
   '<div class="l2-card stack" data-l2-id="'+esc(id)+'"><h2>'+esc(g.label)+'</h2>'+pager(d)+'<p class="l2-kicker">'+(diag?'Chẩn đoán lỗi':'Tự viết lại')+'</p>'+prompt+draft(id,diag?'Thử sửa câu':'Câu của bạn')+
   (show?result:button('reveal','Đã thử · Xem lời giải','primary'))+'</div>'
 }
 function work(){const d=current();return (s.mode==='d05'?d05(d):d06(d))}
 function page(){
  return '<section class="l2-page stack"><a class="btn outline l2-back" href="#noi-viet">← Nói &amp; Viết</a><div><div class="eyebrow">Tự chọn · HSK 4</div><h1>Luyện bổ trợ</h1><p>Chọn một nhóm để luyện khoảng 3 phút. Không tính vào lịch ôn.</p></div>'+
   '<div class="l2-modes" role="group" aria-label="Chọn loại bài luyện"><button type="button" class="'+(s.mode==='d05'?'primary':'outline')+'" data-l2="mode" data-value="d05" aria-pressed="'+(s.mode==='d05')+'">Từ dễ nhầm · '+groups.length+'</button><button type="button" class="'+(s.mode==='d06'?'primary':'outline')+'" data-l2="mode" data-value="d06" aria-pressed="'+(s.mode==='d06')+'">Ngữ pháp · '+grammar.length+'</button></div>'+
   '<p class="l2-notice">Chưa có audio riêng · Học liệu AI đã rà, chưa duyệt bản ngữ.</p><div id="l2-work" class="stack">'+work()+'</div></section>'
 }
 function refresh(focus){
  const p=document.querySelector('.l2-page');if(!p)return
  for(const b of p.querySelectorAll('[data-l2=mode]')){
   const on=b.dataset.value===s.mode;b.className=on?'primary':'outline';b.setAttribute('aria-pressed',String(on))
  }
  p.querySelector('#l2-work').innerHTML=work()
  if(focus)p.querySelector(focus)?.focus({preventScroll:true})
 }
 document.addEventListener('input',e=>{
  const input=e.target.closest?.('[data-l2-draft]');if(input&&input.closest('.l2-page'))written.set(input.dataset.l2Draft,input.value)
 })
 document.addEventListener('change',e=>{
  const input=e.target.closest?.('[data-l2-select]');if(!input||!input.closest('.l2-page'))return
  const i=Number(input.value),key=input.dataset.l2Select
  if(key==='pair'&&i>=0&&i<groups.length){s.pair=i;s.d05Index=0}
  if(key==='gram'&&i>=0&&i<grammar.length){s.gram=i;s.d06Index=0}
  refresh('[data-l2-select="'+key+'"]')
 })
 document.addEventListener('click',e=>{
  const b=e.target.closest?.('[data-l2]');if(!b||!b.closest('.l2-page'))return
  const a=b.dataset.l2,v=b.dataset.value,d=current(),id=d.r.diagnosis_id||d.r.rewrite_id||d.r.drill_id
  if(a==='mode'&&['d05','d06'].includes(v))s.mode=v
  else if(a==='choose'&&s.mode==='d05'&&d.r.options_zh.split(';').includes(v))tried.set(id,v)
  else if(a==='reveal'&&s.mode==='d06')revealed.add(id)
  else if(a==='retry'){tried.delete(id);revealed.delete(id)}
  else if(a==='prev'||a==='next'){const step=a==='next'?1:-1,idx=(d.i+step+d.n)%d.n;if(s.mode==='d05')s.d05Index=idx;else s.d06Index=idx}
  else return
  refresh(a==='mode'?'[data-l2=mode][data-value="'+v+'"]':null)
 })
 return {link,page}
})()
