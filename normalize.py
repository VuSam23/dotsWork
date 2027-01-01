from pathlib import Path
import subprocess, numpy as np,concurrent.futures
def normalize(p):
 y=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(p),'-ac','1','-ar','24000','-f','f32le','-']),np.float32)
 if max(abs(y))<.01:raise ValueError(p)
 y=np.pad(y*(.75/np.max(abs(y))),(1900,3600))
 subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ac','1','-ar','24000','-i','pipe:0','-codec:a','libmp3lame','-b:a','72k',str(p)],input=y.tobytes(),check=True)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(normalize,Path('dist/media').glob('*.mp3')))
