"""Run from repository root. Only verified prompt/response text goes to Edge."""
from pathlib import Path
import asyncio,hashlib,json,sys,re,time
import edge_tts
try:
    from edge_tts.network import SSL_CTX
    SSL_CTX.load_default_certs()
except ImportError:
    pass

def digest(data):return hashlib.sha256(data).hexdigest()
def source_digest(voice,zh):return digest((voice+"\n"+zh).encode())
async def decode(path):
    proc=await asyncio.create_subprocess_exec('ffmpeg','-v','error','-xerror','-i',str(path),'-ac','1','-ar','24000','-f','s16le','pipe:1',stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.PIPE)
    pcm,error=await proc.communicate()
    duration=round(len(pcm)/48000,3)
    assert not proc.returncode and not error and path.stat().st_size>1500 and 0.35<duration<30 and any(pcm)
    return duration
async def generate(rows,out,workers=5):
    out.mkdir(exist_ok=True,parents=True)
    q=asyncio.Queue()
    for row in rows:q.put_nowait(row)
    done=fail=0
    async def run():
        nonlocal done,fail
        while not q.empty():
            r=q.get_nowait()
            key,zh,voice=r['id'],r['zh'],r['voice']
            assert re.fullmatch(r'D02-B\d{2}-\d{3}-(question|model)',key)
            assert voice in ('zh-CN-XiaoxiaoNeural','zh-CN-YunxiNeural') and zh
            sig=source_digest(voice,zh)
            name=key+'-'+sig[:12]+'.mp3'
            mp3=out/name
            meta=mp3.with_suffix('.json')
            if meta.exists() and mp3.exists():
                data=json.loads(meta.read_text())
                if data['source_sha256']==sig and data['sha256']==digest(mp3.read_bytes()):continue
            tmp=mp3.with_suffix('.part')
            for attempt in range(3):
                try:
                    await asyncio.wait_for(edge_tts.Communicate(zh,voice,connect_timeout=8,receive_timeout=14).save(str(tmp)),timeout=28)
                    duration=await decode(tmp)
                    info=dict(**r,source_sha256=sig,sha256=digest(tmp.read_bytes()),seconds=duration,bytes=tmp.stat().st_size,file=name)
                    tmp.replace(mp3)
                    meta.write_text(json.dumps(info,ensure_ascii=False))
                    done+=1
                    if done%20==0:print('validated',done,'pending',q.qsize(),time.strftime('%H:%M:%S'),flush=True)
                    break
                except Exception as e:
                    print(key,attempt,type(e).__name__,getattr(e,'status',None),flush=True)
                    if attempt==2:fail+=1
                    else:await asyncio.sleep(3*(attempt+1))
            if fail>=8:return
    await asyncio.gather(*(run() for _ in range(workers)))
    print('created',done,'failed',fail,'remaining',q.qsize(),flush=True)
if __name__=='__main__':
    asyncio.run(generate(json.loads(Path('D02_audio_queue.json').read_text()),Path('d02/generated')))
