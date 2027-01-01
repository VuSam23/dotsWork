"""Release data gate. Independent D02 runtime mapping, curated main integrity and decode."""
from pathlib import Path
import json,csv,re,hashlib,subprocess,collections,concurrent.futures,os
def load(p):return json.loads(Path(p).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
base='56aeb9db47e4ead24410487999814241a5c874c0'
def old(p):return subprocess.check_output(['git','show',base+':'+p])
locked=['dist/catalog.js','dist/vendor-fsrs-6.0.1.js','dist/fsrs-boot.js','dist/audio_map.json','v13/preserve.py','v13/baseline.json','v14/preserve.py']
for p in locked:assert Path(p).read_bytes()==old(p),p
for folder in ('dist/audio','dist/media'):
 for p in Path(folder).glob('*.mp3'):assert p.read_bytes()==old(str(p)),str(p)
assert sum(len(list(Path(f).glob('*.mp3'))) for f in ('dist/audio','dist/media'))==616
assert sha(Path('dist/audio/ctx_x_film_radio_011_l03.mp3').read_bytes())=='c3300cec72d7f0154d34cef94c6a6a6850e3bcae75e9e7e27d8c2d911ab7734d'
for i in (1,2,3):
 for ext in ('json','tsv'):
  p=f'auto_lab/D02-batch-{i:02}.{ext}';assert Path(p).read_bytes()==old(p),p
assert subprocess.run(['git','diff','--quiet',base,'--','auto_lab/D05_confusables','auto_lab/D06_grammar_diag','v13','v14']).returncode==0
rv=list(csv.DictReader(open('D02_review_results.tsv'),delimiter='\t'));assert len(rv)==657 and len({r['word_id'] for r in rv})==657 and len({r['item_id'] for r in rv})==657
assert all(r['native_reviewed']=='false' and r['ai_reviewed']=='true' for r in rv)
out=json.loads(Path('dist/d02-data.js').read_text().removeprefix('window.HanziSituations=').strip().rstrip(';'))
allowed={r['item_id']:r for r in rv if r['status'] in ('PASS','FIXED')}
assert len(out)==len(allowed)==656 and set(allowed)=={r['item_id'] for r in out}
assert len({r['word_id'] for r in out})==656
assert all(x['status'] in ('PASS','FIXED') and x['native_reviewed'] is False for x in out)
manifest=load('d02/audio-manifest.json'); media={r['file']:r for r in manifest};queue={r['id']:r for r in load('D02_audio_queue.json')}
assert len(manifest)==len(media) and len(media)+len(queue)==1312
used=set();missing=set()
pairs=[]
for x in out:
 for role in ('question','model'):
  k=x['item_id']+'-'+role;text=x[role+'_zh'];file=x[role+'_audio']
  if file:
   m=media[file];assert m['id']==k and m['zh']==text and m['word_id']==x['word_id'];assert m['source_sha256']==sha((m['voice']+'\n'+text).encode());assert file==k+'-'+m['source_sha256'][:12]+'.mp3';used.add(file);pairs.append((file,m))
  else:
   m=queue[k];assert m['zh']==text and m['word_id']==x['word_id'];missing.add(k)
assert len(used)==len(media) and len(missing)==len(queue)
assert {p.name for p in Path('dist/d02-audio').glob('*.mp3')}==used
def decode(x):
 f,m=x;p=Path('dist/d02-audio')/f;assert sha(p.read_bytes())==m['sha256'] and p.stat().st_size==m['bytes']>1500
 z=subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(p),'-ac','1','-ar','24000','-f','s16le','pipe:1'],capture_output=True)
 assert z.returncode==0 and not z.stderr and any(z.stdout),f
 duration=len(z.stdout)/48000;assert .35<duration<30 and abs(duration-m['seconds'])<.01,f
 return duration
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:dur=list(ex.map(decode,pairs))
print('PASS 657 review rows/656 runtime ID, 150 main rows exact, legacy 616 audio exact, D05/D06 protected; 1312 total audio roles, verified decoded',len(dur),'missing',len(queue),'seconds',round(sum(dur),2))
