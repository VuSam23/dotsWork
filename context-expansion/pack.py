"""Append-only context data update. Run after v11/pack.py; idempotent."""
from pathlib import Path
import json
P=Path(__file__).resolve().parent;R=P.parent;D=R/'dist/hsk'
def load(p):return json.loads(p.read_text())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
catalog=R/'dist/catalog.js';data=json.loads(catalog.read_text().removeprefix('const HS=').rstrip().removesuffix(';'))
old=load(R/'v11/contexts.json');new=load(P/'new_contexts.json');metrics=load(P/'audit.json')
assert data['contexts'][:len(old)]==old
assert len(old)==33 and len(new)==44
assert len({x['pack_id'] for x in old+new})==77
assert metrics['total_hsk4_ids']==1000 and metrics['remaining_ids']==[]
assert all(x['coverage']>=.95 for x in metrics['packs'])
base=load(R/'v11/summary.json')
coverage=base['context_coverage']+[dict(pack_id=r['pack_id'],matched=r['matched_tokens'],total=r['lexical_tokens'],coverage=round(r['coverage']*100,2)) for r in metrics['packs']]
summary={**base,'context_packs':len(old+new),'new_context_packs':base['new_context_packs']+len(new),'context_lines':base['context_lines']+metrics['new_lines'],'hsk4_unique_context':metrics['total_hsk4_ids'],'hsk1_4_token_coverage':round(100*sum(r['matched'] for r in coverage)/sum(r['total'] for r in coverage),2),'context_min_coverage':min(r['coverage'] for r in coverage),'context_coverage':coverage,'chinese_reading_questions':base['chinese_reading_questions']+metrics['new_questions'],'context_expansion_added_packs':44,'context_expansion_added_hsk4_ids':433,'context_expansion_note':'Exact unique IDs in passages, including bound morphemes; AI authored, not native approved or measured learning performance.'}
data['contexts']=old+new;data['v11']['summary']=summary
dump(D/'v11_context_packs.json',old+new);dump(D/'v11_summary.json',summary);dump(D/'v11_context_expansion_audit.json',metrics)
catalog.write_text('const HS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
print('PASS append-only overlay:',summary['context_packs'],summary['context_lines'],summary['chinese_reading_questions'],summary['hsk4_unique_context'],summary['hsk1_4_token_coverage'],summary['context_min_coverage'])
