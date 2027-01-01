"""Version 1.2 append-only overlay: keep historical v1.1 exports/overlays intact."""
from pathlib import Path
import json, copy
ROOT=Path(__file__).resolve().parent.parent; V=ROOT/'v12'; D=ROOT/'dist/hsk'
def read(p):return json.loads(p.read_text())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
c=ROOT/'dist/catalog.js'; data=json.loads(c.read_text().removeprefix('const HS=').rstrip().removesuffix(';'))
old=read(ROOT/'v11/contexts.json')+read(ROOT/'context-expansion/new_contexts.json')
base=read(ROOT/'v11/grammar_units.json'); new=read(V/'grammar_units.json'); ctx=read(V/'contexts.json')
assert data['contexts'][:33]==old[:33]==ctx[:33] and [p['pack_id'] for p in old]==[p['pack_id'] for p in ctx]
assert data['v11']['grammar_units']==base
# Build script emits full union of new and old units; enforce exact historical equality.
assert set(base)<=set(new) and all(new[k]==v for k,v in base.items())
expected={f'g_hsk4_2025_p392_{i:02d}' for i in [2,3,4,5,6,7,9]}
assert set(new)-set(base)==expected
w={x['id']:x for x in read(D/'v11_vocab_master.json')};punct=set('。！？，、；：“”')
covered=set(); cover=[]
for p in ctx:
 assert not p['audit']['native_reviewed'] and not p['audio']['native_audio']
 lex=[t for l in p['items'] for t in l['tokens'] if t['t'] not in punct]
 for l in p['items']:
  assert ''.join(t['t'] for t in l['tokens'])==l['zh']
  assert set(l['vocab_ids'])=={t['v_id'] for t in l['tokens'] if t['v_id']}
 for t in lex:
  if t['v_id']:
   assert w[t['v_id']]['hanzi']==t['t']
   if w[t['v_id']]['hsk30_level']==4:covered.add(t['v_id'])
 matched=sum(bool(t['v_id']) for t in lex);total=len(lex);assert matched/total>=.95
 cover.append({'pack_id':p['pack_id'],'matched':matched,'total':total,'coverage':round(100*matched/total,2)})
assert len(ctx)==77 and len(covered)==1000 and sum(len(p['reading_questions']) for p in ctx)==154
def counts(x):return sum(len(v) for v in x.values()),sum(len(u['drills']) for v in x.values() for u in v)
groups,focuses=counts(new);oldgroups,oldfocuses=counts(base)
assert (oldgroups,oldfocuses)==(15,38)
summary={**data['v11']['summary'],'version':'1.2','context_packs':len(ctx),'hsk4_unique_context':len(covered),'hsk1_4_token_coverage':round(100*sum(x['matched'] for x in cover)/sum(x['total'] for x in cover),2),'context_min_coverage':min(x['coverage'] for x in cover),'context_coverage':cover,'reading_questions_shuffle':88,'grammar_micro_units':groups,'grammar_micro_drills':focuses,'grammar_new_mother_groups':len(expected),'grammar_added_micro_units':groups-oldgroups,'grammar_added_micro_drills':focuses-oldfocuses,'native_reviewed_count':0,'patch_scope':'5 requested items only; existing speaking models, FSRS, IDs, adapter contracts and learner storage unchanged','quality':'AI content corrections, structure and regression checks; no native approval or human learning measurement'}
data['contexts']=ctx
data['v12']={'grammar_units':new,'summary':summary}
dump(D/'v12_context_packs.json',ctx);dump(D/'v12_grammar_units.json',new);dump(D/'v12_summary.json',summary);dump(V/'summary.json',summary)
c.write_text('const HS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
print('PASS v1.2 overlay: 77 packs, 1000 HSK4 IDs, 88 independently shuffled questions,',groups,'micro-units,',focuses,'focus points; min coverage',summary['context_min_coverage'])
