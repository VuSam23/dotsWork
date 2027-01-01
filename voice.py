"""Generate local Mandarin clips. Pass extracted sherpa-onnx vits-melo-tts-zh_en path."""
import json,sys,subprocess
from pathlib import Path
import sherpa_onnx as s
m=Path(sys.argv[1])
v=s.OfflineTtsVitsModelConfig(model=str(m/'model.onnx'),tokens=str(m/'tokens.txt'),lexicon=str(m/'lexicon.txt'),dict_dir=str(m/'dict'))
tts=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(vits=v,num_threads=2)))
db=json.loads(Path("dist/lesson.js").read_text().split('=',1)[1].strip()[:-1])
Path('dist/media').mkdir(exist_ok=True)
def narration(text):
 if len(text)==1:
  example=next(w['hanzi'] for w in db['words'] if text in w['hanzi'])
  return example+'的'+text+'。'
 if text=='整理':return '整理，整理文件。'
 return text if text[-1] in '。？' else text+'。'

import numpy as np
for text,key in db['audio'].items():
 out=Path('dist/media')/(key+'.mp3')
 if out.exists() and len(text)>1 and text!='整理':continue
 snd=tts.generate(narration(text),sid=0,speed=.83)
 y=np.asarray(snd.samples)
 if len(y)<snd.sample_rate*.58 or max(abs(y))<.018:print('REVIEW',text, len(y)/snd.sample_rate,max(abs(y)),flush=True)
 wav=out.with_suffix('.wav')
 s.write_wave(str(wav),snd.samples,snd.sample_rate)
 subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(wav),'-codec:a','libmp3lame','-b:a','64k',str(out)],check=True)
 wav.unlink()
print('Clips',len(db['audio']))
