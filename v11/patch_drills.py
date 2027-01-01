from pathlib import Path
p=Path('dist/app.js');s=p.read_text()
def rep(old,new):
 global s
 assert s.count(old)==1,(old[:100],s.count(old))
 s=s.replace(old,new,1)
rep("case 'drill-open':selectDrill(Math.floor(Date.now()/86400000)%Math.max(1,HS.v10.drills.length));break","case 'drill-open':selectDrill(Math.floor(Date.now()/86400000)%Math.max(1,activeDrills().length));break\n case 'drill-audit':selectDrill(activeDrills().findIndex(d=>d.kind==='audit_probe'));break\n case 'drill-original':selectDrill(0);break")
start=s.index('function selectDrill(index)');end=s.index('function microGrammar(w)',start)
s=s[:start]+"""const activeDrills=()=>HS.v11?.drills?.length?HS.v11.drills:HS.v10.drills
// Closed, explicitly authored accepted forms. Never infer unseen free text is wrong.
const normalizeDrill=s=>String(s||'').normalize('NFKC').toLowerCase().replace(/[\\s，,。.!！?？；;：:、]/gu,'').trim()
function evaluateDrill(d,input){
 const normalized=normalizeDrill(input),answers=d.accepted_zh||[d.answer_zh]
 if(!normalized)return {status:'empty',message:'Hãy thử trả lời trước.'}
 const specific=Object.entries(d.feedback_by_answer||{}).find(([a])=>normalizeDrill(a)===normalized)?.[1]
 if(specific)return {...specific}
 if(answers.some(a=>normalizeDrill(a)===normalized))return {status:normalizeDrill(answers[0])===normalized?'correct':'variant',message:d.reason_vi}
 return {status:'review',message:'Chưa có câu này trong danh sách đối chiếu. Có thể đúng theo ngữ cảnh khác; không tự kết luận sai. '+d.reason_vi}
}
function selectDrill(index){const size=activeDrills().length;drillIndex=(index+size)%size;drillChoice=null;drillDraft='';drillReveal=false;drillOptions=false;sessionDrill=true}
function drillPanel(){
 const d=activeDrills()[drillIndex];if(!d)return '<p>Chưa có bài tập.</p>'
 const evaluated=evaluateDrill(d,drillChoice||drillDraft),labels={correct:'Khớp đáp án',variant:'Đáp án tương đương được chấp nhận',incorrect:'Cần sửa theo mục tiêu',review:'Cần đối chiếu thêm (không tự chấm sai)',empty:'Hãy thử trả lời trước'}
 const accepted=d.accepted_zh||[d.answer_zh],options=d.options||[]
 return '<section class="panel stack"><div class="between"><h2>Phân biệt & điền khuyết</h2>'+btn('drill-close','Về thẻ','outline')+'</div><div class="row wraprow">'+btn('drill-original','Bài phân biệt','outline')+btn('drill-audit','46 câu ngữ cảnh mới','outline')+'</div><p>'+zh(escapeHTML(d.prompt_zh),'sentence')+'</p><small>Hãy tự trả lời, không hiện đáp án trước. Nhập chữ Hán hoặc pinyin theo đề.</small><label>Trả lời <textarea id="drillDraft" rows="2" autocomplete="off" aria-label="Điền từ khuyết">'+escapeHTML(drillDraft)+'</textarea></label>'+(options.length?btn('drill-options',drillOptions?'Ẩn lựa chọn':'Cần gợi ý: mở lựa chọn','outline')+(drillOptions?'<div class="row wraprow">'+options.map(x=>btn('drill-choice',zh(escapeHTML(x)),drillChoice===x?'primary':'outline',x)).join('')+'</div>':''):'')+
 btn('drill-reveal','Đối chiếu đáp án','primary')+(drillReveal?'<p class="'+(['correct','variant'].includes(evaluated.status)?'good':'warn')+'">'+escapeHTML(labels[evaluated.status]||labels.review)+'</p><p>'+escapeHTML(evaluated.message||d.reason_vi)+'</p><p>Đáp án tham khảo: '+accepted.map(a=>zh(escapeHTML(a))).join(' / ')+'</p>':'')+
 '<div class="between"><small>'+String(drillIndex+1)+' / '+activeDrills().length+' · Tự luyện, không tự ghi FSRS</small>'+btn('drill-next','Câu khác','outline')+'</div></section>'
}
"""+s[end:]
p.write_text(s)
print('v1.1 alternative answers and probes UI')
