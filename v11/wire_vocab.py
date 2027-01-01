from pathlib import Path
P=Path('dist/book.js');s=P.read_text()
def rep(old,new):
 global s
 assert s.count(old)==1,(old[:100],s.count(old))
 s=s.replace(old,new,1)
rep("const correction=HS.v10?.corrections?.[w.id]; const ex=correction?{...w.example,...correction}:e?{...w.example,...e}:w.example\n const translated=correction?.vi||e?.vi||e?.example_vi||t?.vi", """const correction=HS.v10?.corrections?.[w.id],fix=HS.v11?.vocab?.example_corrections?.[w.id],tierFix=HS.v11?.vocab?.tier2_corrections?.[w.id]; const ex=correction?{...w.example,...correction}:e?{...w.example,...e}:w.example
 const finalEx={...ex,...(fix?.en?{en:fix.en}:{}),...(fix?.vi?{vi:fix.vi}:{})}
 const translated=fix?.vi||correction?.vi||e?.vi||e?.example_vi||t?.vi""")
rep("example:{...ex,vi:translated||ex.vi||''}","example:{...finalEx,vi:translated||finalEx.vi||''}")
rep(" if(a?.meaning_vi)n.meaning_vi=a.meaning_vi"," if(fix){n.v11_example_correction=fix;if(fix.vi)n.example_flags=[]}\n if(tierFix)n.tier2={...n.tier2,vn_trap:tierFix.vn_trap,pronunciation_vi:tierFix.pronunciation_vi}\n if(a?.meaning_vi)n.meaning_vi=a.meaning_vi")
rep(" for(const r of list)if(r.id===w.id){const body=", " for(const r of list)if(r.id===w.id){if(category==='blind_examples'&&w.v11_example_correction?.vi)continue;const body=")
rep(" if(w.v10_correction)out.unshift", " if(w.v11_example_correction)out.unshift('<li><strong>Đã hiệu chỉnh AI, chưa duyệt bản ngữ:</strong> '+escapeHTML(w.v11_example_correction.note_vi)+'</li>')\n if(w.v10_correction)out.unshift")
rep(" const tp=t?.tone_pattern??t?.lexical_tones??null\n const pattern=Array.isArray(tp)?tp.map(x=>Array.isArray(x)?x.join('-'):typeof x==='object'?JSON.stringify(x):x).join(' / '):tp&&typeof tp==='object'?JSON.stringify(tp):tp", """ const a=HS.v11?.vocab?.tone_by_id?.[w.id],r=t?.readings?.[0],fmt=x=>Array.isArray(x)?x.map(v=>Array.isArray(v)?v.join('-'):v).join(' / '):'Chưa xác minh'
 const lexical=t?.lexical_tone_pattern??null,dict=a?.dictionary_pattern??r?.dictionary_tone_pattern??null,candidates=a?.dictionary_candidates??r?.dictionary_tone_candidates??[],source=a?.source_pattern??t?.tone_pattern??null
 const toneNote=a?.note_vi||'Biến điệu phụ thuộc môi trường phát âm; chưa xác nhận âm TTS thực tế.'
 const toneHtml='<p>Thanh gốc từ điển (tham chiếu): '+escapeHTML(fmt(dict)+(candidates.length>1?' · các dạng '+fmt(candidates):''))+' · Thanh gốc đã xác định trong dữ liệu: '+escapeHTML(fmt(lexical))+'</p><p>Biến điệu/đọc theo nguồn: '+escapeHTML((a?.source_pinyin||t?.source_pinyin||'')+' · '+fmt(source))+'</p><small>'+escapeHTML(toneNote)+'</small>'""")
rep("<p>Thanh điệu từ vựng: ${escapeHTML(pattern||'Chưa xác minh')}. Biến điệu phụ thuộc ngữ cảnh.</p>","${toneHtml}")
rep("(w.v10_correction?'ví dụ đã thay; kết quả cũ không áp dụng':","(w.v11_example_correction?.vi?'bản dịch đã hiệu chỉnh; kết quả cũ không áp dụng':w.v10_correction?'ví dụ đã thay; kết quả cũ không áp dụng':")
rep("${zh(n.entry,'big')}${hanzii(n)}","${zh(n.entry,'big')}${HS.v11?.vocab?.audio_by_id?.[n.id]?wordSound(n):''}${hanzii(n)}")
rep("(n.example_override?'Ví dụ thay thế do AI biên soạn':'Bản dịch AI')","(n.v11_example_correction?.vi?'Bản dịch đã hiệu chỉnh AI':n.example_override?'Ví dụ thay thế do AI biên soạn':'Bản dịch AI')")
P.write_text(s)
P=Path('dist/app.js');s=P.read_text()
rep("const sound=(text,cls='')=>btn(db.audio[text]?'play':'speak',I('Volume2'),'sound '+cls,db.audio[text]||text,'Nghe phát âm')","""const sound=(text,cls='')=>btn(db.audio[text]?'play':'speak',I('Volume2'),'sound '+cls,db.audio[text]||text,'Nghe phát âm')
const wordSound=(w,fallback=w.hanzi,cls='')=>{const a=HS.v11?.vocab?.audio_by_id?.[w.id];return a?btn('speak',I('Volume2'),'sound '+cls,a.zh,'Nghe phát âm trong cụm'):sound(fallback,cls)}""")
rep("w.pattern?'':sound(title(w))","w.pattern?'':wordSound(w,title(w))")
rep("sound(w.hanzi||db.ex[w.id].listening.text_zh)","wordSound(w,w.hanzi||db.ex[w.id].listening.text_zh)")
# Both card example display and details need truthful patch label.
s=s.replace("(w.example_override?'Ví dụ thay thế do AI biên soạn':'Bản dịch AI')","(w.v11_example_correction?.vi?'Bản dịch đã hiệu chỉnh AI':w.example_override?'Ví dụ thay thế do AI biên soạn':'Bản dịch AI')")
P.write_text(s)
print('v1.1 contextual audio & tone/example UI')
