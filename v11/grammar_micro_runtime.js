// v1.1 grammar micro practice: independent, user self-graded progress.
const microGrammarStorageKey='hanzi-lab:micro-grammar:v1'
let microMode='production',microRated=false,microStorageFailure=false,microStorageReadError=false
const grammarUnits=id=>HS.v11?.grammar_units?.[id]||HS.v10?.grammar_units?.[id]||[]
const grammarFocuses=id=>grammarUnits(id).flatMap(u=>u.drills.map(d=>({...d,unit_id:u.unit_id,unit_title:u.title})))
const grammarFocusKey=(id,d)=>id+':'+d.unit_id+':'+d.focus_id
const microKnownKeys=()=>new Set(Object.keys(HS.v11?.grammar_units||{}).flatMap(id=>grammarFocuses(id).map(d=>grammarFocusKey(id,d))))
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
 (grammarReveal&&!microRated?'<div class="practice">'+btn('grammar-rate','Chưa đúng','fail','fail')+btn('grammar-rate','Cần gợi ý','hint','hint')+btn('grammar-rate','Tự làm đúng','','pass')+'</div>':'')+(microRated?btn('grammar-repeat','Làm lại câu này','outline'):'')+
 (status?'<small role="status">'+escapeHTML(status)+'</small>':'')+
 '<small>Nhóm nhỏ dùng chung ID/lịch bài mẹ; kết quả tự luyện ở đây lưu riêng, không tạo lượt FSRS. Quay lại chế độ Luyện nghe/Dịch câu để làm lượt FSRS bài mẹ; mỗi lượt lấy một điểm mục tiêu.</small>'+
 '<div class="row wraprow">'+btn('grammar-export','Xuất tiến độ nhóm nhỏ','outline')+btn('grammar-import','Nhập tiến độ nhóm nhỏ','outline')+'<input type="file" id="grammarImporter" accept=".json,application/json" hidden></div></div>'
}
