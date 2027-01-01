"""Build v1.1 runtime overlay. Original v10 and older snapshots preserved."""
from pathlib import Path
import json,sys,runpy,copy,hashlib
P=Path('v11'); D=Path('dist/hsk'); catalog=Path('dist/catalog.js')
def read(p):return json.loads(Path(p).read_text())
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
# Rebuild from historical v1.0 snapshots before writing derived v1.1 overlays.
runpy.run_path('v10/pack.py')
data=json.loads(catalog.read_text().removeprefix('const HS=').rstrip().removesuffix(';'))
base=copy.deepcopy(data)
sys.path.insert(0,str(P.resolve()))
from patch_vocab_runtime import apply_vocab,validate
patch=read(P/'vocab_patch.json');master=read(D/'v10_vocab_master.json')
newmaster=validate(data,patch,master)
data=apply_vocab(data,patch)
dump(D/'v11_vocab_patch.json',patch);dump(D/'v11_vocab_master.json',newmaster)
ctx=read(P/'contexts.json');ctxmetrics=read(P/'context_audit.json')
assert len(ctx)==33 and sum(len(x['items']) for x in ctx)==222 and sum(len(x['reading_questions']) for x in ctx)==66
assert [x['pack_id'] for x in ctx]==[x['pack_id'] for x in base['contexts']]
assert all(''.join(t['t'] for t in line['tokens'])==line['zh'] for x in ctx for line in x['items'])
data['contexts']=ctx;dump(D/'v11_context_packs.json',ctx)
units=read(P/'grammar_units.json');gp=read(P/'grammar_master_patch.json')
data['v11']['grammar_units']=units;data['v11']['grammar_master_patch']=gp
for g in data['grammar']:
 if g['id'] in gp:
  g['tier2'].update({k:v for k,v in gp[g['id']].items() if k in ('formula','when_to_use','vn_trap')})
dump(D/'v11_grammar_master.json',data['grammar']);dump(D/'v11_grammar_units.json',units)
assert [g['id'] for g in data['grammar']]==[g['id'] for g in base['grammar']]
drills=read(P/'drills.json');assert len(drills)==73 and len({d['id'] for d in drills})==73
data['v11']['drills']=drills;dump(D/'v11_drills.json',drills)
summary={**base['v10']['summary'],'version':'1.1','audio_contextual_routes':22,'tone_labels_separated':32,'vocab_example_corrections':13,'context_packs_corrected':10,'hsk4_unique_context':ctxmetrics['hsk4_unique_context'],'hsk1_4_token_coverage':ctxmetrics['hsk1_4_token_coverage'],'context_min_coverage':ctxmetrics['context_min_coverage'],'context_coverage':ctxmetrics['context_coverage'],'grammar_micro_units':sum(len(x) for x in units.values()),'grammar_micro_drills':sum(len(u['drills']) for x in units.values() for u in x),'contrast_drills':27,'audit_probes':46,'native_reviewed_count':0,'quality':'AI corrections and structural validation only; no native approval or learner performance claim'}
data['v11']['summary']=summary;dump(P/'summary.json',summary);dump(D/'v11_summary.json',summary)
assert data['words']==base['words'] and data['v10']==base['v10'] and data['v09']==base['v09']
catalog.write_text('const HS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
print('PASS v1.1 overlays and ID preservation',summary['hsk4_unique_context'],summary['grammar_micro_units'],summary['grammar_micro_drills'])
