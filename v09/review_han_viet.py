import json, pathlib, zipfile, hashlib, unicodedata
ROOT=pathlib.Path(__file__).resolve().parent.parent;P=pathlib.Path(__file__).resolve().parent
def load(file):return json.loads(file.read_text())
words={x['id']:x for x in load(ROOT/'dist/hsk/vocab_master.json')}
han={x['id']:x for x in load(ROOT/'dist/hsk/hanzi_base.json')}
patch=load(ROOT/'v05/vocab_patch.json')
with zipfile.ZipFile(P/'Unihan.zip') as z:
 raw=z.read('Unihan_Readings.txt').decode()
unihan={chr(int(s[0][2:],16)):s[2] for line in raw.splitlines() if '\tkVietnamese\t' in line for s in [line.split('\t')]}
def n(s): return {'hoả':'hỏa','suý':'súy','thuỷ':'thủy','tuỳ':'tùy'}.get(unicodedata.normalize('NFC',s.lower()),unicodedata.normalize('NFC',s.lower()))
prior_conflict={'v_hsk25_1220':'干/乾: âm can trong dạng giản thể, kiền trong Unihan dạng phồn thể; nguồn Kai ghi cán cũ. Không kết luận can cho nghĩa khô.',
'v_hsk25_1304':'坏/壞: dữ liệu cũ phôi/bùi, Kai hoại; 處: xứ/xử. Không coi âm giản thể khác nghĩa là âm của từ ghép.',
'v_hsk25_1347':'价/價: dữ liệu Thiều Chửu cho 价 ghi giới, Unicode cho 價/价 ghi giá. Cần đối chiếu đúng dạng chữ và nghĩa.',
'v_hsk25_1473':'两/兩: dữ liệu cũ lạng, Kai lưỡng và Unihan lưỡng. Không tự chọn khi nguồn trước đó xung đột.',
'v_hsk25_1534':'嗯 là thán từ hiện đại, âm ân là gợi ý từ xử lý cũ; không có dữ liệu Thiều Chửu hoặc Unihan phục vụ xác minh.',
'v_hsk25_1579':'强/強: Thiều Chửu cường, Unihan càng. Đây có thể là âm Nôm hay khác hệ đọc; không lấy càng thay Hán Việt.',
'v_hsk25_1689':'悉: Thiều Chửu tất, Unihan tạt. Không hòa lẫn âm Nôm/Hán Việt.',
'v_hsk25_1695':'帅/帥: Kai suý, Unihan soái; nguồn cũ có nhiều âm. Không tự coi biến thể suý và soái là một.',
'v_hsk25_1714':'台 là giản thể của nhiều dạng chữ. Unihan 台 ghi thai, còn 臺 không có kVietnamese trong bản này; không xác nhận đài theo ngữ cảnh.',
'v_hsk25_1813':'伙/夥: dữ liệu cũ hỏa, ứng viên khỏa; 子 Unihan tí, cách đọc gợi ý tử. Không tự xác nhận từ ghép xưng hô khẩu ngữ.',
'v_hsk25_1908':'餅: dữ liệu Thiều Chửu bính, Unihan bánh; đây không nhất thiết cùng loại âm Hán Việt, giữ chưa duyệt.',
'v_hsk25_1924':'着/著: nghĩa zháo hiện đại, Thiều Chửu cho 着 khán, Unicode cho 著 trứ, Kai trước. Không suy ra âm từ hai dạng chữ khác nghĩa.'}
out={}; need=[]
for id,r in patch.items():
 if not r.get('source_candidate') or r.get('han_viet'):continue
 x=words[id]; suggestion=r.get('han_viet_suggestion'); hz=x['hanzi']; tradition=r.get('traditional') or hz
 base=[han[xid] for xid in x['hanzi_ids']]
 # Use one of the recorded original dictionary sources (not the merged readings from a third source).
 # If a Thiều Chửu reading exists, choose that source across the whole word; otherwise use Kai.
 available='thieu-chuu' if any('thieu-chuu' in c['audit']['han_viet']['source'] for c in base) else 'kaihanzi' if any('kaihanzi' in c['audit']['han_viet']['source'] for c in base) else None
 sources=[available] if available else []
 sources.append('Unicode UCD 18.0.0: kVietnamese')
 toks=(suggestion or '').split(); details=[]; matches=[]
 for i,c in enumerate(base):
  s=hz[i]; tr=tradition[i] if len(tradition)==len(hz) else s
  if available=='thieu-chuu' and 'thieu-chuu' in c['audit']['han_viet']['source']:
   historic=c.get('han_viet',[]) # base.py preserves primary Thiều Chửu val
  elif available=='kaihanzi' and c.get('kai'):historic=[c['kai']]
  else: historic=[]
  # Traditional character reading when selected dictionary candidate provided a corresponding form;
  # no reading switched to the simplified form if the traditional has conflicting reading.
  uv=unihan.get(tr) or unihan.get(s)
  from_form=tr if unihan.get(tr) else s if unihan.get(s) else None
  preferred=toks[i] if i<len(toks) else None
  historic_norm={n(t) for t in historic}
  uni_norm={n(t) for t in uv.split()} if uv else set()
  ok=bool(preferred and n(preferred) in historic_norm and n(preferred) in uni_norm)
  matches.append(ok)
  details.append({'hanzi':s,'traditional':tr,'hanzi_base_source':available if historic else None,'hanzi_base_readings':historic,'unihan_form':from_form,'unihan_kVietnamese':uv,'candidate_reading':preferred,'matches_both_sources':ok})
 conflict=prior_conflict.get(id)
 if len(hz)==1 and all(matches) and not conflict:
  val=suggestion
  rec={'han_viet':val,'han_viet_suggestion':suggestion,'review_status':'character_reading_two_sources_agree','verification_level':'single_character_reading','needs_review':False,'native_reviewed':False,'human_verified':False,'note':'Hai nguồn độc lập ghi cùng âm của chữ tương ứng. Đây là đối chiếu âm chữ, không chứng nhận bản ngữ.'}
 elif not conflict and all(matches) and len(toks)==len(hz):
  rec={'han_viet':None,'han_viet_suggestion':suggestion,'review_status':'components_two_sources_agree_not_word_level','verification_level':'character_components_only','needs_review':True,'native_reviewed':False,'human_verified':False,'note':'Hai nguồn đồng quy ở từng âm chữ. Chưa có nguồn xác minh âm Hán Việt của toàn bộ từ ghép; giữ gợi ý tách riêng.'}
 else:
  rec={'han_viet':None,'han_viet_suggestion':suggestion,'review_status':'needs_review','verification_level':'unconfirmed','needs_review':True,'native_reviewed':False,'human_verified':False,'note':conflict or 'Thiếu đọc tương ứng trong một hoặc cả hai nguồn, hoặc âm trong gợi ý không khớp. Giữ null, chỉ lưu gợi ý ban đầu.'}
 rec.update({'id':id,'hanzi':hz,'traditional':tradition,'sources':sources,'character_readings':details,'unihan_url':'https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip','unihan_version':'18.0.0','unihan_sha256':hashlib.sha256((P/'Unihan.zip').read_bytes()).hexdigest()})
 assert len(sources)<=2
 if rec['needs_review']:
  need.append({'id':id,'hanzi':hz,'suggestion':suggestion,'reason':rec['note'],'review_status':rec['review_status']})
 out[id]=rec
assert len(out)==58
(P/'han_viet_review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
(P/'han_viet_needs_review.json').write_text(json.dumps(need,ensure_ascii=False,indent=2))
from collections import Counter
print(len(out),Counter(x['review_status'] for x in out.values()))
