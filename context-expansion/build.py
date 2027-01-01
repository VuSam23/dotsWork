from pathlib import Path
import json,re,collections,copy,hashlib,random
from jsonschema import validate
P=Path(__file__).resolve().parent;R=P.parent;D=R/'dist/hsk'
def load(p):return json.loads(p.read_text())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
words=load(D/'v11_vocab_master.json'); byid={w['id']:w for w in words};by=collections.defaultdict(list)
for w in words:by[w['hanzi']].append(w)
gram={g['id']:g for g in load(D/'v11_grammar_master.json')}
missing=load(P/'missing_before.json');missingids={w['id'] for w in missing}
old=load(R/'v11/contexts.json')
mapping=dict(x.split('|') for x in (P/'normalize.txt').read_text().splitlines() if x.strip())
oov=dict(x.split('\t') for x in (P/'oov.tsv').read_text().splitlines() if x.strip())
punct=set('。！？，、；：“”')
default={'点':'0033','会':'0082','还':'0067','两':'0111','只':'0975','啊':'0301','长':'0314','得':'0332','地':'0333','等':'0334','过':'0347','过去':'0350','花':'0358','站':'0486','着':'0490','干':'0640','为':'0875','种':'0984','重':'1960','生':'1646'}
def norm(s):
 return [t for a in s.split() for t in (mapping.get(a,a) if a not in by else a).split()]
def buildtoken(t,prev,nxt):
 if t in punct:return dict(t=t,p='',v_id=None)
 if '#' in t:
  t,i=t.split('#'); w=byid['v_hsk25_'+i];assert w['hanzi']==t
 elif len(by[t])==1:w=by[t][0]
 elif len(by[t])>1:
  i=default[t]
  if t=='只' and prev=='一':i='0287'
  if t=='地' and nxt in ('上','下','面','里'):i='0589'
  if t=='点' and nxt=='名':i='0336'
  w=byid['v_hsk25_'+i]
 else:return dict(t=t,p=oov[t],v_id=None)
 py={'熟':'shú'}.get(t,w['pinyin'])
 assert '/' not in py,(t,py)
 return dict(t=t,p=py,v_id=w['id'])
def gid(s):return 'g_hsk4_2025_'+s if s.startswith('p') else s
def note(ts):
 words=[a['t'] for a in ts];n=[]
 for t in ts:
  if t['v_id'] and len(by[t['t']])>1:
   a=t['t']+' ở đây đọc '+t['p']+'.'
   if a not in n:n.append(a)
  if t['v_id'] and t['t'] in ('感','性','者','之'):
   a=t['t']+' là thành tố/phụ tố ngữ pháp trong cụm, không phải từ đứng độc lập trong câu.'
   if a not in n:n.append(a)
 if '一' in words:n.append('一: Pinyin gốc yī, thường biến điệu yí/yì theo thanh sau.')
 if '不' in words:n.append('不: Pinyin gốc bù, trước thanh 4 thường đọc bú.')
 return ' '.join(n+['Đọc theo cụm ý; Pinyin cấp từ, TTS chưa được người bản ngữ xác minh.'])
schema=load(R/'v03/schemas/context_pack.schema.json')
packs=[];report=[];selected=[]
for f in sorted(P.glob('packs-*.txt')):
 for row in f.read_text().splitlines():
  if not row.strip():continue
  a=row.split('|')
  if a[0].startswith('@'):
   code=a[0][1:];pid='ctx_x_'+code+'_011';g=gid(a[2]);assert g in gram
   phrases=[dict(zip(('zh','vi'),x.split('=>'))) for x in a[3].split('~')]
   p=dict(pack_id=pid,title=a[1],topic=a[1],kind='passage',level='hsk30_4',audio_ref=None,items=[],audit=dict(verified=False,native_reviewed=False,fields=dict(grammar=dict(verified=False,source=['AI original fictional practice; existing Hanzi Lab v1.1 vocabulary and grammar only']),native_review=dict(verified=False,source=[]))),target_grammar_id=g,audio=dict(kind='tts',label_vi='Giọng đọc tổng hợp (TTS) — chưa được người bản ngữ kiểm định',native_audio=False,timestamps=None),timestamps=None,reading_questions=[])
   packs.append(p)
  elif a[0].startswith('L'):
   assert len(a)==3,row
   tt=norm(a[1]); ts=[buildtoken(t,tt[i-1] if i else '',tt[i+1] if i+1<len(tt) else '') for i,t in enumerate(tt)]
   zh=''.join(t['t'] for t in ts);marked=a[0]=='L*'
   hint=gram[g]['name_vi']+' — '+gram[g]['tier2']['formula'] if marked else 'Đọc theo cụm ý; tự xác định hành động, đối tượng và quan hệ giữa các vế.'
   p['items'].append(dict(line_id=pid+'_l%02d'%(len(p['items'])+1),speaker='N',zh=zh,vi=a[2],tokens=ts,vocab_ids=list(dict.fromkeys(t['v_id'] for t in ts if t['v_id'])),grammar_ids=[g] if marked else [],phonetic_notes=note(ts),sct2_trap_hint=hint))
   if marked:
    x=[t['t'] for t in ts if t['t'] not in punct]
    # Preserve adjacent linguistic chunks; scramble order with stable per-pack seed.
    n=max(2,len(x)//4);chunks=[''.join(x[i:i+n]) for i in range(0,len(x),n)]
    shuffled=chunks[1::2]+chunks[::2]
    assert shuffled!=chunks
    p['rewrite']=dict(grammar_id=g,type='reorder_chunks',prompt_vi='Sắp xếp các cụm tiếng Trung theo câu nguồn, dùng đúng cấu trúc '+gram[g]['pattern']+'. Có thể thêm dấu câu.',chunks_zh=shuffled,answer_zh=zh,answer_vi=a[2])
  elif a[0]=='Q':
   assert len(a)==6,row
   z=a[3].split('~');v=a[4].split('~');assert len(z)==len(v)==5 and len(set(z))==5
   order=list(range(1,5));i=(len(packs)+len(p['reading_questions'])*2)%5;order.insert(i,0)
   p['reading_questions'].append(dict(question_zh=a[1],question_vi=a[2],options_zh=[z[j] for j in order],options_vi=[v[j] for j in order],answer_index=i,explanation_vi=a[5]))
  else:raise ValueError(row)
  if a[0]=='Q' and len(p['reading_questions'])==2:
   p['reading']=p['reading_questions'][0]
   # model is a short guided retelling from the passage, not a separate HSKK feature.
   body=''.join(x['zh'] for x in p['items'])
   for phrase in phrases:assert phrase['zh'] in body,(pid,phrase,body)
   p['speaking']=dict(duration_seconds=[45,60],prompt_vi='Kể lại tình huống “'+p['topic']+'” bằng lời của bạn: chuyện gì xảy ra, xử lý thế nào, kết quả hoặc điều rút ra. Dùng ba cụm từ gợi ý, không nhìn bài khi nói.',required_phrases=phrases,model_zh=body,model_vi=' '.join(x['vi'] for x in p['items']),assessment='Tự nói đủ ý, dùng đúng cụm từ gợi ý và cấu trúc; nói rõ ràng. Mẫu kể lại dựa trên bài đọc, do AI biên soạn, không phải bản ghi người bản ngữ.')
# Exact ID per body token, no title/question counting.
baseids={t['v_id'] for p in old for l in p['items'] for t in l['tokens'] if t['v_id']}
seen={i for i in baseids if byid[i]['hsk30_level']==4}
assert len(seen)==567 and len(missingids)==433 and not missingids&seen
for p in packs:
 validate({k:p[k] for k in schema['properties']},schema)
 assert 6<=len(p['items'])<=10 and len(p['reading_questions'])==2 and p['reading']==p['reading_questions'][0]
 assert set(p['speaking'])==set(old[0]['speaking'])
 assert set(p)==set(old[-1]),(set(p)-set(old[-1]),set(old[-1])-set(p))
 lex=[t for l in p['items'] for t in l['tokens'] if t['t'] not in punct]
 matched=[t for t in lex if t['v_id']]
 ids={t['v_id'] for t in matched if byid[t['v_id']]['hsk30_level']==4}
 cov=len(matched)/len(lex)
 assert cov>=.95,(p['pack_id'],cov)
 assert all(''.join(t['t'] for t in l['tokens'])==l['zh'] for l in p['items'])
 assert all(byid[t['v_id']]['hanzi']==t['t'] for t in matched)
 assert any(l['grammar_ids'] for l in p['items'])
 assert not p['audit']['native_reviewed'] and not p['audio']['native_audio']
 r=dict(pack_id=p['pack_id'],topic=p['topic'],coverage=cov,lexical_tokens=len(lex),matched_tokens=len(matched),new_ids=sorted(ids-seen),hsk4_ids=sorted(ids),oov=[{k:t[k] for k in ('t','p')} for t in lex if not t['v_id']])
 report.append(r);seen|=ids
remaining=missingids-seen
audit=dict(baseline_packs=len(old),new_packs=len(packs),total_packs=len(old)+len(packs),baseline_hsk4_ids=567,new_hsk4_ids=len(seen)-567,total_hsk4_ids=len(seen),remaining_ids=sorted(remaining),min_new_coverage=min(r['coverage'] for r in report),mean_weighted_new_coverage=sum(r['matched_tokens'] for r in report)/sum(r['lexical_tokens'] for r in report),new_questions=2*len(packs),new_lines=sum(len(p['items']) for p in packs),question_choices=5,coverage_method='Exact contextual ID, manually segmented lexical/grammatical units in passage body only; no arbitrary character fallback; punctuation excluded; grammar suffix IDs 感 性 者 之 count as contextual morphemes, not standalone lexical words.',quality='AI-authored, not native-reviewed; pinyin labels contextual citation readings, not acoustic verification.',packs=report)
dump(P/'new_contexts.json',packs);dump(P/'audit.json',audit)
for r in report: print(r['pack_id'],round(r['coverage']*100,2),len(r['new_ids']))
print('TOTAL',len(packs),len(seen),'MISSING',[(byid[i]['hanzi'],i) for i in sorted(remaining)])
