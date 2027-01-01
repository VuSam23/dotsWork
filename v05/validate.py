import json, sys
from pathlib import Path
from jsonschema import validate
d=Path('dist/hsk'); v=Path('v05')
def get(p):return json.loads(p.read_text())
vocab=get(d/'vocab_master.json'); core={w['id']:w for w in vocab if w['hsk30_level']==4}
grammar=get(d/'grammar_master.json'); ex=get(v/'grammar_ex.json'); patch=get(v/'vocab_patch.json'); trans=get(v/'example_vi.json')
validate(grammar,get(Path('v03/schemas/grammar_master.schema.json')))
assert len({w['id'] for w in vocab})==2000 and len(core)==1000
assert len({g['id'] for g in grammar})==len(grammar)
assert all(g['id'] in ex or g['id'] in {'g_jishi_ye_01','g_ba_01','g_yinwei_01','g_suiran_01'} for g in grammar if g['id'] not in {g['id'] for g in get(Path('v03/legacy/grammar_master.json'))})
assert all(id in core for id in patch)
assert set(trans)==set(core)
assert sum(g['hsk30_level']==4 for g in grammar)==94
assert all(id in ex for id in [g['id'] for g in grammar])
assert all(x['listening']['text_zh']!=x['production']['reference_zh'] for id,x in ex.items() if id.startswith('g_hsk4_2025_'))
assert sum(w['status']=='pending' and patch.get(id,{}).get('ready_for_study',False) for id,w in core.items())==96
for id,t in trans.items():
 assert isinstance(t,dict) and t.get('vi','').strip() and t.get('review_status')
for id,a in patch.items():
 assert isinstance(a,dict)
 if a.get('ready_for_study'):
  assert a.get('meaning_vi','').strip() and a.get('review_status')
 if a.get('example_override'):
  e=a['example_override']; assert e.get('zh','').strip() and core[id]['hanzi'] in e['zh']
assert not any(g['audit']['fields']['native_review']['verified'] for g in grammar)
print('HSK4 vocab',len(core),'Patch',len(patch),'AI ready original pending',sum(w['status']=='pending' and patch.get(id,{}).get('ready_for_study',False) for id,w in core.items()),'VI examples',len(trans),'HSK4 grammar',sum(g['hsk30_level']==4 for g in grammar))
