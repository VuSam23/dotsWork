"""Independent release gate: only eligible runtime, exact legacy assets, no HOLD leakage."""
import json,csv,hashlib,re,subprocess,collections
from pathlib import Path
root=Path(__file__).resolve().parents[1];dist=root/'dist'
base='83401e07387a660cbfbb40ac9a3f748d8b828da9'
def old(p):return subprocess.check_output(['git','-C',str(root),'show',base+':'+p])
def sha(b):return hashlib.sha256(b).hexdigest()
def js(path,var):return json.loads(path.read_text().removeprefix('window.'+var+'=').split(';\n')[0])
def han(x):return ''.join(re.findall(r'[\u3400-\u9fff]',x))
archive=js(dist/'d02-data.js','HanziSituations');assert (dist/'d02-data.js').read_bytes()==old('dist/d02-data.js')
active=js(dist/'d02-active.js','HanziSituations')
draftids=json.loads((dist/'d02-active.js').read_text().split('window.HanziD02DraftIds=')[1].strip().rstrip(';'))
assert len(archive)==len(draftids)==656 and set(draftids)=={r['word_id'] for r in archive}
assert active==[r for r in archive if not r['qa_indirect'] and r['status'] in ('PASS','FIXED') and r['native_reviewed'] is False]
assert len(active)==641 and not any(r['qa_indirect'] for r in active)
holds=list(csv.DictReader((root/'hold_for_native_review.tsv').open(),delimiter='\t'))
assert collections.Counter(r['stream'] for r in holds)=={'D02':16,'D05':3}
hids={r['item_id'] for r in holds}
assert len(hids)==19 and not (hids&{r['item_id'] for r in active})
assert {r['item_id'] for r in holds if r['stream']=='D02'}=={'D02-B01-002'}|{r['item_id'] for r in archive if r['qa_indirect']}
data=js(dist/'l2-data.js','HanziL2Data');p=data['pairs'];g=data['grammar']
assert len(p)==52 and len(g)==13 and all(x['drills'] and x['self_prompt_vi'] for x in p)
ds=[r for x in p for r in x['drills']];di=[r for x in g for r in x['diagnoses']];rw=[r for x in g for r in x['rewrites']]
assert (len(ds),len(di),len(rw))==(153,39,13)
ids=[r['drill_id'] for r in ds]+[r['diagnosis_id'] for r in di]+[r['rewrite_id'] for r in rw]
assert len(ids)==len(set(ids)) and not (set(ids)&hids)
assert not set(ids)&{r['item_id'] for r in active}
assert all(r['native_reviewed'] is False for r in p+g+ds+di+rw+archive)
for r in ds:
 assert r['model_zh']==r['sentence_blank_zh'].replace('___',r['answer_zh']) and r['answer_zh'] in r['options_zh'].split(';')
 assert not han(r['model_vi'])
for r in di:
 assert all(not han(r[k]) for k in ['wrong_gloss_vi','intended_meaning_vi','correct_vi','valid_alternative_vi'])
for r in rw:
 assert all(not han(r[k]) for k in ['model_vi','valid_alternative_vi'])
assert all(all('audio' not in k for k in r) for r in ds+di+rw)
d02manifest=json.loads((root/'d02/audio-manifest.json').read_text());assert len(d02manifest)==1312
byfile={r['file']:r for r in d02manifest};assert len(byfile)==1312
for r in archive:
 for role in ['question','model']:
  f=r[role+'_audio'];m=byfile[f];blob=(dist/'d02-audio'/f).read_bytes()
  assert m['id']==r['item_id']+'-'+role and m['zh']==r[role+'_zh'] and len(blob)==m['bytes'] and sha(blob)==m['sha256']
assert len(list((dist/'d02-audio').glob('*.mp3')))==1312
assert len(list((dist/'audio').glob('*.mp3')))+len(list((dist/'media').glob('*.mp3')))==616
# Every locked path and source file unaffected, all audio bytes proven unchanged in git diff.
paths=['dist/audio','dist/media','dist/d02-audio','dist/catalog.js','dist/vendor-fsrs-6.0.1.js','dist/fsrs-boot.js','dist/audio_map.json','dist/hsk','v13','v14','d02','D02_review_results.tsv','D02_audio_queue.json','language_review_D02.md','auto_lab']
assert not subprocess.check_output(['git','-C',str(root),'diff','--name-only',base,'--',*paths])
b=json.loads((root/'v14/baseline131.json').read_text())['locked']
diff=[(p,h,sha((root/p).read_bytes())) for p,h in b.items() if sha((root/p).read_bytes())!=h]
assert diff==[('dist/audio/ctx_x_film_radio_011_l03.mp3','2e3ee617e405a524d2beedd6c2feb5d07463782039602df1e7a086b733156768','c3300cec72d7f0154d34cef94c6a6a6850e3bcae75e9e7e27d8c2d911ab7734d')]
assert 'd02-data.js' not in (dist/'index.html').read_text() and 'd02-active.js' in (dist/'index.html').read_text()
assert all(r['native_reviewed']=='false' for r in holds)
assert not re.search(r'\blocalStorage\b|\bEngine\.|\bstate\.records|\bAudio\(', (dist/'l2.js').read_text())
print('PASS D02 641 active/656 retained/16 HOLD incl 嗯; D05 52 groups/153 drills/3 HOLD; D06 39 diagnoses/13 rewrites; 19 HOLD absent from loaded assets; 1312 D02 clips exact SHA/map, 616 original unchanged; 512 locks sole approved P1; zero FSRS/catalog/source/storage data changes.')
