#!/usr/bin/env python3
"""Apply fsrs_web replacements to a chosen checkout. Root runs this only after reviewing.
Checks all anchors before writing. Never edits the live Site by itself."""
from pathlib import Path
import sys,re,shutil
root=Path(__file__).resolve().parent
if len(sys.argv)!=2:raise SystemExit('usage: patch-existing.py /path/to/checkout-or-staging-copy')
target=Path(sys.argv[1]).resolve()
dist=target/'dist'
index=(dist/'index.html').read_text()
app=(dist/'app.js').read_text()
lib=(dist/'library.js').read_text()
def one(s,a,b,tag):
 c=s.count(a)
 if c!=1:raise SystemExit(f'{tag}: expected one exact anchor, found {c}. No files edited; merge manually.')
 return s.replace(a,b,1)
def once_re(s,pat,repl,tag):
 result,n=re.subn(pat,repl,s)
 if n!=1:raise SystemExit(f'{tag}: expected one anchor, found {n}. No files edited; merge manually.')
 return result
# index classic vendor -> scheduler -> book/library -> async boot, never app directly.
index=once_re(index,r'(<script src="scheduler\.js(?:\?v=[a-f0-9]{12})?"></script>)',r'<script src="vendor-fsrs-6.0.1.js"></script>\1','index vendor')
index=once_re(index,r'<script src="app\.js(?:\?v=[a-f0-9]{12})?"></script>','<script src="fsrs-boot.js"></script>','index boot')
# App boot reads profile but retains failed source raw bytes. save atomically
# replaces storage only if browser accepts; no fake successful-save state.
app=one(app,"let storageError=false\ntry{\n const raw=localStorage.getItem(storageKey)\n if(raw)state=readProfile(raw,true)\n}catch{persisted=false;storageError=true}","""let storageError=false,unsavedProgress=false,rawStorageBackup=null
try{
 const raw=localStorage.getItem(storageKey)
 rawStorageBackup=raw
 if(raw)state=readProfile(raw,true)
}catch{persisted=false;storageError=true}""",'app storage initialization')
app=one(app,"function save(){if(storageError)return false;try{localStorage.setItem(storageKey,JSON.stringify(state));persisted=true;return true}catch{persisted=false;return false}}","""function updateStorageWarning(){
 let warning=document.getElementById?.('storage-warning')
 if(persisted&&!storageError&&!unsavedProgress){warning?.remove();return}
 if(!warning){
  warning=document.createElement('section');warning.id='storage-warning';warning.className='wrap panel stack';warning.setAttribute('role','alert')
  main.before(warning)
 }
 warning.textContent=storageError?'Không đọc được hồ sơ cũ. Bản lưu trước vẫn được giữ nguyên; hãy xuất bản gốc để sao lưu.':'Bộ nhớ trình duyệt không lưu được tiến độ mới. Bản lưu trước không bị ghi đè. Xuất hồ sơ hiện tại trước khi tải lại hoặc đóng trang.'
 const exportCurrent=document.createElement('button');exportCurrent.dataset.action='export';exportCurrent.className='btn outline';exportCurrent.textContent='Xuất hồ sơ đang học';warning.append(exportCurrent)
 const exportOld=document.createElement('button');exportOld.dataset.action='export-stored';exportOld.className='btn outline';exportOld.textContent='Xuất bản lưu gốc';warning.append(exportOld)
}
function save(){
 if(storageError){persisted=false;unsavedProgress=true;updateStorageWarning();return false}
 try{
  localStorage.setItem(storageKey,JSON.stringify(state));persisted=true;unsavedProgress=false;rawStorageBackup=null;updateStorageWarning();return true
 }catch{persisted=false;unsavedProgress=true;updateStorageWarning();return false}
}
window.addEventListener('beforeunload',e=>{if(unsavedProgress||storageError){e.preventDefault();e.returnValue=''}})""",'app storage guard')
app=one(app," case 'limits':{"," case 'cap-preset':{const n=Number(v);if([35,60,80].includes(n)&&$('#cap'))$('#cap').value=String(n);return}\n case 'limits':{",'app cap preset')
app=one(app," state.daily_review_cap=a;state.daily_new_cap=n;save();dlg.close();toast(persisted?'Đã lưu giới hạn':'Chưa lưu được');break}"," const issue=Engine.configureLimits(state,a,n);if(issue){$('#limitsNote').textContent=issue;return}save();dlg.close();toast(persisted?'Đã lưu giới hạn':'Chưa lưu được. Hãy xuất hồ sơ.');break}",'app preset persistence')
app=one(app," case 'export':exportProfile();return"," case 'export':exportProfile();return\n case 'export-stored':exportStoredProfile();return",'app original backup')
app=one(app,"$('.tools button').innerHTML=I('Settings')\nrender()","$('.tools button').innerHTML=I('Settings')\nrender()\nupdateStorageWarning()",'app initial warning')
# Targeted library changes; do not overwrite later user features elsewhere.
lib=one(lib,'</span> mục thành thạo<p class="muted">','</span> mục đúng ít nhất 2 lượt liên tiếp<p class="muted">','library stats wording')
lib=one(lib,'<small>Lịch 1 · 3 · 7 · 14 · 30 · 60 · 120 ngày. Mỗi kỹ năng được tính riêng. HSK 4 là nhóm học mới mặc định, xen 1 bài ngữ pháp sau 5 từ mới theo thứ tự ưu tiên; HSK 1–3 chỉ vào lịch khi sai, đã học hoặc được thêm thủ công. Hai lần tự làm đúng theo lịch được tính là thành thạo.</small>', '<small>FSRS-7 · mục tiêu nhớ 90% (tham số của bộ xếp lịch, không bảo đảm kết quả nhớ thực). Mỗi mục học cả nghe và dịch độc lập. HSK 4 là nhóm chính, xen 1 bài ngữ pháp sau 5 từ mới; HSK 1–3 chỉ vào lịch khi sai, đã học hoặc được thêm thủ công. Tiến độ cũ giữ hạn ôn đến lần trả lời thật tiếp theo. Số lượt đúng liên tiếp không đồng nghĩa thành thạo.</small>','library FSRS explanation')
lib=one(lib,'Tệp JSON gồm lịch ôn, kết quả theo kỹ năng, cài đặt, dấu trang, mục đã thêm vào ôn và các mục đã duyệt.', 'Tệp JSON gồm lịch ôn, kết quả nghe/dịch, cài đặt, dấu trang, mục đã thêm vào ôn, các mục đã duyệt, trạng thái FSRS và nhật ký lượt ôn thực tế. Không tạo nhật ký giả từ dữ liệu cũ.','library backup details')
lib=one(lib,'<label class="between">Tổng lượt tối đa mỗi ngày<input id="cap" type="number" min="1" max="200" value="${state.daily_review_cap}"></label>', '''<label class="between">Tổng lượt tối đa mỗi ngày<input id="cap" type="number" min="1" max="200" value="${state.daily_review_cap}"></label>
 <div class="row wraprow">${btn('cap-preset','Nhẹ · 35','outline',35)}${btn('cap-preset','Chuẩn · 60','outline',60)}${btn('cap-preset','Tăng tốc · 80','outline',80)}</div>
 <small>Mặc định hồ sơ mới: 60 lượt/ngày. Cài đặt hồ sơ cũ vẫn được giữ; các mức trên chỉ là trần tự chọn, không bảo đảm số mục học hoặc tỷ lệ nhớ.</small>''','library cap presets')
lib=one(lib,'<small>Trần tính cả nghe và dịch, theo ngày trên thiết bị. Đặt mục mới bằng 0 để chỉ ôn.</small>', '<small>Trần tính cả lượt học mới và ôn lại nghe/dịch, theo ngày trên thiết bị. Đặt mục mới bằng 0 để chỉ ôn. FSRS-7 mục tiêu nhớ 90%.</small>','library settings note')
lib=one(lib,'if(file.size>5*1024*1024)throw Error()','if(file.size>20*1024*1024)throw Error()','library import max')
lib=one(lib,' location.reload()\n}\nfunction report(){',' storageError=false;unsavedProgress=false;persisted=true;rawStorageBackup=null;location.reload()\n}\nfunction report(){','library successful explicit restore')
lib=one(lib,'function readProfile(text,legacy=false){', '''function exportStoredProfile(){
 let raw=rawStorageBackup
 try{const x=localStorage.getItem(storageKey);if(x!==null)raw=x}catch{}
 if(raw===null||raw===undefined){toast('Không tìm được bản lưu gốc.');return}
 const a=document.createElement('a'),url=URL.createObjectURL(new Blob([raw],{type:'application/json'}))
 a.download='learner_state_stored_original.json';a.href=url;document.body.append(a);a.click();a.remove()
 setTimeout(()=>URL.revokeObjectURL(url),3500)
}
function readProfile(text,legacy=false){''','library raw export')
# Historical simulation stays unchanged and visibly labelled historical, not current FSRS.
lib=one(lib,'<details open><summary>Mô phỏng tải HSK4 · 365 ngày</summary>\n <p>Trần 35 lượt tính cả học mới lẫn ôn hai kỹ năng.', '<details open><summary>Mô phỏng lịch cố định v0.5 · 365 ngày (lịch cũ)</summary>\n <p>Trong kiểm định lịch cố định cũ, trần 35 lượt tính cả học mới lẫn ôn hai kỹ năng.', 'library historical labels')
lib=one(lib,'Mặc định giữ 2 mục mới/ngày, có thể chỉnh trong cài đặt.','Thử như cấu hình v0.5, không phản ánh tốc độ FSRS hiện tại.','library historical simulation note')
# Do not stamp/set app version, which root controls with v0.7–v0.9 work.
for f in ['scheduler.js','vendor-fsrs-6.0.1.js','fsrs-boot.js']:
 shutil.copyfile(root/'dist'/f,dist/f)
(dist/'licenses').mkdir(exist_ok=True)
for f in ['ts-fsrs-6.0.1.txt','srs-kit-1.0.1.txt']:
 shutil.copyfile(root/'dist'/'licenses'/f,dist/'licenses'/f)
(dist/'index.html').write_text(index)
(dist/'app.js').write_text(app)
(dist/'library.js').write_text(lib)
print('Applied FSRS web patch. Root must run tests, update version/metadata and stamp.py on final staging checkout.')
