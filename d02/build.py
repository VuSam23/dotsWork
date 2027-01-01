"""Build the additive exercise set from archived inputs, review decisions and verified MP3s."""
from pathlib import Path
import csv,collections,json,re,hashlib,sys,shutil
def read(p):return json.loads(Path(p).read_text())
def dump(path,x):Path(path).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def digest(data):return hashlib.sha256(data).hexdigest()
def clean(x):return re.sub(r'[^\u3400-\u9fffA-Za-z0-9]','',x)
root=Path('d02')
packs=read('dist/hsk/v13_context_packs.json')
pid=[p['pack_id'] for p in packs]
words={w['word_id']:w for w in read('auto_lab/D01-vocab-reuse-inventory.json')['words'] if w['pack_count']==1}
tasks={t['task_id'] for t in read('auto_lab/D04-task-map.json')['tasks']}
vocab={w['id']:w for w in json.loads(Path('dist/catalog.js').read_text().removeprefix('const HS=').strip().rstrip(';'))['words']}
voices=['zh-CN-XiaoxiaoNeural','zh-CN-YunxiNeural']
locked={'D02-B01-003','D02-B01-014','D02-B02-009','D02-B03-026','D02-B03-034','D02-B03-036'}
ledger=read('auto_lab/D02-pending-vi-ledger.json')
assert len(ledger['rows'])==len(set(x['word_id'] for x in ledger['rows']))==96
assert all(x['src']['line_numbers'] and x['src']['dict']=='CVDICT' for x in ledger['rows'])
assert sum(bool(x['proposed_meaning_vi']) for x in ledger['rows'])==95
source=[];out=[];report=[];queue=[];media=[];texts={};templates=[]
report.extend(['# Kiểm duyệt D-02 · Hanzi Lab v1.4.7','',
 'Nguồn chính là main 56aeb9d cho 150 mục đầu và snapshot 9e03aa0 cho 507 mục tiếp theo. Mỗi dòng được đọc đối chiếu với bài gốc, câu đáp, cách dùng, pinyin và nghĩa tiếng Việt. Giữ nguyên nguồn, áp dụng sửa đổi bằng lớp dữ liệu riêng.',
 'Pinyin câu thể hiện biến điệu thông dụng của 一 và 不, âm nhẹ và 儿化 theo ngữ cảnh. Thanh ba giữ cách ghi từ điển. Âm của đầu mục lấy nguyên từ nguồn, không ép âm đó vào mọi câu.',
 'Câu hỏi mở để tự đối chiếu. Các đáp án mẫu chỉ minh họa một cách đáp. Không dùng đánh giá tự động, lựa chọn nhiễu hoặc chấm theo độ dài. Chưa được người bản ngữ duyệt.',''])
table=[]
def audio(r,role):
 key=r['item_id']+'-'+role
 text=r[role+'_zh']
 voice=voices[(pid.index(r['source_pack_id'])+int(role=='model'))%2]
 job=dict(id=key,word_id=r['word_id'],zh=text,voice=voice)
 sig=digest((voice+'\n'+text).encode())
 file=key+'-'+sig[:12]+'.mp3'
 mp3=Path('dist/d02-audio')/file
 meta=Path(sys.argv[1] if len(sys.argv)>1 else 'd02/generated')/mp3.with_suffix('.json').name
 if meta.is_file():
  m=read(meta)
  assert all(m[k]==v for k,v in job.items()) and m['source_sha256']==sig and m['file']==file
  if not mp3.exists():shutil.copy2(meta.with_suffix('.mp3'),mp3)
 elif mp3.exists():
  m=next(x for x in read('d02/audio-manifest.json') if x['file']==file)
  assert m['source_sha256']==sig
 else:
  queue.append(job);return None
 assert .35<m['seconds']<30 and m['bytes']==mp3.stat().st_size>1500 and digest(mp3.read_bytes())==m['sha256']
 media.append(m);return file
Path('dist/d02-audio').mkdir(exist_ok=True)
for b in range(1,15):
 batch=Path(f'auto_lab/D02-batch-{b:02}.json')
 rows=read(batch)['rows']
 review=read(root/f'review-{b:02}.json')
 tsv=list(csv.DictReader(batch.with_suffix('.tsv').open(),delimiter='\t'))
 assert len(tsv)==len(review)==len(rows)==(50 if b<14 else 7)
 report.append(f'## Lô {b:02} · {len(rows)} mục\n')
 for i,(x,rv,t) in enumerate(zip(rows,review,tsv),1):
  wid=x['word_id'];key=x['item_id'];source.append(x)
  assert key==rv['item_id']==f'D02-B{b:02}-{i:03}'
  assert all(v==('' if x[k] is None else str(x[k]).lower() if type(x[k])==bool else str(x[k])) for k,v in t.items()),key
  w=vocab[wid];orig=words[wid]['source_packs'][0]
  assert w['hsk30_level']==4 and (x['hanzi'],x['pinyin_source'],x['meaning_vi_source'])==(w['hanzi'],w['pinyin'],w['meaning_vi'])
  assert x['communication_task_id'] in tasks
  assert (x['source_pack_id'],x['source_line_ids'])==(orig['pack_id'],orig['line_ids'])
  p=packs[pid.index(x['source_pack_id'])]
  assert all(any(l['line_id']==lid and wid in l['vocab_ids'] for l in p['items']) for lid in x['source_line_ids']),key
  assert not x['native_reviewed'] and x['audio_file'] is None
  status=rv['status'];changes=rv['changes'];reason=rv['reason']
  assert status in ('PASS','FIXED','HOLD','REJECT') and reason and (status=='FIXED')==bool(changes),key
  assert set(changes)<=set('new_context_vi question_zh question_vi question_pinyin model_zh model_vi model_pinyin usage_note_vi'.split()+(['qa_indirect'] if b>3 else [])),key
  assert key not in locked or 'model_vi' not in changes
  r={**x,**changes}
  assert r['hanzi'] in r['model_zh'] and not re.search('[\u3400-\u9fff]',r['question_vi']+r['model_vi']),key
  for k in ('question_zh','model_zh'):
   val=clean(r[k])
   assert val not in texts,(key,texts.get(val),r[k])
   texts[val]=key
   assert all(clean(l['zh'])!=val for p0 in packs for l in p0['items']),(key,val)
  report.extend([f"### {key} · {wid} · {x['hanzi']} · {status}",'',f"Bài {pid.index(p['pack_id'])+1} · {r['new_context_vi']}",'',
   f"{r['question_zh']} {r['question_pinyin']} — {r['question_vi']}",'',
   f"{r['model_zh']} {r['model_pinyin']} — {r['model_vi']}",''])
  for k,v in changes.items():
   assert x.get(k)!=v,(key,k)
   report.append(f"- `{k}` · {x.get(k)} → {v}")
  report.extend(['',reason,'','Đã đối chiếu lại với nguồn và kiểm tra liên kết.'+(' Giữ ngoài ứng dụng.' if status in ('HOLD','REJECT') else ' Đủ điều kiện luyện tự đối chiếu.'),''])
  table.append([key,wid,r['hanzi'],pid.index(p['pack_id'])+1,r['topic_group'],status,reason,','.join(changes),r['question_zh'],r['question_pinyin'],r['question_vi'],r['model_zh'],r['model_pinyin'],r['model_vi'],r['usage_note_vi'],'true','false'])
  if status in ('PASS','FIXED'):
   obj={k:r.get(k) for k in 'item_id word_id source_pack_id source_line_ids hanzi pinyin_source topic_group new_context_vi question_zh question_pinyin question_vi model_zh model_pinyin model_vi usage_note_vi qa_indirect is_morpheme morpheme_note_vi native_reviewed'.split()}
   obj.update(ai_reviewed=True,status=status,question_audio=audio(r,'question'),model_audio=audio(r,'model'))
   out.append(obj)
assert len(source)==len({r['word_id'] for r in source})==len(words)==657 and len(texts)==1314
assert {r['word_id'] for r in source}==set(words)
assert sum(bool(x.get('qa_indirect'))for x in source[:150])==10 and sum(bool(x.get('is_morpheme')) for x in source[:150])==11
assert len(media)==len(set(m['sha256'] for m in media))
assert len(media)+len(queue)==2*len(out)
Path('language_review_D02.md').write_text('\n'.join(report).rstrip()+'\n')
with open('D02_review_results.tsv','w') as f:
 writer=csv.writer(f,delimiter='\t',lineterminator='\n')
 writer.writerow('item_id word_id hanzi lesson topic_group status reason fields question_zh question_pinyin question_vi model_zh model_pinyin model_vi usage_note_vi ai_reviewed native_reviewed'.split())
 writer.writerows(table)
dump('D02_audio_queue.json',queue)
dump('d02/audio-manifest.json',media)
Path('dist/d02-data.js').write_text('window.HanziSituations='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
summary=dict(items=len(source),unique_source_cues=len({x['question_zh']for x in source}),unique_source_models=len({x['model_zh']for x in source}),source_topics=collections.Counter(x['topic_group']for x in source),status=collections.Counter(x[5]for x in table),runtime_items=len(out),runtime_topics=collections.Counter(x['topic_group']for x in out),lessons=len({r['source_pack_id'] for r in out}),clips=len(media),missing_mp3=len(queue),seconds=round(sum(m['seconds'] for m in media),2),ledger=ledger['stats'])
dump('d02/summary.json',summary);print(summary)
