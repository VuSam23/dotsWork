"""Local Chrome headless timing under emulated CPU slowdown; comparative, not device benchmark."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import os,json,statistics
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];exe=Path(os.environ.get('HANZI_CHROMIUM','/usr/bin/chromium')).resolve()
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root/'dist')));Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}'
report=[]
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=str(exe),headless=True,args=['--no-sandbox','--disable-gpu','--no-zygote','--mute-audio'])
  for rate in [1,4]:
   c=b.new_context(viewport={'width':390,'height':844});page=c.new_page();cdp=c.new_cdp_session(page);cdp.send('Emulation.setCPUThrottlingRate',{'rate':rate});page.goto(base+'/#kho');page.locator('#catalogSearch').wait_for();boot=page.evaluate('performance.now()');
   queries=['gong4 tong2','phu hop','chong2','共同','conglai','学习','cong tong','sua chua','shi4he2','xin chao'];times=[]
   for band in ['4','0']:
    page.locator('#band').select_option(band)
    for q in queries:
     cost=page.locator('#catalogSearch').evaluate('(e,q)=>{e.value=q;const t=performance.now();e.dispatchEvent(new Event("input",{bubbles:true}));const n=document.querySelector("#bookList").getBoundingClientRect().height;return performance.now()-t}',q);times.append({'band':band,'query':q,'ms':round(cost,2)})
   report.append({'cpu_rate':rate,'boot_ms':round(boot,1),'search_median_ms':round(statistics.median(x['ms'] for x in times),2),'search_max_ms':max(x['ms'] for x in times),'times':times});c.close()
  b.close()
finally:server.shutdown()
print(json.dumps(report,ensure_ascii=False,indent=2));out=Path(os.environ.get('HANZI_PERF_OUT',str(root/'overnight/perf-lookup.json')));out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
