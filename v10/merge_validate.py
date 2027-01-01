"""Merge independently authored v1.0 overlays; no source ID additions/removals.
auto_checked means structural validation, not linguistic/native accuracy."""
from pathlib import Path
import json,collections,re,unicodedata,hashlib,subprocess
from jsonschema import validate
P=Path('v10');D=Path('dist/hsk');W=Path('/workspace/scratch/1047fdd5c438/v10-work')
def load(p):return json.loads(p.read_text())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
wordlist=load(D/'vocab_master.json');words={v['id']:v for v in wordlist};core={k for k,v in words.items() if v['hsk30_level']==4}
baseline=load(P/'source_baseline.json')['canonical_sha256']
def digest(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
assert digest(wordlist)==baseline['vocab_master'] and len(words)==len(wordlist)==2000 and len(core)==1000
pilot=load(P/'pilot_tier2.json');tier=dict(pilot)
for i in range(1,5):
 b=[x for x in wordlist if x['hsk30_level']==4 and not x.get('tier2')][(i-1)*246:i*246]; path=P/f'tier2_batch{i}.json';t=load(path)
 assert set(t)=={x['id'] for x in b} and len(t)==246 and not set(t)&set(tier),(i,len(t))
 dump(P/f'tier2_batch{i}.json',t);tier.update(t)
for file in ['qa_batch1.json','qa_batch34.json']:
 path=P/file
 if path.exists():
  patch=load(path);assert set(patch)<=core
  for k,x in patch.items():tier[k]={**tier[k],**x}
  dump(P/file,patch)
assert set(tier)==core
need=load(Path('v09/needs_review.json'))
# resolved item preserved as historical record; only remaining unresolved list excludes it.
resolved=[x for x in need['meaning_vi'] if x['id']=='v_hsk25_1363']
need['meaning_vi']=[x for x in need['meaning_vi'] if x['id']!='v_hsk25_1363']
newneeds=[]; allids=set(words)
cfields={'type':'object','required':['zh','pinyin','vi'],'properties':{'zh':{'type':'string','minLength':1},'pinyin':{'type':'string','minLength':1},'vi':{'type':'string','minLength':1}}}
schema={'type':'object','required':['collocations','vn_trap','confusing_pairs','review_status','native_reviewed'],'properties':{'collocations':{'type':'array','minItems':2,'maxItems':2,'items':cfields},'vn_trap':{'type':['string','null']},'confusing_pairs':{'type':'array','items':{'type':'object','required':['target_id','target_word','distinction_note'],'properties':{'target_id':{'type':['string','null']},'target_word':{'type':'string','minLength':1},'distinction_note':{'type':'string','minLength':1}}}},'review_status':{'const':'ai_reviewed'},'native_reviewed':{'const':False}}}
pair_total=0; with_pair=0
for id,t in tier.items():
 w=words[id]
 validate(t,schema)
 assert len({x['zh'] for x in t['collocations']})==2,(id,'duplicate')
 assert all(re.search(r'[\u3400-\u9fff]',c['zh']) and re.search(r'[A-Za-z]',c['pinyin']) and not re.search(r'[\u3400-\u9fff]',c['pinyin']) for c in t['collocations'])
 assert all(x['zh'] and x['vi'] and x['pinyin'] for x in t['collocations'])
 for c in t['collocations']:
  if w['hanzi'] not in c['zh']:
   # legitimate split with intervening text: require ordered characters and human/AI review, not string hallucination.
   assert re.search('.*'.join(map(re.escape,w['hanzi'])),c['zh']),(id,c)
 for p in t['confusing_pairs']:
  if p['target_id'] is not None:
   assert p['target_id'] in allids and words[p['target_id']]['hanzi']==p['target_word'],(id,p)
  assert p['target_word']!=w['hanzi'] or p['target_id']!=id
 pair_total+=len(t['confusing_pairs']);with_pair+=bool(t['confusing_pairs'])
 t['confusable_ids']=list(dict.fromkeys(p['target_id'] for p in t['confusing_pairs'] if p['target_id']))
 t.update(auto_checked=True,ai_reviewed=True,native_reviewed=False)
 flags=t.get('needs_review') or []
 if id in ['v_hsk25_1771','v_hsk25_1951']:
  resolved.append({'id':id,'tier2_source_flags':flags,'resolution':'Ví dụ thay thế được hiển thị, bản nguồn giữ nguyên.'});flags=[];t['needs_review']=[]
 if not t['confusing_pairs']:flags=list(flags)+['Chưa có cặp nghĩa đủ căn cứ để dạy.']
 if not t['vn_trap']:flags=list(flags)+['Chưa ghi nhận bẫy dịch riêng.']
 if flags:newneeds.append({'id':id,'reason':' · '.join(str(f) for f in flags)})
need['tier2']=newneeds
dump(P/'tier2.json',tier);dump(P/'needs_review.json',need);dump(P/'resolved_v09.json',resolved);dump(P/'tier2_schema.json',schema)
chars=load(P/'hanzi_base_enriched.json');bychar={x['id']:x for x in chars}
assert len(chars)==len(bychar)==1096
assert digest([{k:v for k,v in c.items() if k!='confusing_lookalikes'} for c in chars])==baseline['hanzi_base']
for c in chars:
 assert all(bychar[x['target_id']]['char']==x['target_char'] and x['target_id']!=c['id'] for x in c['confusing_lookalikes'])
validate(chars,load(Path('v03/schemas/hanzi_base.schema.json')))
ctx=load(P/'contexts.json')
oldctx=load(Path('v09/context_packs.json'));old={x['pack_id']:x for x in oldctx}
assert len(ctx)==len({x['pack_id'] for x in ctx}) and len(ctx)>12 and set(old)<={x['pack_id'] for x in ctx}
exposed=set();coverage=[];qcount=0;gids={x['id'] for x in load(D/'grammar_master.json')};lineids=set()
for p in ctx:
 assert p['audio']['kind']=='tts' and p['audio']['native_audio'] is False and p['audio']['timestamps'] is None
 if p['pack_id'] in old:
  assert p['items']==old[p['pack_id']]['items'],'original dialogue changed'
 assert 1<=len(p['items'])<=10
 assert p.get('reading') and p.get('rewrite') and p.get('speaking')
 questions=p.get('reading_questions') or [p['reading']]
 for q in questions:
  assert q.get('question_zh') and len(q['options_zh'])>=3 and len(set(q['options_zh']))==len(q['options_zh']) and 0<=q['answer_index']<len(q['options_zh'])
  assert q['explanation_vi']
 qcount+=len(questions)
 total=matched=0
 for l in p['items']:
  assert l['line_id'] not in lineids;lineids.add(l['line_id'])
  assert ''.join(t['t'] for t in l['tokens'])==l['zh'] and l['vi'] and l['phonetic_notes'] and l['sct2_trap_hint']
  assert set(l['grammar_ids'])<=gids and set(l['vocab_ids'])<=allids
  ids=set()
  for t in l['tokens']:
   if not re.search('[\u3400-\u9fff]',t['t']):continue
   total+=1
   k=t.get('v_id')
   if k is not None:
    assert k in words and words[k]['hanzi']==t['t'],(p['pack_id'],k,t)
    matched+=1;ids.add(k)
    if k in core:exposed.add(k)
  assert ids==set(l['vocab_ids']),(p['pack_id'],l['line_id'],ids,set(l['vocab_ids']))
 assert total>0 and matched/total>=.95,(p['pack_id'],matched,total)
 coverage.append({'pack_id':p['pack_id'],'matched':matched,'total':total,'coverage':round(100*matched/total,2)})
assert len(exposed)>=500
units=load(P/'grammar_units.json')
assert set(units)<=gids
assert sorted(d['focus'] for u in units['g_hsk4_2025_p392_08'] for d in u['drills'])==sorted('按时 从来 赶紧 赶快 已 忽然 将 将要 从 本来'.split())
assert all(2<=len(u['drills'])<=3 for u in units['g_hsk4_2025_p392_08'])
cor=load(P/'example_corrections.json')
assert cor['v_hsk25_1363']['zh']=='我们要降低手机使用频率。'
assert cor['v_hsk25_1363']['old_zh']==words['v_hsk25_1363']['example']['zh']
drills=load(P/'contrast_drills.json');assert len(drills)>=25
for d in drills:
 assert d['answer_zh'] in d['options'] and len(set(d['options']))==2 and d['prompt_zh'].count('___')==1 and set(d['vocab_ids'])<=allids
 assert d['native_reviewed'] is False
summary={'version':'1.0','source_vocab_ids_preserved':2000,'hsk4_total':1000,'tier2_complete':len(tier),'tier2_new':984,'tier2_collocations':sum(len(v['collocations']) for v in tier.values()),'tier2_with_pair':with_pair,'tier2_confusing_pairs':pair_total,'tier2_flags':len(newneeds),'lookalike_chars':sum(bool(x['confusing_lookalikes']) for x in chars),'lookalike_links':sum(len(x['confusing_lookalikes']) for x in chars),'pinyin_clean_count':2000,'context_packs':len(ctx),'new_context_packs':len(ctx)-12,'context_lines':len(lineids),'hsk4_unique_context':len(exposed),'hsk1_4_token_coverage':round(100*sum(x['matched'] for x in coverage)/sum(x['total'] for x in coverage),2),'context_min_coverage':min(x['coverage'] for x in coverage),'context_coverage':coverage,'chinese_reading_questions':qcount,'grammar_micro_units':sum(len(x) for x in units.values()),'grammar_micro_drills':sum(len(y['drills']) for x in units.values() for y in x),'contrast_drills':len(drills),'needs_review_counts':{k:len(v) for k,v in need.items()},'native_reviewed_count':0,'correction_note':'Original example preserved; derived card uses 降低手机使用频率.','quality':'AI item-level authored and auto structural checked, not native validation or measured learner outcome'}
# v09 preserve original reports, runtime adds new summary.
dump(P/'summary.json',summary)
print(json.dumps(summary,ensure_ascii=False,indent=2))
print('PASS v1.0 merge schema/ID integrity, original 2000 preserved, 1000 tier2, 500+ unique coverage, all token joins and exercise refs')
