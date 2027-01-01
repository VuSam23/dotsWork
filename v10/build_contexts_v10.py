import json, collections, unicodedata, pathlib, re
from jsonschema import validate
BASE=pathlib.Path(__file__).resolve().parent
REPO=pathlib.Path('/workspace/scratch/1047fdd5c438/hanzi-v4/.sites-checkout')
DATA=REPO/'dist/hsk'
def read(path):return json.loads(path.read_text())
vocab=read(DATA/'vocab_master.json');grammar=read(DATA/'grammar_master.json')
by_t=collections.defaultdict(list); by_id={w['id']:w for w in vocab}; g_by_id={x['id']:x for x in grammar}
for w in vocab:by_t[w['hanzi']].append(w)
punct=set('。？！，、；：')
base_schema=read(REPO/'v03/schemas/context_pack.schema.json')
all_packs=read(DATA/'v09_context_packs.json')
# v09 body, token IDs, target grammar, translations remain unchanged.
baseline_ids={t['v_id'] for p in all_packs for l in p['items'] for t in l['tokens'] if t['v_id']}
baseline_ids4={i for i in baseline_ids if by_id[i]['hsk30_level']==4}
question1=read(BASE/'old_questions.json');question2=read(BASE/'old_question2.json')
assert set(question1)==set(question2)=={p['pack_id'] for p in all_packs}
for p in all_packs:
 p.setdefault('title',p['topic']);p.setdefault('kind','dialogue')
 p['reading'].update(question1[p['pack_id']])
 p['reading_questions']=[p['reading'],question2[p['pack_id']]]
oov={'就座':'jiùzuò','以及':'yǐjí','支':'zhī','切':'qiē','成':'chéng','锅':'guō','通车':'tōngchē','手势':'shǒushì','聊天':'liáotiān','湿':'shī','老年人':'lǎoniánrén','输入':'shūrù','欣赏':'xīnshǎng','话':'huà','看望':'kànwàng','一下子':'yíxiàzi','享受':'xiǎngshòu','付款':'fùkuǎn','手续':'shǒuxù','实现':'shíxiàn','靠':'kào','行动':'xíngdòng','需求':'xūqiú','企业':'qǐyè','小李':'Xiǎo Lǐ','扇':'shàn','修不了':'xiūbuliǎo','找到':'zhǎodào'}
hom={'点':'v_hsk25_0033','会':'v_hsk25_0082','得':'v_hsk25_0332','还':'v_hsk25_0067','两':'v_hsk25_0111','站':'v_hsk25_0486','等':'v_hsk25_0334','过':'v_hsk25_0347','种':'v_hsk25_1959','干':'v_hsk25_1220','着':'v_hsk25_0490','地':'v_hsk25_0333','为':'v_hsk25_0875','重':'v_hsk25_1960','只':'v_hsk25_0975','过去':'v_hsk25_0660','生':'v_hsk25_1646'}
def pick(t,pack,line):
 if t=='等' and pack=='bank':return by_id['v_hsk25_1147']
 if t in hom:
  w=by_id[hom[t]];assert w['hanzi']==t
  return w
 items=by_t.get(t,[])
 if len(items)>1:raise AssertionError(('unresolved homograph',t,pack,line))
 return items[0] if items else None
def build_token(t,key,line):
 if t in punct:return {'t':t,'p':'','v_id':None}
 w=pick(t,key,line)
 if not w:
  assert t in oov,(t,key,line)
  return {'t':t,'p':oov[t],'v_id':None}
 p=w['pinyin']
 if t=='熟':p='shú'
 if t=='费用':p='fèiyòng'
 if t=='过':p='guò'
 assert '/' not in p,(t,p,key)
 return {'t':t,'p':p,'v_id':w['id']}
def notes(tokens):
 ts=[r['t'] for r in tokens]
 n=[]
 for t in ['得','过','种','干','着','地','为','重','只','熟']:
  if t in ts:n.append(t+' trong câu này đọc '+next(x['p'] for x in tokens if x['t']==t)+'.')
 if '一' in ts:n.append('一 ghi thanh từ điển yī; khi nói có thể biến điệu yí/yì theo âm tiếp theo, số thứ tự thường giữ yī.')
 if '不' in ts:n.append('不 ghi bù; trước thanh 4 thường đọc bú.')
 n.append('Đọc theo cụm ý, giữ trợ từ nhẹ 的、了、吗、吧; Pinyin ghi ở cấp từ, không phải bản ghi âm bản ngữ.')
 return ' '.join(n)
def hint(p,marked,zh):
 if marked:
  g=g_by_id[p['target_grammar_id']]
  return g['name_vi']+' — '+g['tier2']['formula']
 if '把' in zh:return 'Chú ý cấu trúc 把: đưa đối tượng chịu tác động lên trước động từ; đọc phần kết quả sau động từ.'
 if '如果' in zh:return '如果 giới thiệu điều kiện; hiểu mệnh đề sau là kết quả/việc cần làm nếu điều kiện xảy ra.'
 if '之后' in zh:return '之后 đứng sau sự kiện để chỉ thời điểm sau đó; tránh dịch ngược thứ tự hành động.'
 if '先' in zh and '再' in zh:return '先…再… dùng để nói thứ tự thực hiện.'
 return 'Đọc theo cụm ý và đối chiếu nghĩa tiếng Việt của câu; không tách một từ nhiều âm thành từng chữ riêng.'
created=[]
for f in sorted(BASE.glob('new_*.txt')):
 for row in f.read_text().splitlines():
  if not row.strip():continue
  if row.startswith('@'):
   key,topic,kind,gid=row[1:].split('|');assert gid in g_by_id
   pid='ctx_'+key+'_010'
   p={'pack_id':pid,'title':topic,'topic':topic,'kind':kind,'level':'hsk30_4','audio_ref':None,'items':[],'audit':{'verified':False,'native_reviewed':False,'fields':{'grammar':{'verified':False,'source':['AI original fictional practice v1.0','hsk30_2025_grammar_master']},'native_review':{'verified':False,'source':[]}}},'target_grammar_id':gid,
      'audio':{'kind':'tts','label_vi':'Giọng đọc tổng hợp (TTS) — không phải audio người bản ngữ','native_audio':False,'timestamps':None},'timestamps':None,'reading_questions':[]}
   created.append(p);continue
  fields=row.split('|')
  if fields[0]=='L':
   _,mark,seg,vi=fields;sp=mark.replace('*','') or 'N';has_target='*' in mark
   n=len(p['items'])+1
   tokens=[build_token(t,key,n) for t in seg.split()]
   zh=''.join(x['t'] for x in tokens)
   p['items'].append({'line_id':pid+'_l%02d'%n,'speaker':sp,'zh':zh,'vi':vi,'tokens':tokens,'vocab_ids':list(dict.fromkeys(t['v_id'] for t in tokens if t['v_id'])),'grammar_ids':[p['target_grammar_id']] if has_target else [],'phonetic_notes':notes(tokens),'sct2_trap_hint':hint(p,has_target,zh)})
  elif fields[0]=='Q':
   _,qz,qv,oz,ov,a,e=fields
   p['reading_questions'].append({'question_zh':qz,'question_vi':qv,'options_zh':oz.split('~'),'options_vi':ov.split('~'),'answer_index':int(a),'explanation_vi':e})
  elif fields[0]=='R':
   _,chunks,ans,vi=fields
   chunks=[''.join(c.split()) for c in chunks.split('~')]
   # Reorder tasks must not present answer order; punctuation omitted in fragments, shown in final answer.
   no_punc=lambda s: ''.join(c for c in s if c not in punct)
   if no_punc(''.join(chunks))==no_punc(ans):chunks=chunks[1:]+chunks[:1]
   p['rewrite']={'grammar_id':p['target_grammar_id'],'type':'reorder_chunks','prompt_vi':'Sắp xếp các cụm tiếng Trung thành câu đúng, sử dụng cấu trúc ngữ pháp: '+g_by_id[p['target_grammar_id']]['pattern']+'. Có thể thêm dấu câu.','chunks_zh':chunks,'answer_zh':ans,'answer_vi':vi}
  elif fields[0]=='S':
   _,prompt,phrases,zh,vi=fields
   phrases=[dict(zip(('zh','vi'),x.split('=>'))) for x in phrases.split('~')]
   p['speaking']={'duration_seconds':[45,60],'prompt_vi':prompt,'required_phrases':phrases,'model_zh':zh,'model_vi':vi,'assessment':'Tự nói đủ ý chính, dùng đúng cụm từ và ngữ pháp, nói rõ ràng. Câu mẫu do AI biên soạn, không phải đáp án duy nhất hay bản ghi âm bản ngữ.'}
  else:raise ValueError(fields[0])
for p in created:p['reading']=p['reading_questions'][0]
all_packs+=created
# Independent distractor-quality pass: question options stay on topic and draw on passage context without sharing the unique answer.
quality_overrides=read(BASE/'reading_quality_choices.json')
used_overrides=set()
for p in all_packs:
 for qi,q in enumerate(p['reading_questions'],1):
  key=p['pack_id'][4:]+':'+str(qi)
  if key in quality_overrides:
   q.update(quality_overrides[key]);used_overrides.add(key)
 p['reading']=p['reading_questions'][0]
assert used_overrides==set(quality_overrides)
assert len({p['pack_id'] for p in all_packs})==len(all_packs)
assert all(p['pack_id']!='ctx_qc_001' for p in all_packs)
audit=[]; all4=set();seen4=set(baseline_ids4)
for idx,p in enumerate(all_packs):
 validate({k:p[k] for k in base_schema['properties']},base_schema)
 assert len(p['items'])>=6 and len(p['items'])<=10
 assert p['audio']['timestamps'] is None and p['audio']['native_audio'] is False
 assert p['target_grammar_id'] in g_by_id
 assert any(p['target_grammar_id'] in l['grammar_ids'] for l in p['items'])
 assert all(i in g_by_id for l in p['items'] for i in l['grammar_ids'])
 assert len(p['reading_questions']) in (2,3)
 assert p['reading']==p['reading_questions'][0]
 for q in p['reading_questions']:
  assert q['question_zh'] and q['question_vi'] and q['explanation_vi']
  assert len(q['options_zh'])==len(q['options_vi'])==3
  assert len(set(q['options_zh']))==3 and q['answer_index'] in range(3)
 assert p['rewrite']['grammar_id']==p['target_grammar_id']
 if idx>=len(question1):
  strip=lambda x: collections.Counter(c for c in x if c not in punct)
  assert strip(''.join(p['rewrite']['chunks_zh']))==strip(p['rewrite']['answer_zh']),(p['pack_id'],p['rewrite'])
 assert len(p['speaking']['required_phrases'])>=3
 assert p['speaking']['model_zh'] and p['speaking']['model_vi']
 lex=[]
 for l in p['items']:
  assert ''.join(t['t'] for t in l['tokens'])==l['zh']
  assert l['vi'] and l['zh']
  assert set(l['vocab_ids'])=={x['v_id'] for x in l['tokens'] if x['v_id']}
  for t in l['tokens']:
   if t['t'] in punct:continue
   assert t['p']
   if t['v_id']:assert by_id[t['v_id']]['hanzi']==t['t'],(p['pack_id'],t)
   lex.append(t)
 matched=[t for t in lex if t['v_id']]
 cov=len(matched)/len(lex)
 target={t['v_id'] for t in matched if by_id[t['v_id']]['hsk30_level']==4};all4|=target
 assert cov>=.95,(p['pack_id'],cov)
 audit.append({'pack_id':p['pack_id'],'kind':p['kind'],'lines':len(p['items']),'reading_questions':len(p['reading_questions']),'lexical_tokens':len(lex),'matched_hsk_1_4_tokens':len(matched),'coverage':round(cov,4),'hsk4_unique_in_pack':len(target),'new_hsk4_unique_vs_earlier':len(target-seen4) if idx>=len(question1) else None,'unknown_tokens':[{'t':t['t'],'p':t['p']} for t in lex if not t['v_id']],'model_hanzi_length':len(re.findall(r'[\u3400-\u9fff]',p['speaking']['model_zh'])),'native_reviewed':False})
 seen4|=target
assert len(all4)>=500,len(all4)
tot={'packs':len(all_packs),'existing_packs':len(question1),'new_packs':len(created),'lines':sum(r['lines'] for r in audit),'reading_questions':sum(r['reading_questions'] for r in audit),'lexical_tokens':sum(r['lexical_tokens'] for r in audit),'matched_tokens':sum(r['matched_hsk_1_4_tokens'] for r in audit),'unique_hsk4_ids':len(all4),'baseline_hsk4_ids':len(baseline_ids4),'new_unique_hsk4_ids':len(all4-baseline_ids4),'min_coverage':min(r['coverage'] for r in audit)}
tot['coverage']=tot['matched_tokens']/tot['lexical_tokens']
report={'totals':tot,'coverage_method':'Manual lexical segmentation; exact HSK1–4 item ID form; punctuation excluded, proper nouns and noncatalog lexical units preserved, no character fallback. Only body items counted, not title/questions/rewrites/speaking. Original v0.9 body unchanged.','quality_flags':['AI original fictional educational texts; no independent native review.','Per-token pinyin uses contextual homograph selections for new texts; lexical citation tones, not timing/audio.','Reading answer indices and completeness checked automatically; content and translation authored/self-checked, not blind human testing.','TTS only, native recording/timestamps unavailable.'],'unique_hsk4_ids':sorted(all4),'packs_detail':audit}
(BASE/'contexts.json').write_text(json.dumps(all_packs,ensure_ascii=False,indent=2)+'\n')
(BASE/'context_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(tot,ensure_ascii=False,indent=2))
print('pack coverages:', [(a['pack_id'],a['coverage']) for a in audit])
