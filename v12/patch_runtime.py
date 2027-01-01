"""Apply v1.2 scoped runtime patch on v1.1 (idempotent); no scheduler/profile migration changes."""
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def replace(s,a,b):
 if a not in s:
  assert s.count(b)==1, ('missing expected baseline',a[:120])
  return s
 assert s.count(a)==1, ('ambiguous match',a[:120])
 return s.replace(a,b)
p=ROOT/'dist/app.js';s=p.read_text()
s=replace(s,"function contextExercises(pack){\n const read=", "function contextExercises(pack){\n // v1.2: do not render any source text, questions, rewrite or speaking keys during blind listening, even in hidden details.\n if(stage===0)return '';\n const read=")
s=replace(s," <textarea id=\"contextRewriteDraft\" rows=\"2\" placeholder=\"Viết câu của bạn…\" aria-label=\"Câu viết lại\">${escapeHTML(contextDraft(pack.pack_id))}</textarea>\n ${btn('contextreveal',practiceShow.rewrite?'Ẩn đáp án':'Xem đáp án','outline','rewrite')}\n ${practiceShow.rewrite?`<p>${zh(escapeHTML(rewrite.answer_zh))}</p><p>${escapeHTML(rewrite.answer_vi)}</p>${lookup[rewrite.grammar_id]?btn('detail','Xem ngữ pháp','outline',rewrite.grammar_id):''}`:''}</div></details>",
" <textarea id=\"contextRewriteDraft\" rows=\"2\" placeholder=\"Viết câu của bạn…\" aria-label=\"Câu viết lại\">${escapeHTML(contextDraft(pack.pack_id))}</textarea>\n ${btn('contextreveal',practiceShow.rewrite?'Ẩn đáp án':'Xem đáp án','outline','rewrite')}\n <div id=\"contextRewriteFeedback\" aria-live=\"polite\">${practiceShow.rewrite?`<p>${zh(escapeHTML(rewrite.answer_zh))}</p><p>${escapeHTML(rewrite.answer_vi)}</p>${lookup[rewrite.grammar_id]?btn('detail','Xem ngữ pháp','outline',rewrite.grammar_id):''}`:''}</div></div></details>")
s=replace(s," case 'drill-choice':drillChoice=v;drillDraft=v;break\n case 'drill-reveal':if(!drillDraft.trim()&&!drillChoice){toast('Hãy thử trả lời trước.');return}drillReveal=true;break",
" case 'drill-choice':drillChoice=v;drillDraft=v;drillReveal=false;break\n case 'drill-reveal':if(!hasAnswerContent(drillChoice||drillDraft)){drillReveal=false;clearDrillFeedback();toast('Hãy thử trả lời trước.');return}drillReveal=true;break")
s=replace(s," case 'readingoption':{const [qi,oi]=v.split(':').map(Number);",
" case 'readingoption':{if(stage===0)return;const [qi,oi]=v.split(':').map(Number);")
s=replace(s," case 'contextreveal':{if(v==='rewrite'||v==='speaking'){practiceShow[v]=!practiceShow[v];",
" case 'contextreveal':{if(stage===0)return;if(v==='rewrite'||v==='speaking'){if(v==='rewrite'&&!practiceShow.rewrite&&!hasAnswerContent(contextDraft(currentPack().pack_id))){clearRewriteFeedback();toast('Hãy thử viết câu trước.');return}practiceShow[v]=!practiceShow[v];")
s=replace(s," if(id==='contextRewriteDraft'){saveContextDraft(currentPack().pack_id,value);return}",
" if(id==='contextRewriteDraft'){saveContextDraft(currentPack().pack_id,value);practiceShow.rewrite=false;clearRewriteFeedback();return}")
s=replace(s," if(id==='drillDraft'){drillDraft=value;drillChoice=null;drillReveal=false}",
" if(id==='drillDraft'){drillDraft=value;drillChoice=null;drillReveal=false;clearDrillFeedback()}")
# Phase 4 starts AFTER listening stage even if user stopped at blind listening; preserve actual draft in sidecar.
s=replace(s,"  state.mode='talk';resetView();render();if(i===3)document.querySelector('#output-practice')?.scrollIntoView?.({block:'start'})",
"  if(i===3&&stage===0)stage=1; // the next session phase explicitly unlocks output after blind listening\n  state.mode='talk';resetView();render();if(i===3)document.querySelector('#output-practice')?.scrollIntoView?.({block:'start'})")
s=replace(s,"function evaluateDrill(d,input){\n const normalized=normalizeDrill(input),answers=d.accepted_zh||[d.answer_zh]\n if(!normalized)return {status:'empty',message:'Hãy thử trả lời trước.'}",
"""// The same guard controls evaluation and opening either key; punctuation-only or whitespace-only is not an attempt.
const hasAnswerContent=s=>/[\\p{L}\\p{N}]/u.test(normalizeDrill(s))
function clearDrillFeedback(){
 const feedback=$('#drillFeedback');if(feedback)feedback.textContent='';
 // Do not re-render the textarea: preserve focus, selection and IME composition.
 document.querySelectorAll('[data-action="drill-choice"].primary').forEach(b=>{b.classList?.remove('primary');b.classList?.add('outline')})
}
function clearRewriteFeedback(){
 const feedback=$('#contextRewriteFeedback');if(feedback)feedback.textContent='';
 const button=$('[data-action="contextreveal"][data-v="rewrite"]');if(button)button.textContent='Xem đáp án'
}
function evaluateDrill(d,input){
 const normalized=normalizeDrill(input),answers=d.accepted_zh||[d.answer_zh]
 if(!hasAnswerContent(input))return {status:'empty',message:'Hãy thử trả lời trước.'}""")
s=replace(s,"btn('drill-reveal','Đối chiếu đáp án','primary')+(drillReveal?'<p class=\"'+(['correct','variant'].includes(evaluated.status)?'good':'warn')+'\">'+escapeHTML(labels[evaluated.status]||labels.review)+'</p><p>'+escapeHTML(evaluated.message||d.reason_vi)+'</p><p>Đáp án tham khảo: '+accepted.map(a=>zh(escapeHTML(a))).join(' / ')+'</p>':'')+",
"btn('drill-reveal','Đối chiếu đáp án','primary')+'<div id=\"drillFeedback\" aria-live=\"polite\">'+(drillReveal&&evaluated.status!=='empty'?'<p class=\"'+(['correct','variant'].includes(evaluated.status)?'good':'warn')+'\">'+escapeHTML(labels[evaluated.status]||labels.review)+'</p><p>'+escapeHTML(evaluated.message||d.reason_vi)+'</p><p>Đáp án tham khảo: '+accepted.map(a=>zh(escapeHTML(a))).join(' / ')+'</p>':'')+'</div>'+")
s=replace(s,"const grammarUnits=id=>HS.v11?.grammar_units?.[id]||HS.v10?.grammar_units?.[id]||[]","const grammarUnits=id=>HS.v12?.grammar_units?.[id]||HS.v11?.grammar_units?.[id]||HS.v10?.grammar_units?.[id]||[]")
s=replace(s,"const microKnownKeys=()=>new Set(Object.keys(HS.v11?.grammar_units||{}).flatMap(id=>grammarFocuses(id).map(d=>grammarFocusKey(id,d))))","const microKnownKeys=()=>new Set(Object.keys({...HS.v11?.grammar_units,...HS.v12?.grammar_units}).flatMap(id=>grammarFocuses(id).map(d=>grammarFocusKey(id,d))))")
p.write_text(s)
# Display version only; keep internal v11 storage/data keys and historic references.
for rel in ['dist/index.html','dist/book.js','dist/library.js']:
 p=ROOT/rel;s=p.read_text()
 if rel=='dist/index.html':s=replace(s,'<span class="version">v1.1</span>','<span class="version">v1.2</span>')
 elif rel=='dist/book.js':s=replace(s,"'Hanzi Lab · v1.1','Kho dữ liệu","'Hanzi Lab · v1.2','Kho dữ liệu")
 else:
  s=replace(s,'Hanzi Lab · v1.1 · Tệp','Hanzi Lab · v1.2 · Tệp')
  s=replace(s,"'Kiểm thử dữ liệu · v1.1'","'Kiểm thử dữ liệu · v1.2'")
  s=replace(s,'<h2>Báo cáo v1.1 – Bản vá kiểm định 30 ngày</h2>','<h2>Báo cáo v1.2 – Bản vá kiểm định 30 ngày</h2><p>88 câu đọc mới đã xáo vị trí đáp án; 77 gói nghe mù không lộ chữ; sửa phản hồi khi nhập lại, bài viết và 7 nhóm ngữ pháp. Không thay FSRS hoặc hồ sơ cũ.</p>')
  s=replace(s,'<a download href="hsk/v11_summary.json">Báo cáo v1.1</a>','<a download href="hsk/v12_summary.json">Báo cáo v1.2</a><a download href="hsk/v11_summary.json">Báo cáo v1.1 (lịch sử)</a>')
  s=replace(s,'${HS.v11?.summary?.hsk4_unique_context??HS.v10?.summary?.hsk4_unique_context??0}','${HS.v12?.summary?.hsk4_unique_context??HS.v11?.summary?.hsk4_unique_context??HS.v10?.summary?.hsk4_unique_context??0}')
 p.write_text(s)
print('PASS runtime patch applied (stage 0 hidden, phase 4 unlock, immediate draft/feedback clear, punctuation guard, display version)')
