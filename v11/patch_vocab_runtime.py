"""Attach v1.1 vocabulary overlay to a prebuilt v1.0 (or integrated v1.1) catalog.

Preserves data['words'], v05/v09/v10 overlays and provenance. This script is
idempotent. Import apply_vocab(data) from a unified builder, or call:
  python v11/patch_vocab_runtime.py --check
  python v11/patch_vocab_runtime.py --apply
Only --apply writes dist/catalog.js and the derived v11 files. Root integrator
is responsible for calling --apply after the unified build if desired.
"""
import argparse, copy, json
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
D=ROOT/'dist'/'hsk'
P=ROOT/'v11'
CATALOG=ROOT/'dist'/'catalog.js'

def read(p):return json.loads(p.read_text())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def load_catalog(path=CATALOG):
 return json.loads(path.read_text().removeprefix('const HS=').rstrip().removesuffix(';'))
def apply_vocab(data, patch=None):
 patch=copy.deepcopy(patch or read(P/'vocab_patch.json'))
 ids={x['id']:x for x in data['words']}
 assert all(ids[x]['hsk30_level']==4 for group in ('audio_by_id','tone_by_id','example_corrections','tier2_corrections') for x in patch[group])
 assert len(patch['audio_by_id'])==22
 assert len(patch['tone_by_id'])==32
 assert len(patch['example_corrections'])==13
 data.setdefault('v11',{})['vocab']=patch
 return data

def effective_v11_master(v10, patch):
 """Derived standalone learning snapshot; not substituted for original source."""
 effective=[]
 for original in v10:
  w=copy.deepcopy(original);k=w['id']
  e=patch['example_corrections'].get(k)
  if e:
   assert w['example']['zh']==e['expected_zh'] and w['example']['pinyin']==e['expected_pinyin'],(k,'unexpected example source change')
   w['example_v10']=copy.deepcopy(w['example'])
   w['example'].update({f:e[f] for f in ('vi','en') if f in e})
   w['example_v11_correction']=copy.deepcopy(e)
  t=patch['tier2_corrections'].get(k)
  if t:
   w['tier2_v10']=copy.deepcopy(w['tier2'])
   w['tier2'].update({f:t[f] for f in ('vn_trap','pronunciation_vi') if f in t})
   w['tier2_v11_correction']=copy.deepcopy(t)
  a=patch['audio_by_id'].get(k)
  if a:w['pronunciation_context_v11']=copy.deepcopy(a)
  t=patch['tone_by_id'].get(k)
  if t:w['tone_display_v11']=copy.deepcopy(t)
  effective.append(w)
 assert [x['id'] for x in effective]==[x['id'] for x in v10]
 return effective

def validate(data,patch,master):
 ids={x['id']:x for x in master}
 assert len(ids)==2000
 assert sum(x['hsk30_level']==4 for x in master)==1000
 assert len(patch['resolved_translation_ids'])==12
 assert set(patch['resolved_translation_ids'])=={x for x,e in patch['example_corrections'].items() if 'vi'in e}
 expected={x['id'] for x in master if x.get('tone_data') and x['tone_data']['tone_pattern'] is not None and x['tone_data']['lexical_tone_pattern'] is None}
 assert set(patch['tone_by_id'])==expected
 for id,t in patch['tone_by_id'].items():
  raw=ids[id]['tone_data'];r=raw['readings'][0]
  assert t['source_pattern']==raw['tone_pattern'] and t['source_pinyin']==raw['source_pinyin']
  assert t['dictionary_pattern']==r['dictionary_tone_pattern'] and t['dictionary_candidates']==r['dictionary_tone_candidates']
  assert t['lexical_pattern'] is None and t['lexical_status']=='unresolved' and not t['sandhi_verified'] and not t['native_reviewed']
 assert patch['audio_by_id']['v_hsk25_1086']['zh']=='重写作业'
 assert patch['audio_by_id']['v_hsk25_1960']['zh']=='箱子很重'
 assert all(a['focus']==ids[id]['hanzi'] and a['reading'] in ids[id]['pinyin'].split('/') and not a['verified_audio'] and not a['native_reviewed'] for id,a in patch['audio_by_id'].items())
 assert patch['example_corrections']['v_hsk25_1363']['en']=='We need to reduce how often we use our phones.'
 assert 'tần suất' in ids['v_hsk25_1363']['example']['vi']
 # Both roles retained: source HSK fèiyong and dictionary fèiyòng
 assert 'fèiyong' in patch['tone_by_id']['v_hsk25_1200']['note_vi'] and 'fèiyòng' in patch['tone_by_id']['v_hsk25_1200']['note_vi']
 assert all(not e['native_reviewed'] for e in patch['example_corrections'].values())
 before=copy.deepcopy(data)
 apply_vocab(data,patch)
 assert all(data[k]==before[k] for k in before if k!='v11')
 if 'v11' in before:assert all(data['v11'][k]==v for k,v in before['v11'].items() if k!='vocab')
 v11=effective_v11_master(master,patch)
 out={x['id']:x for x in v11}
 assert len(v11)==len(master)
 for id,w in out.items():
  old=ids[id]
  if id in patch['example_corrections']:
   assert w['example_v10']==old['example']
   assert w['example']['zh']==old['example']['zh'] and w['example']['pinyin']==old['example']['pinyin']
   assert w.get('example_original')==old.get('example_original')
   for key in ('en','vi'):
    if key in patch['example_corrections'][id]:assert w['example'][key]==patch['example_corrections'][id][key]
  else:assert w.get('example')==old.get('example')
  assert w.get('tone_data')==old.get('tone_data')
  assert w.get('word_metadata')==old.get('word_metadata')
 assert apply_vocab(data,patch)==data # Idempotent.
 return v11

def main():
 parser=argparse.ArgumentParser()
 x=parser.add_mutually_exclusive_group(required=True);x.add_argument('--check',action='store_true');x.add_argument('--apply',action='store_true')
 args=parser.parse_args()
 data=load_catalog();patch=read(P/'vocab_patch.json');v10=read(D/'v10_vocab_master.json')
 v11=validate(data,patch,v10)
 if args.apply:
  CATALOG.write_text('const HS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
  dump(D/'v11_vocab_patch.json',patch)
  dump(D/'v11_vocab_master.json',v11)
 print('PASS: 2,000 preserved IDs; 22 contextual TTS routes; 32 unresolved lexical labels separated; 13 corrected example records; 12 VN translation flags revised as overlays; fee note; idempotence and provenance.')
if __name__=='__main__':main()
