"""Offline smoke of --words and --regen. Temporary directory, no synthesized audio."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,importlib.util,asyncio,sys,types,shutil
spec=importlib.util.spec_from_file_location('tts','tools/generate_audio_edge_tts.py')
g=importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
words=list(g.word_jobs())
assert len(words)==len(set(k for k,t,v in words if t and v))==1000
rows=list(g.jobs())
assert len(rows)==506
key,=g.queue
assert g.stale(key)
assert [r[1] for r in rows if r[0]==key]==[g.queue[key]['zh']]
assert g.queue[key]['zh'].endswith('听众都在谈论这部电视剧里的人物。')
assert key in (g.DIST/'pending_audio.js').read_text()
calls=[]
class Mock:
 def __init__(self,zh,voice):calls.append(zh)
 async def save(self,path):Path(path).write_bytes(b'temporary QA marker')
with TemporaryDirectory() as tmp:
 source=g.DIST
 g.DIST=Path(tmp)
 for file in ['catalog.js','hsk/v13_context_packs.json',g.queue[key]['path']]:
  dest=g.DIST/file
  dest.parent.mkdir(exist_ok=True)
  shutil.copy2(source/file,dest)
 sys.modules['edge_tts']=types.SimpleNamespace(Communicate=Mock)
 requested=[r for r in rows if r[0]==key]+words[:1]
 for _ in range(2):asyncio.run(g.generate(requested))
 assert calls==[r[1] for r in requested]
 assert set(json.loads((g.DIST/'audio_map.json').read_text()))=={key,words[0][0]}
 assert not g.stale(key) and key not in (g.DIST/'pending_audio.js').read_text()
print('PASS 1000 words, 506 original jobs, replacement and resume in disposable mock. No real audio generated.')
