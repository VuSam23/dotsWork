"""Decode all existing 616 local MP3 clips. No synthesis, no ear/native claim."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from array import array
import subprocess,json,math,re,os,statistics,csv
root=Path(__file__).resolve().parents[1];dist=root/'dist';out=Path(os.environ.get('HANZI_AUDIO_AUDIT_DIR',str(root/'overnight/audio-audit')));out.mkdir(parents=True,exist_ok=True)
cat=json.loads((dist/'catalog.js').read_text().removeprefix('const HS=').strip().rstrip(';'))
lines={l['line_id']:l['zh'] for p in cat['contexts'] for l in p['items']};speaking={t['id']:t['sample_zh'] for t in json.loads((root/'v13/speaking.json').read_text())[:20]};audio_map=json.loads((dist/'audio_map.json').read_text());text={**lines,**speaking}
assert len(lines)==486 and len(speaking)==20 and len(audio_map)==506 and set(audio_map)==set(text)
assert set(audio_map.values())=={f'audio/{p.name}' for p in (dist/'audio').glob('*.mp3')};assert len(set(audio_map.values()))==506
items=[(id,dist/path,text[id]) for id,path in audio_map.items()]+[(p.stem,p,'') for p in sorted((dist/'media').glob('*.mp3'))];assert len(items)==616

def inspect(t):
 id,path,script=t
 pcm=subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(path),'-ac','1','-ar','16000','-f','s16le','pipe:1'],capture_output=True,check=True,timeout=20).stdout; samples=array('h');samples.frombytes(pcm)
 assert len(samples)>=1600,(id,'too short',len(samples));rms=math.sqrt(sum(int(v)*int(v) for v in samples)/len(samples));peak=max(abs(v) for v in samples);assert rms>18 and peak>100,(id,'near silent',rms,peak)
 sec=len(samples)/16000;chars=len(re.findall(r'[\u3400-\u9fff]',script));rate=chars/sec if chars else None
 return {'id':id,'path':str(path.relative_to(dist)),'bytes':path.stat().st_size,'seconds':round(sec,3),'rms_dbfs':round(20*math.log10(rms/32768),2),'peak':peak,'han_chars':chars,'nominal_chars_sec':round(rate,3) if rate is not None else None,'heuristic_rate_flag':bool(rate is not None and (rate<1 or rate>12))}
with ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(inspect,items))
counts={'all':len(rows),'mapped':506,'legacy':110,'decode_failures':0,'near_silent':0,'rate_flags':sum(x['heuristic_rate_flag'] for x in rows)}
summary={**counts,'min_seconds':min(r['seconds'] for r in rows),'max_seconds':max(r['seconds'] for r in rows),'median_seconds':statistics.median(r['seconds'] for r in rows),'min_rms_dbfs':min(r['rms_dbfs'] for r in rows),'max_rms_dbfs':max(r['rms_dbfs'] for r in rows),'rate_flag_details':[r for r in rows if r['heuristic_rate_flag']],'limits':'Decoded PCM and metadata only, not recognition, native proofreading, or human hearing. Speech rate flag is only an outlier heuristic.'}
(out/'summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n');
with (out/'all-clips.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(json.dumps(summary,ensure_ascii=False),flush=True)
