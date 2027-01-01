"""Compare to the exact v1.2 catalog and binary assets, without needing Git in a ZIP."""
import json, hashlib, subprocess, re, sys
from pathlib import Path

ref='eaecfaa001d9921ab086c6c77460146834f66579'
def load(path):
    return json.loads(Path(path).read_text())
def old(path):
    return subprocess.check_output(['git','show',ref+':'+path])
def digest(data):
    return hashlib.sha256(data).hexdigest()
def catalog(data):
    return json.loads(data.decode().removeprefix('const HS=').strip().rstrip(';'))
def stable(d):
    for pack in d['contexts'][33:]:
        for key in ['model_zh','model_vi','assessment','follow_up_zh','follow_up_vi']:
            pack['speaking'].pop(key,None)
    return digest(json.dumps(d,sort_keys=True).encode())
def keys(data):
    return sorted(set(re.findall(r"hanzi-lab:[\w:-]+",data.decode())))
baseline=Path('v13/baseline.json')
if '--baseline' in sys.argv:
    names=subprocess.check_output(['git','ls-tree','-r','--name-only',ref,'dist/']).decode().splitlines()
    assets={p:digest(old(p)) for p in names if p not in ['dist/'+f for f in ['app.js','book.js','catalog.js','index.html','library.js','revision.txt']]}
    baseline.write_text(json.dumps(dict(ref=ref,files=assets,catalog=stable(catalog(old('dist/catalog.js'))),storage=keys(old('dist/app.js'))),indent=2)+'\n')
base=load(baseline)
assert base['ref']==ref
ALLOWLIST = {'dist/'+x for x in ['style.css','v13.css','app.js','book.js','library.js','lesson.js','scheduler.js','icons.js','index.html','catalog.js','revision.txt']}
ARCHIVE14 = ['ctx_qc_001.json', 'grammar_master.json', 'hanzi_base.json', 'sources.json', 'v05_example_review.json', 'v05_example_vi.json', 'v05_grammar_crosswalk.json', 'v05_grammar_ex.json', 'v05_simulation.json', 'v05_simulation_mixed.json', 'v05_vocab_audit.json', 'v05_vocab_overlay.json', 'v09_blind_review.json', 'v09_context_packs.json', 'v09_field_review_status.json', 'v09_fsrs_simulation.json', 'v09_grammar_ex.json', 'v09_summary.json', 'v10_context_packs.json', 'v10_contrast_drills.json', 'v10_example_corrections.json', 'v10_grammar_units.json', 'v10_hanzi_base.json', 'v10_needs_review.json', 'v10_summary.json', 'v10_tier2.json', 'v10_vocab_master.json', 'v11_context_expansion_audit.json', 'v11_drills.json', 'v11_grammar_master.json', 'v11_grammar_master_patch.json', 'v11_summary.json', 'v11_vocab_patch.json', 'v12_context_packs.json', 'v12_grammar_units.json', 'v12_summary.json', 'vocab_master.json']
ALLOWLIST.update({'dist/course.js','dist/corrections.js','dist/pending_audio.js'})
for path,h in base['files'].items():
    if path in ALLOWLIST: continue
    if path.startswith('dist/hsk/') and Path(path).name in ARCHIVE14:
        path='archive14/hsk/'+Path(path).name
    assert digest(Path(path).read_bytes())==h,path
assert set(base['storage'])<=set(keys(Path('dist/app.js').read_bytes()))
d=catalog(Path('dist/catalog.js').read_bytes())
assert d['contexts']==load('dist/hsk/v13_context_packs.json')
for key,n,core in [('grammar',97,94),('words',2000,1000),('chars',1096,441)]:
    assert len(d[key])==len({w['id'] for w in d[key]})==n
    assert sum(w['hsk30_level']==4 for w in d[key])==core
units=[u for a in d['v12']['grammar_units'].values() for u in a]
assert (len(units),sum(len(x['drills']) for x in units))==(29,73)
assert len(list(Path('dist/media').glob('*.mp3')))==110
assert len(d['contexts'])==77 and sum(len(p['items']) for p in d['contexts'])==486
s=load('v13/speaking.json')
original=load('v13/hskk_speaking_bank_20.json')
assert original['schema_version']=='1.1' and len(original['items'])==20 and len(s)==64
for i,t in enumerate(s):
    assert t['native_reviewed'] is False and t['sample_zh'] and t['follow_up_zh'] and t['follow_up_vi']
    if i<20:
        x=original['items'][i]
        for k in ['id','sample_zh','prompt_zh','follow_up_zh']:
            assert x[k]==t[k],k
        assert t['target_seconds']==60 and len(t['keywords'])==5
        assert all(len(t[k])==3 for k in ['outline_vi','self_check_vi','connector_frames_zh'])
    else:
        pack=d['contexts'][33+i-20]
        assert pack['pack_id']==t['id'] and pack['speaking']['model_zh']==t['sample_zh']
        assert pack['speaking']['follow_up_zh']==t['follow_up_zh']
        assert ''.join(row['zh'] for row in pack['items'])!=t['sample_zh']
for obj in [s,load('v13/writing.json'),d['contexts']]:
    assert '"native_reviewed": true' not in json.dumps(obj)
# Additional immutable baseline from the exact published v1.3.1 with TTS.
latest=load('v14/baseline131.json')
for path,h in latest['locked'].items():
    assert digest(Path(path).read_bytes())==h,path
for key in ['words','grammar','chars']:
    assert [x['id'] for x in d[key]]==latest['ids'][key],key
assert [p['pack_id'] for p in d['contexts']]==latest['ids']['contexts']
assert [[l['line_id'] for l in p['items']] for p in d['contexts']]==latest['line_ids']
patch=json.loads(Path('dist/corrections.js').read_text().split('const corrections14=')[1].split(';\n')[0])
assert len(patch['hv'])==45 and all(x['sources'] and not x['native_reviewed'] and x['han_viet'] for x in patch['hv'].values())
assert all(i in {w['id'] for w in d['words'] if w['hsk30_level']==4} for i in patch['hv'])
assert all(digest(Path('dist',x['path']).read_bytes())==x['old_hash'] for x in load('regen_audio_queue.json'))
newmap=load('dist/audio_map.json')
assert len(newmap)==506 and all(Path('dist',f).is_file() for f in newmap.values())
assert len(load('v13/writing.json'))==46
assert sum(t['category']=='retell' for t in s)==44
print('Changed catalog packs:',sum(digest(json.dumps(p,sort_keys=True).encode())!=h for p,h in zip(d['contexts'],latest['pack_hashes'])))
print('Exact published baseline IDs and all 506 TTS clips preserved.')
print('PASS v1.2 baseline fingerprints, 2000 words, 1096 characters, 94/97 grammar, 29 groups / 73 points, 110 clips, 77 contexts, 44 replacements, 20 HSKK, old storage keys',base['storage'])
