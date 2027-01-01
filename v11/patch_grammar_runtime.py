#!/usr/bin/env python3
"""Integrate grammar v1.1 only into assembled app/catalog. No library.js or scheduler mutation.
Run after root main/session patches and final data pack. Safe to apply again."""
import argparse,json,re
from pathlib import Path
HERE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=HERE.parent)
args=parser.parse_args(); dst=args.root.resolve()/'dist'
groups=json.loads((HERE/'grammar_units.json').read_text())
patch=json.loads((HERE/'grammar_master_patch.json').read_text())
# Runtime payload (v10 kept unchanged as provenance).
cp=dst/'catalog.js'; src=cp.read_text()
if not src.startswith('const HS='):raise RuntimeError('Unexpected catalog shape')
hs=json.loads(src.removeprefix('const HS=').strip().removesuffix(';'))
ids_before=[x['id'] for x in hs['grammar']]
hs.setdefault('v11',{})['grammar_units']=groups
hs['v11']['grammar_master_patch']=patch
for record in hs['grammar']:
 if record['id'] in patch:
  for k in ['formula','when_to_use','vn_trap']:
   record['tier2'][k]=patch[record['id']][k]
if ids_before!=[x['id'] for x in hs['grammar']]:raise RuntimeError('Master IDs changed')
# Build code string first; commit only after all markers pass.
ap=dst/'app.js'; a=ap.read_text()
if '// v1.1 grammar micro practice: independent, user self-graded progress.' not in a:
 def replace(s,t,name,required=True):
  global a
  if a.count(s)!=1:
   if not required:return
   raise RuntimeError(f'{name}: expected one marker, got {a.count(s)}')
  a=a.replace(s,t,1)
 replace("const listen=state.mode==='listening',ex=db.ex[w.id]",
         "const listen=state.mode==='listening',micro=parentGrammarDrill(w.id,state.mode),ex=micro?{listening:micro.listening,production:micro.production}:db.ex[w.id]",'quiz focused reference')
 replace("<span class=\"count\">${listen?(w.extra?'Nghe câu hoặc từ · Giọng thiết bị':'Nghe và hiểu'):('Dịch Việt – Trung')}</span>",
         "<span class=\"count\">${listen?(w.extra?'Nghe câu hoặc từ · Giọng thiết bị':'Nghe và hiểu'):('Dịch Việt – Trung')}</span>${micro?'<p class=\"muted\">Lượt FSRS bài mẹ · điểm '+micro.position+'/'+micro.total+' trong nhóm nhỏ. '+(listen?'Nghe trước, cấu trúc sẽ hiện sau đáp án.':'Dùng cấu trúc '+zh(escapeHTML(micro.focus))+'.')+' Mỗi lượt chỉ đánh giá câu đang làm, không đồng nghĩa đã thuộc toàn bài.</p>':''}",'quiz focused label')
 replace("w.pattern?(w.id==='g_hsk4_2025_p392_08'?'从来没(有) + V + 过: nói chưa từng trải nghiệm. 去 và 来 phụ thuộc vị trí người nói.': 'So sánh câu của bạn với đáp án mẫu; câu tương đương có thể đúng.')",
         "w.pattern?(micro?escapeHTML(micro.hint_vi)+' · Câu tương đương có thể đúng nghĩa; chỉ tự đánh giá đã dùng được cấu trúc mục tiêu.':'So sánh câu của bạn với đáp án mẫu; câu tương đương có thể đúng.')",'quiz focused hint')
 # Show focus after listening reveal only. No pinyin or answer leaked before learner calls reveal.
 replace("'<small>Bạn có thể nghe hoặc đọc lại trước khi xem đáp án.</small>'}</div>`\n}",
         "'<small>Bạn có thể nghe hoặc đọc lại trước khi xem đáp án.</small>'}${micro&&answer?'<small>Điểm luyện: '+zh(escapeHTML(micro.focus))+'</small>':''}</div>`\n}",'quiz reveal focus',required=False)
 replace("sound(w.hanzi||db.ex[w.id].listening.text_zh)",
         "sound(w.hanzi||parentGrammarDrill(w.id,'listening')?.listening.text_zh||db.ex[w.id].listening.text_zh)",'front focused audio',required=False)
 replace("const example=(!back&&cards)?'':", "const example=(!back&&cards)||grammarUnits(w.id).length?'':",'avoid stale duplicate example',required=False)
 # A detail modal can refer to a grammar ID other than state.id; it must not expose grading controls.
 replace('function body(w){','function body(w,detailOnly=false){','details rendering flag')
 replace('const micro=microGrammar(w);','const micro=microGrammar(w,detailOnly);','pass detail flag')
 start_detail=a.index('function detail(w){');end_detail=a.index('function card(w){',start_detail)
 block=a[start_detail:end_detail]
 if block.count('${body(w)}')!=1:raise RuntimeError('Detail body anchor missing')
 a=a[:start_detail]+block.replace('${body(w)}','${body(w,true)}')+a[end_detail:]
 # Keep reset and selection handlers compatible with root session code.
 old=re.search(r'function resetView\(\)\{[^\n]*\}',a)
 if not old:raise RuntimeError('resetView marker missing')
 reset=old.group(0)
 replace(reset,reset[:-1]+";microMode='production';microRated=false}",'reset micro UI')
 old=re.search(r" case 'grammar-unit':[^\n]*\n case 'grammar-drill':[^\n]*\n case 'grammar-reveal':[^\n]*",a)
 if not old:raise RuntimeError('grammar handlers missing')
 handlers=""" case 'grammar-unit':grammarUnit=Number(v);grammarDrill=0;resetMicroPractice();break
 case 'grammar-drill':grammarDrill=Number(v);resetMicroPractice();break
 case 'grammar-mode':if(['listening','production'].includes(v)){microMode=v;resetMicroPractice()}break
 case 'grammar-reveal':grammarReveal=!grammarReveal;break
 case 'grammar-rate':{const w=lookup[state.id],pick=selectedMicro(w);if(!pick||!grammarReveal||microRated||!['pass','hint','fail'].includes(v))return;const ok=saveMicroGrade(w.id,pick.d,microMode,v);microRated=true;toast(ok?'Đã lưu tiến độ nhóm nhỏ.':'Tiến độ chỉ ở bộ nhớ tạm; hãy xuất để sao lưu.');break}
 case 'grammar-repeat':resetMicroPractice();break
 case 'grammar-export':exportMicroGrammar();return
 case 'grammar-import':$('#grammarImporter')?.click();return"""
 replace(old.group(0),handlers,'micro handlers')
 replace("if(e.target.id==='importer'){importProfile(e.target.files[0]);return}","if(e.target.id==='grammarImporter'){importMicroGrammar(e.target.files[0]);return}\n if(e.target.id==='importer'){importProfile(e.target.files[0]);return}",'micro import')
 # Replace old microGrammar body structurally; new runtime fragment sits before initial render.
 start=a.find('function microGrammar(w){')
 end=a.find('\n\nwindow.setInterval',start)
 if start<0 or end<0:raise RuntimeError('micro renderer markers missing')
 a=a[:start]+(HERE/'grammar_micro_runtime.js').read_text()+a[end:]
# Export machine-readable derived overlay; historical v10 JSON preserved.
(dst/'hsk').mkdir(exist_ok=True)
for file,content in [('v11_grammar_units.json',groups),('v11_grammar_master_patch.json',patch)]:
 (dst/'hsk'/file).write_text(json.dumps(content,ensure_ascii=False,indent=2)+'\n')
cp.write_text('const HS='+json.dumps(hs,ensure_ascii=False,separators=(',',':'))+';\n')
ap.write_text(a)
print('Integrated grammar v1.1:',len(groups),'mother IDs,',sum(len(u)for u in groups.values()),'micro-units,',sum(len(x['drills'])for u in groups.values()for x in u),'focus points; IDs and scheduler retained.')
