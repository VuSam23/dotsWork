// 77 lessons. This module is loaded before the application boot.
const Course=(()=>{
const key='hanzi-lab:course-v14'
function read(){try{return JSON.parse(localStorage.getItem(key))||{}}catch{return {}}}
let saved=read(),index=Number.isInteger(saved.index)&&HS.contexts[saved.index]?saved.index:0
let skipped=new Set(saved.skipped||[]),done=new Set(saved.done||[])
let selected=[],choice=-1
const packs=HS.contexts
const core=new Set(HS.words.filter(w=>w.hsk30_level===4).map(w=>w.id))
const words=packs.map(p=>[...new Set(p.items.flatMap(l=>l.vocab_ids).filter(id=>core.has(id)))])
const pack=()=>packs[index]
const titleText=()=> 'Bài '+(index+1)+' · '+pack().topic
const draftKey=()=>key+':'+pack().pack_id
function savePart(change){
 try{localStorage.setItem(key,JSON.stringify({...read(),...change}))}
 catch{toast('Không lưu được lộ trình trên thiết bị này.')}
}
function rank(){
 const route=[...packs.slice(index),...packs.slice(0,index)]
 const ids=new Set()
 for(const p of route){
  const list=words[packs.indexOf(p)].filter(id=>!['啊','着','为','死','干'].includes(lookup[id]?.hanzi))
  list.slice(0,5).forEach(id=>ids.add(id))
  ids.add(p.target_grammar_id)
  list.slice(5).forEach(id=>ids.add(id))
 }
 const rest=all.filter(w=>Engine.isCore(w)&&!ids.has(w.id))
 rest.forEach(w=>ids.add(w.id))
 let n=0;for(const id of ids)if(lookup[id])lookup[id].simOrder=n++
}
function set(i){
 if(!packs[i])return
 index=i;savePart({index});rank();reset()
}
function reset(){heard=false;choices=[];choice=-1;selected=[]}
function picker(){
 return '<label class="course-choice">Bài học · '+done.size+'/77 đã xong<select id="lesson-index">'+opts(packs.map((p,i)=>[i,(done.has(i)?'✓ ':'')+(i+1)+'. '+escapeHTML(p.topic)]),index)+'</select></label>'
}
function skip(id){
 if(!core.has(id)||state.records[id])return
 skipped=new Set(read().skipped||[])
 if(skipped.has(id))skipped.delete(id);else skipped.add(id)
 savePart({skipped:[...skipped]})
}
function eligible(w){return !!state.records[w.id]||!skipped.has(w.id)}
const button=(a,t,v='',c='outline')=>btn('lesson-'+a,t,c,v)
function dialogueTurn(line,i){
 const number=String(i+1).padStart(2,'0')
 const pinyin=line.tokens.map(t=>t.p||t.t).join(' ').replace(/ +([，。！？、；：])/g,'$1')
 return `<div class="dialogue-turn">
  <div class="between"><strong><span class="turn-number">${number}</span> ${escapeHTML(line.speaker)}</strong>
   ${button('audio',I('Volume2')+' Nghe',i)}</div>
  ${zh(escapeHTML(line.zh),'sentence')}
  <p class="turn-pinyin">${escapeHTML(pinyin)}</p>
  <p class="turn-vi">${escapeHTML(line.vi)}</p>
 </div>`
}
function overview(){
 const p=pack(),g=lookup[p.target_grammar_id]
 return '<div class="stack"><details class="panel"><summary>Từ mới · '+words[index].length+'</summary><p class="muted">Lật thẻ, tự trả lời và chấm để bắt đầu ôn. Đã biết chỉ bỏ qua mục mới.</p>'+words[index].map(id=>{
 const w=lookup[id]
 return '<div class="course-word"><div class="course-word-info">'+btn('detail',zh(w.hanzi),'outline',id)+'<span class="turn-pinyin">'+escapeHTML(w.pinyin)+'</span>'+(w.han_viet?'<span class="word-hv quick-pos">'+escapeHTML(w.han_viet)+'</span>':'')+'<p>'+meaning(w)+'</p></div><div class="course-word-actions">'+wordSound(w)+(!state.records[id]&&!skipped.has(id)?button('learn','Học',id):'')+(!state.records[id]?button('skip',skipped.has(id)?'Học lại':'Đã biết',id):'<small>Đã học</small>')+'</div></div>'
 }).join('')+'<div class="course-vocab-nav" aria-label="Điều hướng cuối danh sách từ mới">'+button('collapse-vocab','Thu gọn danh sách')+button('jump-grammar','Sang ngữ pháp','','primary')+'</div></details><details class="panel"><summary>Ngữ pháp trọng tâm · '+zh(g.pattern)+'</summary><div class="box-focus"><strong>'+escapeHTML(g.name_vi)+'</strong><p class="grammar-formula">'+escapeHTML(g.tier2.formula||g.pattern)+'</p><p>'+escapeHTML(g.tier2.when_to_use)+'</p></div>'+(g.tier2.vn_trap?'<div class="box-warn"><strong>Bẫy dịch Việt–Trung</strong><p>'+escapeHTML(g.tier2.vn_trap)+'</p>'+(g.tier2.contrast_pair?'<p class="bad">'+zh(escapeHTML(g.tier2.contrast_pair.wrong_zh))+'</p><p class="good">'+zh(escapeHTML(g.tier2.contrast_pair.right_zh))+'</p><small>'+escapeHTML(g.tier2.contrast_pair.why_vi)+'</small>':'')+'</div>':'')+btn('detail','Xem ví dụ','outline',g.id)+'</details><details class="panel"><summary>Hội thoại · '+p.items.length+' lượt</summary>'+p.items.map(dialogueTurn).join('')+(p.items.some(l=>l.sct2_trap_hint)?'<div class="box-warn"><strong>Cảnh báo toàn bài</strong><ul>'+[...new Set(p.items.map(l=>l.sct2_trap_hint).filter(Boolean))].map(h=>'<li>'+escapeHTML(h)+'</li>').join('')+'</ul></div>':'')+'</details>'+passage()+'</div>'
}
const gloss={"两": "hai, vài", "别": "đừng, khác", "等": "đợi, vân vân", "三": "ba", "点": "giờ, điểm, chút", "赶不上": "không kịp", "车": "xe", "会": "biết, sẽ, cuộc họp", "一点儿": "một chút", "能": "có thể", "南京": "Nam Kinh", "上海": "Thượng Hải", "个": "cái, chiếc (lượng từ)", "一下": "một chút, một lần", "楼": "tầng, tòa nhà", "也": "cũng", "这里": "ở đây", "站": "trạm, đứng", "一方面": "một mặt", "另一方面": "mặt khác", "千": "nghìn", "元": "đồng nhân dân tệ", "水": "nước", "双": "đôi", "鞋": "giày", "才": "mới, chỉ", "是": "là", "时": "lúc, khi", "一样": "giống nhau", "帮": "giúp", "回来": "trở về", "大学": "đại học", "你": "bạn", "复习": "ôn tập", "不错": "khá tốt", "和": "và, cùng", "着": "đang, duy trì trạng thái", "吃": "ăn", "高": "cao", "瓶": "chai", "碗": "bát", "后": "sau", "里": "trong", "不要": "đừng, không muốn", "一些": "một số", "钱": "tiền", "从": "từ", "雨伞": "ô che mưa", "哪里": "ở đâu", "一起": "cùng nhau", "玩": "chơi", "只": "chỉ, con (lượng từ)", "那么": "như vậy, thế thì", "最": "nhất", "新": "mới", "就座": "ngồi vào chỗ", "以及": "và, cùng với", "学生": "học sinh, sinh viên", "支": "chiếc, cây (lượng từ)", "切": "cắt, thái", "成": "thành, trở thành", "锅": "nồi, chảo", "一定": "nhất định", "尝": "nếm", "家": "nhà, gia đình", "歌": "bài hát", "通车": "thông xe", "手势": "cử chỉ tay", "那里": "ở đó", "常": "thường", "照顾": "chăm sóc", "回": "về, lần", "回去": "trở về", "聊天": "trò chuyện", "下来": "xuống, tiếp diễn", "比": "so với", "湿": "ướt", "冷": "lạnh", "老年人": "người cao tuổi", "输入": "nhập vào", "段": "đoạn", "离": "cách, rời", "欣赏": "thưởng thức", "向": "hướng về, với", "说": "nói", "话": "lời nói", "为": "vì, cho", "看望": "đến thăm", "别人": "người khác", "笑": "cười", "一下子": "trong chốc lát", "享受": "tận hưởng", "一半": "một nửa", "付款": "thanh toán", "手续": "thủ tục", "实现": "thực hiện, đạt được", "中": "trong, giữa", "靠": "dựa vào", "行动": "hành động", "了解": "tìm hiểu, hiểu rõ", "过去": "trước đây, đi qua", "需求": "nhu cầu", "企业": "doanh nghiệp", "怎么": "thế nào", "小李": "Tiểu Lý (tên người)", "找到": "tìm thấy", "扇": "cánh (lượng từ cho cửa), quạt", "修不了": "không sửa được", "订单": "đơn hàng", "设备": "thiết bị", "周": "tuần", "以": "lấy, bằng, để", "厘米": "xăng-ti-mét", "晕": "chóng mặt", "门": "cửa", "墙": "tường", "张": "tờ, chiếc (lượng từ)", "仓库": "nhà kho", "纸": "giấy", "拿": "cầm, lấy", "手套": "găng tay", "确认": "xác nhận", "班": "lớp, ca làm", "夜里": "ban đêm", "嗓子": "cổ họng", "发热": "sốt, nóng lên", "摔倒": "ngã", "叫": "gọi, tên là", "包": "túi, gói", "他人": "người khác", "饮食": "ăn uống", "精神": "tinh thần", "早晚": "sáng tối, sớm muộn", "刷牙": "đánh răng", "上下班": "đi làm và tan làm", "另一": "một … khác", "里面": "bên trong", "签": "ký", "合同": "hợp đồng", "百": "trăm", "青菜": "rau xanh", "买家": "người mua", "可靠": "đáng tin", "位子": "chỗ ngồi", "坐": "ngồi, đi bằng", "出": "ra", "不然": "nếu không thì", "车票": "vé xe, vé tàu", "路": "đường", "安心": "yên tâm", "一般": "thông thường", "进步": "tiến bộ", "题": "câu hỏi, đề bài", "解法": "cách giải", "错": "sai", "组织": "tổ chức", "画画": "vẽ tranh", "自觉": "tự giác", "怕": "sợ", "不用": "không cần", "想到": "nghĩ đến", "这么": "như thế này", "派": "cử, phái", "大声": "to tiếng", "球": "bóng", "心里": "trong lòng", "一直": "suốt, luôn", "消": "tan, tiêu đi", "输赢": "thắng thua", "约定": "hẹn, thỏa thuận", "打球": "chơi bóng", "它": "nó", "口哨": "tiếng huýt sáo", "它们": "chúng", "今晚": "tối nay", "花": "hoa, tiêu tốn", "售货": "bán hàng", "起来": "đứng lên, bắt đầu", "年": "năm", "平静": "bình tĩnh, yên tĩnh", "店员": "nhân viên cửa hàng", "客户": "khách hàng", "签名": "ký tên", "钱包": "ví tiền", "不见": "không thấy, mất", "刚才": "vừa nãy", "还": "còn, cũng, trả lại", "山": "núi", "顺着": "men theo", "阵": "đợt, cơn", "同伴": "bạn đồng hành", "明确": "rõ ràng, làm rõ", "试用": "dùng thử", "布": "vải", "关": "đóng, tắt", "洗脸": "rửa mặt", "浓": "đậm, đặc", "听课": "nghe giảng", "则": "thì, còn", "面对面": "mặt đối mặt", "词": "từ", "替": "thay cho", "博物馆": "bảo tàng", "门铃": "chuông cửa", "借": "mượn, cho mượn", "推荐": "giới thiệu, đề xuất", "贵": "đắt, quý", "功能": "chức năng", "跟读": "đọc theo", "跟着": "theo sau", "学会": "học được", "就算": "cho dù", "路线": "tuyến đường", "谈论": "bàn luận", "人物": "nhân vật"}
function passage(){
 let n=0
 return '<details class="panel"><summary>Đọc đoạn · chạm từ để tra</summary><div class="passage" lang="zh-CN">'+pack().items.map(l=>l.tokens.map(t=>{const i=n++;return t.p&&/\p{Script=Han}/u.test(t.t)?button('token',zh(escapeHTML(t.t)),i,'lex tap-word'):escapeHTML(t.t)}).join('')).join(' ')+'</div></details>'
}
function tokenInfo(i){
 let n=Number(i);for(const line of pack().items){if(n<line.tokens.length){quickLookup(line.tokens[n],line);return}n-=line.tokens.length}
}
let target=0,choices=[],heard=false
function listen(){

 if(!choices.length){
  const pool=pack().items.map((_,i)=>i)
  while(choices.length<3)choices.push(pool.splice(Math.floor(Math.random()*pool.length),1)[0])
  target=choices[Math.floor(Math.random()*3)]
 }
 return `<section class="panel stack listening-exercise">
  <h3>1 · Nghe và chọn ý</h3>
  ${button('listen',I('Volume2')+' Nghe câu','','primary')}
  ${choices.map(i=>btn('lesson-pick',escapeHTML(pack().items[i].vi),pickClass(i),i,'',choice===i)).join('')}
  <div class="listen-status" role="status">${listenFeedback()}</div>
 </section>`
}
function pickClass(i){
 if(choice!==i)return 'outline'
 return choice===target?'outline picked-right state-correct':'outline picked-wrong state-wrong'
}
function listenFeedback(){
 if(choice<0)return ''
 return choice===target?'<strong class="good">Đúng</strong> '+zh(escapeHTML(pack().items[target].zh)):
  '<span class="bad">Chưa đúng. Nghe lại và thử một ý khác.</span>'
}
function pickAnswer(value,b){
 const section=b.closest('.listening-exercise')
 const status=section.querySelector('.listen-status')
 if(!heard){
  status.textContent='Nghe hết câu rồi chọn ý phù hợp nhé.'
  return
 }
 choice=Number(value)
 for(const option of section.querySelectorAll('[data-action=lesson-pick]')){
  const i=Number(option.dataset.v)
  option.className=pickClass(i)
  option.setAttribute('aria-pressed',String(i===choice))
 }
 status.innerHTML=listenFeedback()
 feedback(choice===target)
}
function compareSentence(sentence,r,correct){
 return `<div class="sentence-pair">
  <div class="assembled"><strong>Câu bạn ghép</strong>${zh(escapeHTML(sentence))}</div>
  <div class="reference"><strong>Câu mẫu</strong>${zh(escapeHTML(r.answer_zh))}<p>${escapeHTML(r.answer_vi)}</p></div>
 </div><p role="status" class="${correct?'good':'study-note'}">${correct?'Đúng thứ tự.':'Đối chiếu thứ tự các cụm với câu mẫu.'}</p>`
}
function exercises(){
 const p=pack(),r=p.rewrite,parts=r.chunks_zh.filter(x=>/[一-鿿]/.test(x))
 const ids=words[index],word=ids.map(id=>lookup[id]).find(w=>w.hanzi.length>1&&p.items.some(l=>l.zh.includes(w.hanzi)))||lookup[ids[0]]
 const line=p.items.find(l=>l.zh.includes(word.hanzi))
 const scramble=parts.map((_,i)=>i)
 const norm=x=>x.replace(/[^一-鿿]/g,'')
 if(norm(parts.join(''))===norm(r.answer_zh))scramble.reverse()
 let draft={}
 try{draft=JSON.parse(localStorage.getItem(draftKey()))||{}}catch{}
 const sentence=selected.map(i=>parts[i]).join('')
 return '<div class="stack course-ex"><h2>Bài tập cuối bài</h2>'+listen()+
 '<section class="panel stack"><h3>2 · Điền từ</h3>'+zh(line.zh.replaceAll(word.hanzi,' ___ '))+'<label class="fill-blank-row">Nhập chữ Hán<input id="lesson-blank" value="'+escapeHTML(draft.blank||'')+'"></label>'+button('check','Đối chiếu')+'<div id="blank-result" role="status" data-answer="'+escapeHTML(word.hanzi)+'"></div></section>'+
 '<section class="panel stack"><h3>3 · Sắp xếp câu</h3><p>'+escapeHTML(r.prompt_vi)+'</p><div class="row wraprow">'+scramble.filter(i=>!selected.includes(i)).map(i=>button('part',zh(parts[i]),i)).join('')+'</div>'+
 (selected.length===parts.length?compareSentence(sentence,r,norm(sentence)===norm(r.answer_zh)):zh(escapeHTML(sentence||'…')))+button('undo','Lùi một bước')+'</section>'+
 '<section class="panel stack"><h3>4 · Viết 3–5 câu</h3><p>Viết về “'+escapeHTML(p.topic)+'” theo trải nghiệm của bạn. Dùng ít nhất hai từ trong bài, chẳng hạn '+ids.slice(0,4).map(id=>zh(lookup[id].hanzi)).join(' · ')+'.</p><textarea id="lesson-write" aria-label="Đoạn văn của bạn" rows="5">'+escapeHTML(draft.write||'')+'</textarea><p class="box-warn" id="lesson-write-warning" hidden>Bạn chưa viết câu tiếng Trung nào. Bạn có thể viết tiếp hoặc xác nhận bỏ qua.</p><small id="lesson-count">'+count(draft.write||'')+'</small><div class="lesson-target"><strong id="lesson-target-status" aria-live="polite">'+targetStatus(draft.write||'')+'</strong><small id="lesson-target-hint" '+(targetCount(draft.write||'')>=2?'hidden':'')+'>Chưa đủ 2 từ trong bài. Viết thêm hoặc chọn Đã xong bài để bỏ qua.</small></div><small>Hãy tự kiểm tra trật tự từ và cách dùng ngữ pháp. Số đếm chỉ để tham khảo.</small></section>'+
 button('done',done.size===77?'Đã xong 77 bài · Về trang Học':done.has(index)?'Đã xong bài ✓ · Sang bài tiếp':'Đã xong bài',index,'primary')+'</div>'
}
function targetCount(s){return new Set(words[index].map(id=>lookup[id].hanzi).filter(w=>s.includes(w))).size}
function targetStatus(s){return Math.min(2,targetCount(s))+'/2 từ mục tiêu · '+(targetCount(s)>=2?'Đủ':'Chưa đủ')}
function count(s){return s.split(/[。！？.!?\n]+/).filter(x=>/\p{Script=Han}/u.test(x)).length+' câu · '+targetCount(s)+' từ trong bài'}
function pageView(){
 return '<div class="course stack"><a href="#hoc">← Học</a>'+picker()+'<h1>'+escapeHTML(titleText())+'</h1>'+overview()+(window.HanziD02?.lesson(pack().pack_id)||'')+exercises()+'</div>'
}
function handle(a,v,b){
 const y=window.scrollY
 if(a==='lesson-collapse-vocab'||a==='lesson-jump-grammar'){
  const section=b.closest('details'),next=section?.nextElementSibling
  if(!section)return
  section.open=false
  const target=a==='lesson-jump-grammar'&&next?.matches('details')?next:section
  if(target!==section)target.open=true
  const heading=target.querySelector('summary')
  heading?.focus({preventScroll:true});heading?.scrollIntoView({block:'start'})
  return
 }
 if(a==='lesson-audio'){const l=pack().items[+v];window.HanziVoice.play(l.line_id,l.zh,b,state.rate,toast);return}
 if(a==='lesson-token'){tokenInfo(v);return}
 if(a==='lesson-check'){
 const box=$('#blank-result'),s=$('#lesson-blank').value.trim()
 box.textContent=!s?'Hãy nhập một từ.':s===box.dataset.answer?'Khớp câu gốc.':'Từ trong câu gốc là '+box.dataset.answer
 return}
 if(a==='lesson-listen'){
  const line=pack().items[target]
  window.HanziVoice.play(line.line_id,line.zh,b,state.rate,toast,()=>{
   if(!b.isConnected||pack().items[target]!==line)return
   heard=true
   if(choice<0)b.closest('section').querySelector('.listen-status').textContent=''
  })
  return
 }
 if(a==='lesson-pick'){pickAnswer(v,b);return}
 if(a==='lesson-part'&&!selected.includes(+v))selected.push(+v)
 if(a==='lesson-undo')selected.pop()
 if(a==='lesson-skip'){skip(v);if(session?.activeNew===v){sessionNew();return}}
 if(a==='lesson-learn'){
 const issue=Engine.check(state,v,'listening')
 if(issue){toast(issue);return}
 if(!session||session.done)startSession();session.paused=false;session.autoPaused=false;delete session.contextView
 session.phase=1;session.activeNew=v;session.seen.add(v);session.remaining=360000;session.deadline=Date.now()+360000
 choose(v,'cards');return
 }
 if(a==='lesson-done'){
 const writing=$('#lesson-write')
 if(!/\p{Script=Han}/u.test(writing.value)){
  $('#lesson-write-warning').hidden=false;
  if(
    !window.confirm('Bạn chưa viết câu tiếng Trung nào. Bạn muốn bỏ qua phần viết và hoàn thành bài này chứ?')){
  writing.focus()
  return
  }
 }
 done=new Set(read().done||[]);done.add(index);savePart({done:[...done]})
 const was=index,next=packs.findIndex((p,i)=>i>was&&!done.has(i));set(next<0?packs.findIndex((p,i)=>!done.has(i)):next)
 session=null;sessionDrill=false;freeMode=false;inlineTopic=-1;location.hash='hoc';render();window.scrollTo(0,0);toast('Đã hoàn thành bài '+(was+1));return
 }
 render()
 if(a==='lesson-skip')document.querySelector('.course-word')?.closest('details')?.setAttribute('open','')
 window.scrollTo(0,y)
}
function input(el){
 if(!['lesson-blank','lesson-write'].includes(el.id))return
 const field=el.id.slice(7)
 if(field==='write'){$('#lesson-count').textContent=count(el.value);$('#lesson-write-warning').hidden=true;const target=$('#lesson-target-status'),hint=$('#lesson-target-hint');if(target)target.textContent=targetStatus(el.value);if(hint)hint.hidden=targetCount(el.value)>=2}
 else $('#blank-result').textContent=''
 try{localStorage.setItem(draftKey(),JSON.stringify({...JSON.parse(localStorage.getItem(draftKey())||'{}'),[field]:el.value}))}catch{toast('Chưa lưu được nháp.')}
}
// Reflect a confirmed practice import without writing the FSRS profile or reloading the page.
function restoreProgress(progress){
 if(progress.index!==undefined&&progress.index!==index){index=progress.index;reset()}
 done=new Set(progress.done||[])
 skipped=new Set(progress.skipped||[])
 rank()
}
return {glossFor:text=>gloss[text],restoreProgress,rank,eligible,picker,set,handle,input,pageView,overview,exercises,reset,titleText,number:()=>index+1,completed:()=>done.size}
})()
