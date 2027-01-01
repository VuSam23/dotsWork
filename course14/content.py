from pathlib import Path
import json,hashlib
from urllib.parse import quote
def dump(d):return json.dumps(d,ensure_ascii=False,separators=(',',':'))
d=json.loads(Path('dist/catalog.js').read_text()[9:].strip().rstrip(';'))
src={"夠":"câu, cú, cấu, hú","北":"bắc, bối, bội","斷":"đoán, đoạn","部":"bẫu, bộ","不":"bưu, bất, bỉ, phi, phu, phầu, phủ","並":"bính, tinh, tính, tịnh","戴":"đái, đới","費":"bí, bỉ, phí, phất, phỉ","東":"đông","門":"môn","分":"phân, phần, phận","論":"luân, luận","胳":"ca, các, cách","膊":"bác, bạc","乾":"can, càn, kiền","壞":"hoài, hoại","處":"xứ, xử","用":"dụng","活":"hoạt, quạt","本":"bôn, bản, bổn","潑":"bát","價":"giá, giới","上":"thướng, thượng","基":"cơ","懶":"lãn, lại","郊":"giao","錢":"tiền, tiễn","繫":"hệ","聯":"liên, liễn","區":"khu, âu","扔":"nhưng, nhận","強":"cường, cưỡng","嗯":"ân","兩":"lưỡng, lượng, lạng","南":"na, nam","全":"toàn","剩":"thặng","樹":"thọ, thụ","悉":"tất","受":"thâu, thọ, thụ","了":"liễu, liệu","熟":"thục","抬":"si, sĩ, đài","林":"lâm","態":"thái","帥":"soái, suý, suất","度":"đạc, độ","臺":"thai, đài","紅":"công, hồng","西":"tây, tê","道":"đáo, đạo","味":"vị","鹹":"giảm, hàm","柿":"sĩ, thị","小":"tiểu","煙":"yên","誼":"nghị","友":"hữu","子":"tí, tý, tử","伙":"hoả, khoả, loã","月":"nguyệt","著":"trước, trứ, trữ","早":"tảo","晨":"thần","餅":"bính","值":"trị","得":"đắc"}
pairs="""北部 bắc bộ
並 tịnh
不斷 bất đoạn
不夠 bất cú
不論 bất luận
部 bộ
部分 bộ phận
部門 bộ môn
戴 đái
東部 đông bộ
費用 phí dụng
乾 can
胳膊 cách bác
壞處 hoại xứ
活潑 hoạt bát
基本上 cơ bản thượng
價錢 giá tiền
郊區 giao khu
懶 lãn
聯繫 liên hệ
兩 lưỡng
南部 nam bộ
嗯 ân
強 cường
全部 toàn bộ
扔 nhưng
剩 thặng
受不了 thụ bất liễu
熟悉 thục tất
樹林 thụ lâm
帥 soái
臺 đài
抬 đài
態度 thái độ
味道 vị đạo
西部 tây bộ
西紅柿 tây hồng thị
鹹 hàm
小伙子 tiểu hoả tử
煙 yên
友誼 hữu nghị
月餅 nguyệt bính
早晨 tảo thần
著 trước
值得 trị đắc""".splitlines()
missing=[]
for w in d['words']:
 if w['hsk30_level']!=4:continue
 hv=w['han_viet']
 for a in [d['v05']['vocab'],d['v09']['vocab'],d['v09']['hanviet']]:hv=a.get(w['id'],{}).get('han_viet',hv)
 if not hv:missing.append(w)
assert len(missing)==len(pairs)==45
log=['## v1.4 · Âm đọc tham khảo theo từng chữ','Đối chiếu dạng phồn thể và các âm trong Từ điển Hán Nôm Thi Viện. Đây là âm theo mặt chữ, không phải nghĩa dịch. Chưa có người bản ngữ duyệt.']
h={}
for w,pair in zip(missing,pairs):
 trad,hv=pair.split(' ',1)
 assert len(trad)==len(w['hanzi'])==len(hv.split()) and all(a in src[c].split(', ') for c,a in zip(trad,hv.split()))
 h[w['id']]=dict(han_viet=hv,traditional=trad,needs_review=False,native_reviewed=False,sources=['https://hvdic.thivien.net/whv/'+quote(c) for c in trad])
 log.append('- '+w['id']+' '+w['hanzi']+' · trống → '+hv+' · '+' '.join('['+c+']('+url+')'for c,url in zip(trad,h[w['id']]['sources'])))
lines={l['line_id']:l for p in d['contexts'] for l in p['items']}
f=lines['ctx_x_film_radio_011_l03']
z=f['zh'].replace('谈这部电视剧的人','谈论这部电视剧里的人物')
ts=f['tokens'][:13]+[dict(t='谈论',p='tánlùn',v_id=None)]+f['tokens'][14:17]+[dict(t='里',p='lǐ',v_id='v_hsk25_0110'),f['tokens'][17],dict(t='人物',p='rénwù',v_id=None),f['tokens'][-1]]
assert ''.join(t['t'] for t in ts)==z
changes=[[f['zh'],z],[f['vi'],'Hôm sau tôi nghe một chương trình, các thính giả đều bàn luận về những nhân vật trong bộ phim truyền hình này.'],[lines['ctx_x_film_radio_011_l04']['vi'],'Điều tôi thích không phải là các nam diễn viên ấy đẹp trai đến đâu, mà là tình cảm họ dành cho gia đình.'],['这个问题是全球的问题。','这是一个全球性的问题。'],['Zhège wèntí shì quánqiú de wèntí.','Zhè shì yí ge quánqiúxìng de wèntí.'],['Dòng 2 nói vốn tưởng vô聊.','Ở câu thứ hai, người kể nói ban đầu mình tưởng bộ phim sẽ rất tẻ nhạt.'],['Dòng 4 yêu cầu本人 ký, không được thay.','Câu thứ tư yêu cầu đích thân người đó ký, không được ký thay.'],['Dòng 3 ghi dùng để说明商店的名字.','Câu thứ ba cho biết mục đích là nêu tên cửa hàng.'],[lines['ctx_market_010_l01']['vi'],'Cùng với sự phát triển của khoa học và công nghệ, Internet đã trở thành một phần quan trọng của nền kinh tế toàn cầu.']]
log+=['## Hiệu chỉnh lời thoại, ví dụ và giải thích']+['- '+a+' → '+b for a,b in changes]
m=json.loads(Path('dist/audio_map.json').read_text())
k=f['line_id'];i=next(i for i,p in enumerate(d['contexts']) if f in p['items'])
p=d['contexts'][i];roles=list(dict.fromkeys(l['speaker'] for l in p['items']))
queue=[dict(id=k,old_zh=f['zh'],zh=z,voice=['zh-CN-XiaoxiaoNeural','zh-CN-YunxiNeural'][(i+roles.index(f['speaker']))%2],path=m[k],old_hash=hashlib.sha256(Path('dist',m[k]).read_bytes()).hexdigest())]
Path('regen_audio_queue.json').write_text(dump(queue)+'\n')
Path('course14/corrections.json').write_text(dump(dict(hv=h,changes=changes,tokens=ts)))
Path('dist/corrections.js').write_text("""// Generated from parsed catalog. Keep the original dataset reproducible.
const corrections14="""+Path('course14/corrections.json').read_text()+""";
function corrected14(o){
 if(typeof o==='string')return corrections14.changes.reduce((v,[a,b])=>v.replaceAll(a,b),o)
 if(o&&typeof o==='object')for(const k of Object.keys(o))o[k]=corrected14(o[k])
 return o
}
if(typeof HS!=='undefined'){
 corrected14(HS.contexts)
 for(const w of HS.words){
  if(w.id==='v_hsk25_1601')corrected14(w.example)
  const x=corrections14.hv[w.id]
  if(x){w.han_viet=x.han_viet;HS.v09.hanviet[w.id]=x}
 }
 const line=HS.contexts.flatMap(p=>p.items).find(l=>l.line_id==='ctx_x_film_radio_011_l03')
 line.tokens=corrections14.tokens
 line.vocab_ids=[...new Set([...line.vocab_ids,...line.tokens.map(t=>t.v_id).filter(Boolean)])]
}
""")
p=Path('language_review.md');s=p.read_text().split('## v1.4 ·')[0];p.write_text(s.rstrip()+'\n\n'+'\n'.join(log)+'\n')
