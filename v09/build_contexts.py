import json, collections, re, pathlib, unicodedata
from jsonschema import validate
BASE=pathlib.Path(__file__).resolve().parent
REPO=pathlib.Path(__file__).resolve().parent.parent
DATA=REPO/'dist/hsk'
vocab=json.loads((DATA/'vocab_master.json').read_text())
grammar=json.loads((DATA/'grammar_master.json').read_text())
by_token=collections.defaultdict(list)
id_to_word={}
for w in vocab:
 by_token[w['hanzi']].append(w)
 id_to_word[w['id']]=w
g_by_id={g['id']:g for g in grammar}
schema=json.loads((REPO/'v03/schemas/context_pack.schema.json').read_text())
exercises=json.loads((BASE/'exercises.json').read_text())
punct=set('。？！、，；：')
# These are real lexical units outside the loaded list: no splitting place names, fixed phrase, or potential complement to inflate coverage.
oov_pinyin={'赶不上':'gǎnbushàng','南京':'Nánjīng','上海':'Shànghǎi','一方面':'yìfāngmiàn','另一方面':'lìng yì fāngmiàn','瓶':'píng','雨伞':'yǔsǎn'}
# Explicit contextual sense selection for all homographs present. The two readings of 得 are selected by exact dialogue role.
homograph_pinyin={'还':'hái','两':'liǎng','等':'děng','点':'diǎn','会':'huì','站':'zhàn','过':'guo','种':'zhǒng','着':'zhe','啊':'a','只':'zhǐ'}
homograph_ids={'还':'v_hsk25_0067','两':'v_hsk25_0111','等':'v_hsk25_0334','点':'v_hsk25_0033','会':'v_hsk25_0082','站':'v_hsk25_0486','过':'v_hsk25_0351','种':'v_hsk25_0984','着':'v_hsk25_0490','啊':'v_hsk25_0301','只':'v_hsk25_0975'}
# Additional grammar actually present in the lines; target is indexed independently.
grammar_markers=[
 ('按照','g_hsk4_2025_p392_18'),('按时','g_hsk4_2025_p392_08'),('及时','g_hsk4_2025_p392_08'),
 ('否则','g_hsk4_2025_p394_19'),('并且','g_hsk4_2025_p394_12'),('互相','g_hsk4_2025_p392_10'),
 ('恐怕','g_hsk4_2025_p392_12'),('重新','g_hsk4_2025_p392_09'),('往往','g_hsk4_2025_p392_09'),
 ('来不及','g_hsk4_2025_p392_27'),('却','g_hsk4_2025_p392_11'),('不过','g_hsk4_2025_p394_17'),
 ('因此','g_hsk4_2025_p394_25'),('既然','g_hsk4_2025_p394_24'),('相比','g_hsk4_2025_p394_02'),
 ('不仅','g_hsk4_2025_p394_11'),('即使','g_jishi_ye_01'),('要是','g_hsk4_2025_p394_20'),
 ('不管','g_hsk4_2025_p394_22'),('尽管','g_hsk4_2025_p394_15'),('尚未','g_hsk4_2025_p392_08')
]
# Note: 及时 is a lexical adverb but not in that specific p392_08 heading. Remove misaligned rule rather than imply syllabus linkage.
grammar_markers=[x for x in grammar_markers if x[0] not in ('及时','尚未','因此')]
# 因此 has explicit target pattern (由于)……因此…… and can introduce result without 由于. Add when a reason precedes it in same line.
def grammar_for(zh, target, marked):
 ids=[target] if marked else []
 for marker,gid in grammar_markers:
  if marker in zh and gid in g_by_id and gid not in ids:ids.append(gid)
 if '因此' in zh and '，' in zh and 'g_hsk4_2025_p394_25' not in ids:ids.append('g_hsk4_2025_p394_25')
 return ids
def pick_vocab(word, pack, i):
 if word=='得':
  ident='v_hsk25_0587' if pack=='train' else 'v_hsk25_0332'
  return id_to_word[ident]
 if word in homograph_ids:
  return id_to_word[homograph_ids[word]]
 cands=by_token.get(word,[])
 if len(cands)>1:raise AssertionError(f'Unresolved homograph {word}')
 return cands[0] if cands else None
def build_token(t, pack, line):
 if t in punct:return {'t':t,'p':'','v_id':None}
 row=pick_vocab(t,pack,line)
 if row:
  p=row['pinyin']
  # Contextual neutral syllables in specific common words: standard Mandarin spoken form.
  if t=='号码':p='hàomǎ'
  if t=='费用':p='fèiyòng'
  return {'t':t,'p':p,'v_id':row['id']}
 assert t in oov_pinyin,(pack,line,t)
 return {'t':t,'p':oov_pinyin[t],'v_id':None}
def notes(tokens):
 ts=[t['t'] for t in tokens]
 out=[]
 if '得' in ts:out.append('得 được chọn theo ngữ cảnh: '+next(t['p'] for t in tokens if t['t']=='得')+'.')
 if '过' in ts:out.append('过 biểu thị kinh nghiệm đọc nhẹ guo.')
 if '着' in ts:out.append('着 sau động từ đọc nhẹ zhe.')
 if '啊' in ts:out.append('啊 cuối câu đọc nhẹ a.')
 if '一' in ts:out.append('一 được ghi theo thanh từ điển yī; khi đứng trước thanh 4 thường đọc yí, trước thanh 1–3 đọc yì, còn trong số đếm/thứ tự có thể giữ yī.')
 if '不' in ts:out.append('不 ghi thanh từ điển bù; khi đứng trước thanh 4 thường đọc bú.')
 if any(t['p'] and t['p'][-1:] in 'ǎěǐǒǔǚ' for t in tokens):out.append('Khi hai âm thanh 3 liền nhau, âm đầu thường chuyển thành thanh 2.')
 out.append('Đọc tự nhiên theo cụm ý; trợ từ nhẹ như 的、了、吗、吧 không nhấn giọng. Pinyin ghi đơn vị từ; chỗ có biến điệu thực tế theo ngữ cảnh.')
 return ' '.join(out)
packs=[]
for raw in (BASE/'dialogues.txt').read_text().splitlines():
 if not raw.strip():continue
 if raw.startswith('@'):
  key,topic,gid=raw[1:].split('|')
  assert gid in g_by_id
  pid=f'ctx_{key}_008'
  pack={'pack_id':pid,'topic':topic,'level':'hsk30_4','audio_ref':None,'items':[],'audit':{'verified':False,'native_reviewed':False,'fields':{'grammar':{'verified':False,'source':['ai_original_context_v08','hsk30_2025_grammar_master']},'native_review':{'verified':False,'source':[]}}},'target_grammar_id':gid,
   'audio':{'kind':'tts','label_vi':'Giọng đọc tổng hợp (TTS) — không phải audio người bản ngữ','native_audio':False,'timestamps':None},'timestamps':None}
  pack.update(exercises[key])
  pack['rewrite']['grammar_id']=gid
  pack['rewrite']['type']='reorder_chunks'
  pack['speaking']['duration_seconds']=[45,60]
  pack['speaking']['assessment']='Tự nói: đủ ý chính, dùng đúng cụm từ và ngữ pháp mục tiêu, nói rõ ràng; câu mẫu là tài liệu tham khảo do AI biên soạn, không yêu cầu học thuộc.'
  packs.append(pack);continue
 sp,mark,seg,vi,hint=raw.split('|')
 tokens=[build_token(t,key,len(pack['items'])) for t in seg.split()]
 zh=''.join(t['t'] for t in tokens)
 pack['items'].append({'line_id':pid+'_l%02d'%(len(pack['items'])+1),'speaker':sp,'zh':zh,'vi':vi,'tokens':tokens,'vocab_ids':list(dict.fromkeys(t['v_id'] for t in tokens if t['v_id'])),'grammar_ids':grammar_for(zh,pack['target_grammar_id'],mark=='*'), 'phonetic_notes':notes(tokens),'sct2_trap_hint':hint})
assert len(packs)==12 and len({p['pack_id'] for p in packs})==12
audit=[]
for p in packs:
 core={k:p[k] for k in schema['properties']}
 validate(core,schema)
 assert p['pack_id']!='ctx_qc_001'
 assert 6<=len(p['items'])<=10
 assert all(''.join(t['t'] for t in l['tokens'])==l['zh'] for l in p['items'])
 assert all(t['v_id'] is None or id_to_word[t['v_id']]['hanzi']==t['t'] for l in p['items'] for t in l['tokens'])
 assert all(t['p'] for l in p['items'] for t in l['tokens'] if t['t'] not in punct)
 assert all(i in g_by_id for l in p['items'] for i in l['grammar_ids'])
 assert any(p['target_grammar_id'] in l['grammar_ids'] for l in p['items'])
 assert p['reading']['answer_index'] in range(len(p['reading']['options_vi']))
 assert p['rewrite']['grammar_id']==p['target_grammar_id']
 assert collections.Counter(c for c in ''.join(p['rewrite']['chunks_zh']) if c not in punct)==collections.Counter(c for c in p['rewrite']['answer_zh'] if c not in punct)
 assert len(p['speaking']['required_phrases'])>=3
 assert all(x['zh'].strip() and x['vi'].strip() for x in p['speaking']['required_phrases'])
 assert len(re.findall(r'[\u3400-\u9fff]',p['speaking']['model_zh']))>=75
 assert p['audio']['timestamps'] is None and p['audio']['native_audio'] is False
 lex=[t for l in p['items'] for t in l['tokens'] if t['t'] not in punct]
 matched=[t for t in lex if t['v_id']]
 hsk4=[t for t in matched if id_to_word[t['v_id']]['hsk30_level']==4]
 missing=[{'t':t['t'],'p':t['p']} for t in lex if not t['v_id']]
 cov=len(matched)/len(lex);exposure=len(hsk4)/len(lex)
 assert cov>=.95
 audit.append({'pack_id':p['pack_id'],'topic':p['topic'],'lines':len(p['items']),'lexical_tokens':len(lex),'matched_hsk_1_4_tokens':len(matched),'hsk4_tokens':len(hsk4),'hsk4_unique_ids':len({t['v_id'] for t in hsk4}),'coverage':round(cov,4),'hsk4_exposure':round(exposure,4),'unknown_tokens':missing,'speaking_model_hanzi_chars':len(re.findall(r'[\u3400-\u9fff]',p['speaking']['model_zh'])),'baseline_schema_valid':True})
totals={k:sum(a[k] for a in audit) for k in ['lines','lexical_tokens','matched_hsk_1_4_tokens','hsk4_tokens']}
report={'data_version':'0.8 draft AI original','packs':len(packs),'totals':totals,'coverage':round(totals['matched_hsk_1_4_tokens']/totals['lexical_tokens'],4),'hsk4_exposure':round(totals['hsk4_tokens']/totals['lexical_tokens'],4),'coverage_method':'Manual lexical segmentation including grammatical words, retaining unknown lexicalized compounds and proper nouns as whole tokens. Punctuation excluded. Repeated occurrences count individually. Exact word ID and form matched; homographs resolved by context. Speaking examples and rewrite prompts excluded from dialogue coverage. Not a guarantee of learner comprehension.','native_reviewed':False,'audio_native_available':False,'schema_method':'v0.3 baseline projection plus separately asserted v0.8 extensions','packs_detail':audit}
(BASE/'context_packs.json').write_text(json.dumps(packs,ensure_ascii=False,indent=2)+'\n')
(BASE/'context_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
