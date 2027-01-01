
function queueForDay(now=Date.now()){
 return Engine.queue(state,typeof Course==='undefined'?all:all.filter(Course.eligible),now,true)
}
function record(result){
 const id=state.id,m=state.mode
 if(!answer||!['production','listening'].includes(m))return
 if(checkStudyConflict()){toast('Hồ sơ đã đổi ở tab khác. Hãy tải lại trước khi ghi lượt ôn.');return}
 const w=lookup[id]
 if(!Engine.isCore(w)&&!Engine.isOpted(state,id)&&result!=='fail'){
  const next=queueForDay().plan[0]; if(next)choose(next.w.id,next.mode);else{resetView();render()}
  toast('Đã tự luyện kiến thức nền; không thêm vào lịch ôn.');return
 }
 const added=!Engine.isCore(w)&&!Engine.isOpted(state,id)&&result==='fail'
 if(added)Engine.enroll(state,id)
 const error=Engine.apply(state,id,m,result)
 if(error){if(added){save();resetView();render();toast('Đã đưa vào hàng ôn. '+error)}else toast(error);return}
 if(typeof recordMicroFromParent==='function')recordMicroFromParent(id,m,result);
 const c=state.records[id][m],next=session&&!session.done?(session.phase===0&&sessionRemaining()>0?queueForDay().due[0]:null):queueForDay().plan[0]
 save()
 if(session&&!session.done&&session.phase===1&&session.activeNew===id){
  if(m==='listening'&&!state.records[id]?.production&&!Engine.check(state,id,'production')){choose(id,'production');toast('Đã ghi kết quả nghe. Tiếp tục tự dịch.');return}
  if(m==='production'&&!state.records[id]?.listening&&!Engine.check(state,id,'listening')){choose(id,'listening');toast('Đã ghi kết quả dịch. Tiếp tục tự nghe.');return}
  sessionNew();toast('Đã ghi kết quả.');return
 }
 if(next)choose(next.w.id,next.mode)
 else if(session&&!session.done){resetView();render()}else{resetView();location.hash='tien-do'}
 toast(!persisted?'Chưa lưu được. Hãy xuất hồ sơ.':c.leech?'Đã đưa vào nhóm cần đổi cách học.':'Đã ghi nhận · Ôn lại '+new Date(c.due).toLocaleDateString('vi-VN'))
}
function coreLearningSummary(items,records,seen){
 const summary={total:items.length,seenOnly:0,attempted:0,oneSkill:0,both:0,bothStreak2:0,unseen:0}
 for(const item of items){const row=records[item.id]||{},l=row.listening,p=row.production,attemptedL=Number(l?.attempts)>0,attemptedP=Number(p?.attempts)>0
  if(attemptedL||attemptedP){summary.attempted++;if(attemptedL&&attemptedP){summary.both++;if(l.streak>=2&&p.streak>=2&&!l.leech&&!p.leech)summary.bothStreak2++}else summary.oneSkill++}
  else if(seen[item.id])summary.seenOnly++;else summary.unseen++
 }return summary
}
function coreProgressPanel(){
 const summarize=(items)=>coreLearningSummary(items,state.records,localActivity.seen)
 const rows=[['Từ vựng HSK 4',summarize(db.core)],['Ngữ pháp HSK 4',summarize(db.grammarCore)]];
 const errors=new Map()
 for(const r of state.migration?.per_review_log||[])if(r.response==='fail')errors.set(r.id,(errors.get(r.id)||0)+1)
 const hard=db.core.map(w=>{
  const skills=Object.values(state.records[w.id]||{})
  return {w,n:Math.max(errors.get(w.id)||0,Object.values(state.migration?.fsrs_cards?.[w.id]||{}).reduce((n,c)=>n+(c.lapses||0),0),skills.reduce((n,c)=>n+(c.recent||[]).filter(x=>x==='fail').length,0)),leech:skills.some(c=>c.leech)}
 }).filter(x=>x.n||x.leech).sort((a,b)=>Number(b.leech)-Number(a.leech)||b.n-a.n).slice(0,8)
 return '<section class="panel stack" id="core-learning-progress"><h2>Đã học HSK 4</h2>'+rows.map(([label,s])=>'<label>'+label+' · '+s.attempted+' / '+s.total+'<progress style="display:block;width:100%" value="'+s.attempted+'" max="'+s.total+'"></progress></label>').join('')+'<small>Đã tự chấm ít nhất một lần, không đồng nghĩa đã thuộc.</small><h3>Từ hay quên</h3>'+(hard.map(({w,n,leech})=>btn('detail',zh(w.hanzi)+' · '+n+' lần'+(leech?' · tạm dừng':''),'outline',w.id)).join('')||'<small>Chưa có lượt quên.</small>')+'</section>'
}
function progress(){
 const {due,paused,second,plan,log,left,newLeft}=queueForDay()
 const stats=Engine.modes.map((k,i)=>{
  const items=Object.values(state.records).map(x=>x[k]).filter(Boolean)
  return `<div class="panel">${smallHeading(modes[i+1][1],modes[i+1][2])}<span class="stat">${items.filter(c=>c.streak>=2&&!c.leech).length}</span> mục đúng ít nhất 2 lượt liên tiếp<p class="muted">${items.length} mục đã thử · ${due.filter(o=>o.mode===k).length} đến hạn</p></div>`
 }).join('')
 const recoveryLeft=Math.max(0,3-(log.released||0))
 const pausedRows=paused.slice(0,recoveryLeft).map(({w,mode})=>`<div class="section"><div class="between">${zh(title(w))}<span>${mode==='listening'?'Nghe':'Dịch'}</span></div><p>${meaning(w)}</p><p>${w.extra?escapeHTML(w.example.zh):w.tier2.vn_trap}</p><div class="row wraprow">${hanzii(w)}${btn('resume','Đã xem lại, cho ôn tiếp','outline',mode+':'+w.id)}</div></div>`).join('')
 const dates=Object.entries(state.records).flatMap(([id,r])=>Object.entries(r).map(([m,c])=>({w:lookup[id],m,c}))).sort((a,b)=>a.c.due-b.c.due)
 return header('ChartNoAxesColumn','Hồ sơ trên thiết bị này','Tiến độ học tập',btn('settings',I('Settings')+'Giới hạn và sao lưu','outline'))+`<div class="stack">
 ${typeof Course!=='undefined'&&typeof Course.completed==='function'?`<div class="panel stack" id="course-progress-badge"><strong>${Course.completed()}/77 bài xong</strong><small>Bài đã xong là tiến độ bài học; mục đã tự chấm không đồng nghĩa đã thuộc.</small></div>`:''}${coreProgressPanel()}<p class="study-note">Mục là từ hoặc điểm ngữ pháp duy nhất; lượt là một kỹ năng nghe hoặc dịch đến hạn. Một mục có thể có hai lượt.</p><details class="panel"><summary>Lịch ôn và chi tiết kỹ năng</summary><div class="panel stack"><div class="between wraprow"><div><h2>Hôm nay · ${log.count}/${state.daily_review_cap} lượt</h2><p class="muted">${log.introduced.length}/${state.daily_new_cap} mục mới · ${due.length} lượt ôn đến hạn · ${second.length} kỹ năng chưa thử</p></div>
 ${plan.length?btn('practice','Học tiếp · '+plan.length+' lượt','primary',plan[0].mode+':'+plan[0].w.id):'<strong class="good">Đã xong phiên hôm nay</strong>'}</div>
 <p>Ôn mục quá hạn trước, sau đó học mới theo bài. ${due.length>left?`${due.length-left} lượt đến hạn sẽ được giữ lại cho ngày sau.`:'Bạn có thể tự luyện thêm mà không đổi lịch.'}</p>
 <small>Nghe và dịch có lịch riêng. Từ HSK 1–3 được thêm khi bạn trả lời sai hoặc chọn đưa vào ôn.</small></div>
 <div class="grid">${stats}</div></details>
 <div class="panel"><h2>Cần đổi cách học · ${paused.length}</h2><p class="muted">Tạm ngưng kỹ năng khi sai 4 lần liên tiếp hoặc sai ít nhất 3 trong 6 lượt gần nhất. Lượt dùng gợi ý được theo dõi riêng. Mỗi ngày khôi phục tối đa 3 kỹ năng (${recoveryLeft} lượt còn lại); mục khác vẫn được giữ trong danh sách tạm dừng.</p>${pausedRows}</div>
 <details class="panel"><summary>Lịch từng kỹ năng · ${dates.length}</summary>${dates.map(({w,m,c})=>`<p>${zh(title(w))} · ${m==='listening'?'Nghe':'Dịch'} · ${c.correct}/${c.attempts} đúng · ${c.leech?'Đang tạm dừng':new Date(c.due).toLocaleString('vi-VN')}</p>`).join('')}</details>
 </div>`
}
function backupControls(){
 return `<div class="stack"><h3>Sao lưu tiến độ</h3><p class="muted">Hồ sơ chỉ lưu trong trình duyệt này. Tệp JSON gồm lịch ôn, kết quả nghe/dịch, cài đặt, dấu trang, mục đã thêm vào ôn, các mục đã duyệt, trạng thái FSRS và nhật ký lượt ôn thực tế. Không tạo nhật ký giả từ dữ liệu cũ. Để chuyển cả tiến độ bài học và nháp, hãy xuất thêm tệp bên dưới.</p><div class="row wraprow">${btn('export',I('Download')+'Xuất hồ sơ','outline')}${btn('import',I('Upload')+'Nhập hồ sơ','outline')}</div><h3>Sao lưu nháp riêng</h3><p class="muted">Gồm bài đang học, bài đã xong, từ “Đã biết”, nháp điền từ và viết cuối bài, nháp ngữ cảnh, nháp viết và mục đã xem. Khi nhập, ưu tiên bài đang học và nội dung đã có trên máy này. Không thay đổi FSRS.</p><div class="row wraprow">${btn('practice-export','Xuất nháp & mục đã xem','outline')}${btn('practice-import','Nhập nháp & mục đã xem','outline')}<input type="file" id="practiceImporter" accept=".json,application/json" hidden></div></div>`
}
function settings(){
 modal('Cài đặt & Thông tin',`<div class="stack">
 <p class="muted">Mỗi tuần, hãy xuất cả hồ sơ và bản sao lưu nháp để giữ lịch ôn và tiến độ bài học.</p><label class="between">Giao diện<select id="theme-choice">${opts([['auto','Theo thiết bị'],['light','Sáng'],['dark','Tối']],theme)}</select></label>
 <label class="between">Âm phản hồi<input type="checkbox" id="effects" ${effects?'checked':''}></label><div class="between">Tốc độ đọc ${rateSelect()}</div>
 <label class="between">Tổng lượt tối đa mỗi ngày<input id="cap" type="number" min="1" max="200" value="${state.daily_review_cap}"></label>
 <div class="row wraprow">${btn('cap-preset','Nhẹ · 35','outline',35)}${btn('cap-preset','Chuẩn · 60','outline',60)}${btn('cap-preset','Tăng tốc · 80','outline',80)}</div>
 <small>Hồ sơ mới có 6 mục mới trong trần 60 lượt/ngày, phiên học ưu tiên 25 phút. Cài đặt hồ sơ cũ vẫn được giữ; các mức trên chỉ là trần tự chọn, không bảo đảm số mục học hoặc tỷ lệ nhớ.</small>
 <label class="between">Mục mới mỗi ngày<input id="newcap" type="number" min="0" max="50" value="${state.daily_new_cap}"></label>
 <small>Trần tính cả lượt học mới và ôn lại nghe/dịch, theo ngày trên thiết bị. Đặt mục mới bằng 0 để chỉ ôn. FSRS-7 mục tiêu nhớ 90%.</small>
 ${btn('limits','Lưu giới hạn','primary')}<span id="limitsNote" class="bad"></span>
 ${backupControls()}${'<div class="row wraprow">'+btn('grammar-export','Xuất tiến độ nhóm nhỏ','outline')+btn('grammar-import','Nhập tiến độ nhóm nhỏ','outline')+'<input type="file" id="grammarImporter" accept=".json,application/json" hidden></div>'}${btn('refresh',I('RefreshCw')+'Tải lại phiên bản mới nhất','outline')}
 <small>Hanzi Lab · v1.5 · Khi chưa có MP3, ứng dụng dùng giọng tiếng Trung của thiết bị nếu có.</small></div>`)
}
function exportProfile(){
 const a=document.createElement('a')
 const url=URL.createObjectURL(new Blob([JSON.stringify(state,null,2)],{type:'application/json'}))
 a.download='learner_state.json';a.href=url;document.body.append(a);a.click();a.remove()
 setTimeout(()=>URL.revokeObjectURL(url),3500)
}
function exportStoredProfile(){
 let raw=rawStorageBackup
 try{const x=localStorage.getItem(storageKey);if(x!==null)raw=x}catch{}
 if(raw===null||raw===undefined){toast('Không tìm được bản lưu gốc.');return}
 const a=document.createElement('a'),url=URL.createObjectURL(new Blob([raw],{type:'application/json'}))
 a.download='learner_state_stored_original.json';a.href=url;document.body.append(a);a.click();a.remove()
 setTimeout(()=>URL.revokeObjectURL(url),3500)
}
// Separate portable practice backup: never contains the FSRS learner profile.
const practiceWritingKey='hanzi-lab:writing-drafts:v1';let practiceStaged=null
const practiceWritingIds=()=>new Set(activeDrills().filter(d=>d.kind==='audit_probe').map(d=>d.id))
const plainMap=x=>!!x&&typeof x==='object'&&!Array.isArray(x)
// Optional v1 fields. Only the 77 known course packs may address storage keys.
const practiceCourseKey='hanzi-lab:course-v14'
const coursePackIds=new Set(HS.contexts.map(p=>p.pack_id))
function checkCourse(value){
 const lesson=n=>Number.isInteger(n)&&n>=0&&n<HS.contexts.length
 const core=id=>typeof id==='string'&&catalog.get(id)?.hsk30_level===4
 if(!plainMap(value)||Object.keys(value).some(k=>!['index','done','skipped'].includes(k)))throw Error('Sai tiến độ bài học')
 if(Object.hasOwn(value,'index')&&!lesson(value.index))throw Error('Sai bài đang học')
 for(const [k,valid] of [['done',lesson],['skipped',core]]){
  if(Object.hasOwn(value,k)&&(!Array.isArray(value[k])||!value[k].every(valid)))throw Error('Sai danh sách bài hoặc từ')
 }
 return value
}
function checkCourseDraft(value){
 if(!plainMap(value)||Object.entries(value).some(([k,v])=>!['blank','write'].includes(k)||typeof v!=='string'))throw Error('Sai nháp cuối bài')
 return value
}
function validatePracticeBackup(value){
 if(!plainMap(value)||value.schema!=='hanzi-lab-practice-backup'||value.version!==1)throw Error('Sai định dạng nháp')
 const out={schema:value.schema,version:1,seen:Object.create(null),contextDrafts:Object.create(null),writingDrafts:Object.create(null)}
 for(const field of ['seen','contextDrafts','writingDrafts'])if(!plainMap(value[field]))throw Error('Thiếu nhóm nháp')
 const packIds=new Set(talkPacks.map(p=>p.pack_id).filter(Boolean)),writeIds=practiceWritingIds()
 for(const [id,date] of Object.entries(value.seen)){
  if(!known.has(id)||typeof date!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(date)||!Number.isFinite(Date.parse(date))||new Date(date+'T00:00:00Z').toISOString().slice(0,10)!==date||date>todayKey())throw Error('Ngày hoặc ID không phù hợp')
  out.seen[id]=date
 }
 for(const [field,ids] of [['contextDrafts',packIds],['writingDrafts',writeIds]])for(const [id,txt] of Object.entries(value[field])){if(!ids.has(id)||typeof txt!=='string'||txt.length>50000)throw Error('Nháp hoặc ID không phù hợp');out[field][id]=txt}
 if(Object.hasOwn(value,'d02Drafts')){
  if(!window.HanziD02)throw Error('Chưa tải được bài luyện tình huống')
  out.d02Drafts=window.HanziD02.validate(value.d02Drafts)
 }
 if(Object.hasOwn(value,'course'))out.course=checkCourse(value.course)
 out.courseDrafts=Object.create(null)
 if(Object.hasOwn(value,'courseDrafts')){
  if(!plainMap(value.courseDrafts))throw Error('Sai nhóm nháp cuối bài')
  for(const [id,d] of Object.entries(value.courseDrafts)){
   if(!coursePackIds.has(id))throw Error('Sai ID bài học')
   out.courseDrafts[id]=checkCourseDraft(d)
  }
 }
 return out
}
function readPracticeWriting(){
 const raw=JSON.parse(localStorage.getItem(practiceWritingKey)||'{}');if(!plainMap(raw))throw Error('Nháp viết không hợp lệ')
 const out=Object.create(null),ids=practiceWritingIds();for(const [id,txt] of Object.entries(raw)){if(!ids.has(id)||typeof txt!=='string'||txt.length>50000)throw Error('Nháp viết không hợp lệ');out[id]=txt}
 for(const [id,txt] of Object.entries(window.__hanziWritingDrafts?.pending||{})){if(!ids.has(id)||typeof txt!=='string'||txt.length>50000)throw Error('Nháp chưa lưu không hợp lệ');if(txt)out[id]=txt;else delete out[id]}
 return out
}
function practiceBackupSnapshot(){
 let activity=localActivity,writing=window.__hanziWritingDrafts?.values||{};let partial=false
 try{activity=mergedActivity(localStorage.getItem(activityStorageKey))}catch{partial=true}
 try{writing=readPracticeWriting()}catch{partial=true}
 const data=validatePracticeBackup({schema:'hanzi-lab-practice-backup',version:1,seen:activity.seen,contextDrafts:activity.drafts,writingDrafts:writing})
 try{
  const raw=localStorage.getItem(practiceCourseKey)
  if(raw!==null)data.course=checkCourse(JSON.parse(raw))
 }catch{partial=true}
 for(const id of coursePackIds){
  try{
   const raw=localStorage.getItem(practiceCourseKey+':'+id)
   if(raw!==null)data.courseDrafts[id]=checkCourseDraft(JSON.parse(raw))
  }catch{partial=true}
 }
 try{
  const drafts=window.HanziD02?.snapshot()
  if(drafts&&Object.keys(drafts).length)data.d02Drafts=drafts
 }catch{partial=true}
 return {...data,partial}
}
function exportPracticeBackup(){
 try{const data=practiceBackupSnapshot(),a=document.createElement('a'),url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));a.download='hanzi_lab_practice_backup.json';a.href=url;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),3500);if(data.partial)toast('Bản sao lưu chưa đầy đủ. Hãy giữ dữ liệu trên máy và thử lại.')}catch{toast('Chưa thể xuất nháp. Hãy sao chép nháp đang làm trước khi đóng trang.')}
}
function mergeCourseBackup(backup,result){
 // Read again at confirmation, since a different tab may have saved during preview.
 function store(key,raw,value){
  const bytes=JSON.stringify(value)
  if(localStorage.getItem(key)!==raw)throw Error('Dữ liệu vừa thay đổi')
  localStorage.setItem(key,bytes)
  if(localStorage.getItem(key)!==bytes)throw Error('Chưa lưu được')
 }
 if(backup.course){
  try{
   const raw=localStorage.getItem(practiceCourseKey)
   const local=raw===null?{}:checkCourse(JSON.parse(raw))
   const merged={...backup.course,...local}
   for(const k of ['done','skipped']){
    if(backup.course[k])merged[k]=[...new Set([...(local[k]||[]),...backup.course[k]])]
   }
   if(JSON.stringify(merged)!==JSON.stringify(local))store(practiceCourseKey,raw,merged)
   result.course=merged
  }catch{result.courseSaved=false}
 }
 for(const [id,incoming] of Object.entries(backup.courseDrafts)){
  try{
   const key=practiceCourseKey+':'+id,raw=localStorage.getItem(key)
   const local=raw===null?{}:checkCourseDraft(JSON.parse(raw))
   let added=false,conflict=false
   for(const [field,text] of Object.entries(incoming)){
    if(local[field]){
     if(text&&local[field]!==text)conflict=true
    }else if(text||!Object.hasOwn(local,field)){
     local[field]=text;added=true
    }
   }
   if(conflict)result.conflicts++
   if(added){store(key,raw,local);result.courseDraftsAdded++}
  }catch{result.courseSaved=false}
 }
}
function applyPracticeBackup(input){
 const backup=validatePracticeBackup(input),result={d02Added:0,d02Saved:true,contextSaved:true,writingSaved:true,courseSaved:true,courseDraftsAdded:0,conflicts:0,seenAdded:0,contextAdded:0,writingAdded:0};
 function fillMissing(target,incoming,field){for(const [id,txt] of Object.entries(incoming)){if(!txt)continue;if(target[id]&&target[id]!==txt){result.conflicts++;continue}if(!target[id]){target[id]=txt;result[field]++}}}
 try{
  const activity=mergedActivity(localStorage.getItem(activityStorageKey));for(const [id,date] of Object.entries(backup.seen))if(!activity.seen[id]||activity.seen[id]<date){activity.seen[id]=date;result.seenAdded++}
  fillMissing(activity.drafts,backup.contextDrafts,'contextAdded');const bytes=JSON.stringify(activity);localStorage.setItem(activityStorageKey,bytes);if(localStorage.getItem(activityStorageKey)!==bytes)throw Error('not persisted');localActivity=activity;activityPending={seen:{},drafts:{}}
 }catch{result.contextSaved=false;result.contextAdded=0;result.seenAdded=0}
 try{const writing=readPracticeWriting();fillMissing(writing,backup.writingDrafts,'writingAdded');const bytes=JSON.stringify(writing);localStorage.setItem(practiceWritingKey,bytes);if(localStorage.getItem(practiceWritingKey)!==bytes)throw Error('not persisted');if(window.__hanziWritingDrafts){window.__hanziWritingDrafts.values=writing;window.__hanziWritingDrafts.pending=Object.create(null);window.__hanziWritingDrafts.unsaved=false}}catch{result.writingSaved=false;result.writingAdded=0}
 mergeCourseBackup(backup,result)
 if(backup.d02Drafts)window.HanziD02.restore(backup.d02Drafts,result)
 return result
}
async function importPracticeBackup(file){
 if(!file)return;practiceStaged=null
 try{
  if(file.size>20*1024*1024)throw Error('Tệp quá lớn')
  const data=JSON.parse(await file.text())
  practiceStaged=validatePracticeBackup(data)
  const b=practiceStaged,c=b.course
  modal('Nhập nháp riêng',`<div class="stack">
   <p>Tệp có ${Object.keys(b.contextDrafts).length} nháp ngữ cảnh, ${Object.keys(b.writingDrafts).length} nháp viết, ${Object.keys(b.seen).length} mục đã xem và ${Object.keys(b.courseDrafts).length} nháp cuối bài. ${b.d02Drafts?Object.keys(b.d02Drafts).length+' nháp tình huống.':''}</p>
   ${c?'<p>'+(c.index===undefined?'':'Đang học bài '+(c.index+1)+'. ')+(c.done?.length||0)+' bài đã xong, '+(c.skipped?.length||0)+' từ “Đã biết”.</p>':''}
   ${data.partial?'<p class="bad">Tệp sao lưu này chưa đầy đủ.</p>':''}
   <p>Gộp bài đã xong và từ “Đã biết”. Giữ bài đang học trên máy này nếu đã chọn. Chỉ điền phần nháp còn trống. Lịch FSRS không thay đổi.</p>
   ${btn('practice-accept','Nhập và giữ nháp đang có','primary')}${btn('close','Hủy','outline')}</div>`)
 }catch{modal('Không thể nhập nháp','Tệp không đúng định dạng hoặc có ID không phù hợp. Bản lưu hiện tại không bị thay đổi.')}
}
function acceptPracticeBackup(){
 if(!practiceStaged)return
 const r=applyPracticeBackup(practiceStaged);practiceStaged=null
 const update=r.course||r.courseDraftsAdded||r.d02Added
 const busy=session&&!session.done
 if(update&&!busy&&typeof Course!=='undefined'){
  if(r.course)Course.restoreProgress(r.course)
  if(page==='bai-hoc'||(page==='hoc'&&!freeMode&&!sessionDrill))render()
 }
 modal('Kết quả nhập nháp',`<div class="stack">
  <p>Đã bổ sung ${r.contextAdded} nháp ngữ cảnh, ${r.writingAdded} nháp viết, ${r.seenAdded} mục đã xem và ${r.courseDraftsAdded} nháp cuối bài. ${r.d02Added?r.d02Added+' nháp tình huống. ':''}Giữ nguyên ${r.conflicts} nháp xung đột.</p>
  ${r.course?'<p>Trên máy hiện có '+(r.course.done?.length||0)+'/77 bài đã xong và '+(r.course.skipped?.length||0)+' từ “Đã biết”.</p>':''}
  ${busy&&update?'<p>Sau khi kết thúc phiên, tải lại trang để cập nhật bài học.</p>':''}
  ${!r.d02Saved||!r.courseSaved||!r.contextSaved||!r.writingSaved?'<p class="bad">Có phần chưa lưu được. Giữ tệp gốc và thử nhập lại khi bộ nhớ sẵn sàng.</p>':''}
  <p>Lịch FSRS không thay đổi.</p>${btn('close','Đóng','outline')}</div>`)
}
function readProfile(text,legacy=false){
 const backup=Engine.parse(JSON.parse(text),known,new Set(catalog.keys()),legacy)
 for(const [id,r] of Object.entries(backup.reviews)){
  if(!catalog.get(id).normalized_pinyin.includes(r.py))throw Error('Sai cách đọc HSK')
 }
 for(const k of [backup.id,...backup.saved,...backup.enrolled,...Object.keys(backup.records)]){
  if(pending.has(k)&&!aiReady(k)&&!backup.reviews[k])throw Error('Thiếu quyết định duyệt.')
 }
 return backup
}
async function importProfile(file){
 if(!file)return
 staged=null
 try{
  if(file.size>20*1024*1024)throw Error()
  staged=readProfile(await file.text());stagedAgainst=localStorage.getItem(storageKey)
  modal('Xác nhận khôi phục',`<div class="stack"><p>Tệp có ${Object.keys(staged.records).length} mục đã học, ${staged.saved.length} dấu trang và ${Object.keys(staged.reviews).length} mục đã duyệt.</p><p>Nhập tệp sẽ thay thế hồ sơ đang dùng trên trình duyệt này.</p>${btn('export','Sao lưu hồ sơ hiện tại','outline')}${btn('accept','Thay thế hồ sơ','primary')}${btn('close','Hủy','outline')}</div>`)
 }catch{modal('Không thể nhập',`Hồ sơ không hợp lệ hoặc khác phiên bản. Dữ liệu hiện tại được giữ nguyên.`)}
}
function acceptBackup(){
 if(!staged)return
 try{
  if(localStorage.getItem(storageKey)!==stagedAgainst){staged=null;flagStudyConflict();modal('Hồ sơ đã thay đổi','Tab khác đã cập nhật hồ sơ sau khi bạn xem tệp nhập. Hãy sao lưu bản mới và chọn tệp nhập lại; không ghi đè tự động.');return}
  const raw=JSON.stringify(staged);localStorage.setItem(storageKey,raw);if(localStorage.getItem(storageKey)!==raw)throw Error('not persisted');lastStudyRaw=raw
 }catch{modal('Không lưu được','Bộ nhớ trình duyệt chưa sẵn sàng. Hồ sơ cũ vẫn được giữ nguyên.');return}
 storageError=false;storageConflict=false;unsavedProgress=false;persisted=true;rawStorageBackup=null;location.reload()
}
function report(){
 const s=HS.info.stats
 const checked=HS.queue.filter(x=>state.reviews[x.id]).length
 const reviewSummary=HS.v09?.summary||{}
 const core=HS.words.filter(Engine.isCore),corePending=core.filter(w=>!active(w)).length
 const aiResolved=core.filter(w=>w.status==='pending'&&aiReady(w.id)).length,viCount=core.filter(w=>effective(w).example.vi).length,hsk4Grammar=db.grammar.filter(Engine.isCore).length
 return header('FlaskConical','HSK 3.0 · 11/2025','Kiểm thử dữ liệu · v1.5',btn('audit',I('RefreshCw')+'Kiểm tra lại','outline'))+`<div class="stack"><div class="grid">${[['Mục HSK',s.total],['HSK4 trọng tâm',core.length],['HSK4 chưa có thẻ',corePending],['Tất cả chưa có thẻ',HS.words.filter(w=>!active(w)).length],['HSK4 đã bổ sung nghĩa AI',aiResolved],['Ví dụ HSK4 có tiếng Việt',viCount],['Ngữ pháp HSK4',hsk4Grammar],['Ghép nguồn gốc',s.matched],['Đã duyệt trên máy',checked]].map(([label,n])=>`<div class="panel"><strong class="stat">${n}</strong>${label}</div>`).join('')}</div>
 <div class="panel stack"><h2>Hanzi Lab v1.5</h2><a href="kiem-tra-hien-thi.html" target="_blank" rel="noopener">Thử giao diện ở 390 và 1.280 px</a><p>20 chủ đề nói, 44 bài kể lại với câu hỏi phụ và 46 bài viết. Ngữ liệu chưa được người bản ngữ duyệt.</p><a class="btn outline" download href="hsk/v13_context_packs.json">77 gói ngữ cảnh v1.3</a><h2>Báo cáo chi tiết trong ZIP · v1.2 – Bản vá kiểm định 30 ngày</h2><p>88 câu đọc mới đã xáo vị trí đáp án; 77 gói nghe mù không lộ chữ; sửa phản hồi khi nhập lại, bài viết và 7 nhóm ngữ pháp. Không thay FSRS hoặc hồ sơ cũ.</p><p>Tier2: ${HS.v10?.summary?.tier2_complete??0}/1.000 từ; độ phủ HSK4 duy nhất trong văn bản: ${HS.v12?.summary?.hsk4_unique_context??HS.v11?.summary?.hsk4_unique_context??HS.v10?.summary?.hsk4_unique_context??0}; chữ dễ nhầm: ${HS.v10?.summary?.lookalike_chars??0}. Các chỉ số là độ phủ dữ liệu, không phải điểm học viên. 22 âm theo cụm, 32 nhãn thanh đã tách, 46 câu kiểm tra ngữ cảnh bổ sung; chưa duyệt bản ngữ.</p><div class="row wraprow"></div><h3>Nền v0.6–v0.9</h3><p>FSRS-7 (ts-fsrs 6.0.1) cả hai kỹ năng, mục tiêu nhớ 90%; preset 35/60/80, hồ sơ mới 60. Không dùng dữ liệu mô phỏng để tạo lịch học. .</p>
 <p>${escapeHTML(reviewSummary.overview||'Dữ liệu được rà soát độc lập bằng AI; không có xác nhận bản ngữ.')}</p>
 <p>Chưa duyệt bản ngữ. Những trường còn thiếu/mâu thuẫn được giữ giá trị gốc hoặc null và đưa vào needs_review.</p>
 <div class="row wraprow"><a class="btn outline" download href="hsk/needs_review.json">Danh sách cần duyệt</a></div>
 <h3>Xuất gói học sang công cụ khác · snapshot 12 gói v0.9</h3><p>Hai JSON là hợp đồng xuất thử một chiều, chưa xác nhận nhập trực tiếp do chưa có schema/ứng dụng đích.</p><div class="row wraprow"><a class="btn outline" download href="hsk/SCT2_sample.json">SCT2 mẫu</a><a class="btn outline" download href="hsk/Listening4_sample.json">App nghe 4 bước mẫu</a><a class="btn outline" download href="hsk/SCT2_all.json">SCT2 toàn bộ</a><a class="btn outline" download href="hsk/Listening4_all.json">App nghe toàn bộ</a></div></div>
 <div class="panel stack"><h2>Đối chiếu dữ liệu đã nạp</h2>${[
 ['Tách đúng HSK4 và nền',core.length===1000&&HS.words.length-core.length===1000],
 ['ID riêng biệt',catalog.size===2000&&new Set(HS.words.map(r=>r.source_id)).size===2000],
 ['Liên kết chữ Hán',HS.words.every(r=>r.hanzi_ids.map(id=>characters.get(id)?.char||'?').join('')===r.hanzi)],
 ['Hàng đợi đầy đủ',HS.words.every(r=>(r.status==='pending')===pending.has(r.id))&&pending.size===s.pending],
 ['Đủ ví dụ theo từng mục',HS.words.every(r=>r.example.zh.includes(r.hanzi))],
 ['Tách đúng ba cách đọc của 得',new Set(HS.words.filter(w=>w.hanzi==='得').map(w=>w.pinyin)).size===3],
 ['Giữ tiến độ từ ID gốc',db.words.every(w=>catalog.get(w.id)?.hanzi===w.hanzi)],
 ['Kiểm định mù 1.000 câu',Object.keys(HS.v09?.blind||{}).length===1000],
 ['Gói hội thoại/văn bản: token khớp',HS.contexts?.length>=12&&HS.contexts.every(p=>p.items.every(l=>l.tokens.map(t=>t.t).join('')===l.zh))]
 ].map(([name,ok])=>`<div class="between">${name}<strong class="${ok?'good':'bad'}">${ok?'Đạt':'Kiểm tra lại'}</strong></div>`).join('')}</div>
 <div class="panel stack"><h2>Độ phủ nguồn</h2><p>${s.chars_hv}/${s.chars} chữ có âm Hán Việt. ${s.words_hv} mục có âm ghép gợi ý, ${s.hv_crosschecked} mục khớp hai nguồn ở cấp chữ. ${s.freq}/2.000 mục có tần suất SUBTLEX-CH.</p>
 <p>Dữ liệu nền giữ nguyên; lớp v0.5 là nghĩa và bản dịch AI, chưa được người bản ngữ hoặc giáo viên xác minh độc lập.</p><div class="row wraprow">${btn('queue','Mở hàng đợi','primary')}<a class="btn outline" download href="hsk/ambiguity_queue.json">Tải hàng đợi gốc</a></div>
 <details open><summary>Mô phỏng lịch cố định v0.5 · 365 ngày (lịch cũ)</summary>
 <p>Trong kiểm định lịch cố định cũ, trần 35 lượt tính cả học mới lẫn ôn hai kỹ năng. Kết quả giả lập, không phải tiến độ thực của bạn. Thử như cấu hình v0.5, không phản ánh tốc độ FSRS hiện tại.</p>
 ${(HS.v05?.simulation?.groups||[]).filter(r=>r.N===1000&&['random85','pause85','perfect'].includes(r.scenario)&&[2,5,8].includes(r.maxNew)&&!r.adaptive&&r.recoveryEnabled).map(r=>`<p><strong>${r.scenario==='perfect'?'Nhớ 100%':r.scenario==='pause85'?'85% + nghỉ 5 ngày':'85% đúng'} · ${r.maxNew} mới/ngày</strong><br>Mở trung bình ${(r.vocabOpened||r.introduced).mean}/1.000 từ · Đỉnh tồn ${r.peakBacklogAfter.max} · Trung bình ${r.dayAtCap.mean} ngày chạm trần · ${r.runs} kịch bản seed.</p>`).join('')}
 <p><strong>Ghép thật 1.000 từ + 94 bài ngữ pháp, 85% đúng và nghỉ 5 ngày</strong></p>
 ${(HS.v05?.mixed_simulation?.groups||[]).filter(r=>r.N===1094&&r.scenario==='pause85'&&[2,5,8].includes(r.maxNew)).map(r=>`<p>${r.maxNew} mới/ngày: mở trung bình ${r.vocabOpened.mean} từ + ${r.grammarOpened.mean} bài ngữ pháp; tồn đỉnh ${r.peakBacklogAfter.max} lượt; ${r.dayAtCap.mean} ngày chạm trần.</p>`).join('')}
 <p> </p></details>
 <details><summary>Rà nghĩa Việt tự động</summary><p>Đã rà tập 904 mục ghép nguồn; dấu hiệu cần xem lại không mặc nhiên là lỗi. Các nghĩa AI vẫn còn cần người duyệt.</p><p> </p></details>
 <details><summary>Mô phỏng lịch v0.3</summary><p>Chạy trên hồ sơ trống, 2 mục mới/ngày, tối đa 35 lượt. Kịch bản nghỉ 5 ngày dùng xác suất đúng 85%. Mục cần đổi cách học tạm ngưng đến khi tự xem lại.</p>${HS.simulation.map(r=>`<p>${r.N} mục · ${r.days} ngày · ${r.alternating?'Đúng sai xen kẽ':'Nghỉ 5 ngày'} · Đã thử ${r.started} mục · Đỉnh ${r.peak} lượt/ngày · ${r.paused} kỹ năng tạm dừng · ${r.backlog} lượt ôn còn chờ.</p>`).join('')}</details>
 ${sourceInfo()}</div><details class="panel"><summary>Bài học công xưởng · Kiểm tra mẫu v0.2 trước nâng cấp</summary>${oldAudit()}</details></div>`
}
