"""Play, stop, replay and reveal after heard; local/disposable browser only."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
import os,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];dist=root/'dist';data=json.loads((dist/'d02-data.js').read_text().removeprefix('window.HanziSituations=').strip().rstrip(';'));lookup={x['word_id']:x for x in data}
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Q,directory=str(dist)));Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('HANZI_CHROMIUM','/tmp/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--mute-audio'])
 c=b.new_context(viewport=dict(width=390,height=844));p=c.new_page();p.set_default_timeout(20000);err=[]
 p.on('pageerror',lambda e:err.append(str(e)))
 p.goto(os.getenv('D02_URL',f'http://127.0.0.1:{s.server_port}').rstrip('/')+'/#ngu-canh')
 p.locator('#contextPack').select_option('2')
 d=p.locator('.d02[data-kind=context]');d.locator('summary').click();r=lookup[d.get_attribute('data-ids').split()[0]]
 old=p.evaluate("localStorage.getItem('hanzi-lab:study')")
 assert r['question_audio'] and r['model_audio']
 q=d.locator('[data-d02=question]')
 with p.expect_response(lambda rr:r['question_audio'] in rr.url) as rr:q.click()
 assert rr.value.status in (200,206);assert q.inner_text()=='Dừng'
 q.click();assert q.inner_text()=='Nghe câu hỏi'
 d.locator('[data-d02=show]').click();assert not d.locator('.d02-sample').count()
 q.click()
 p.wait_for_function("document.querySelector('.d02 [data-d02=question]').textContent==='Nghe câu hỏi'",timeout=15000)
 d.locator('[data-d02=show]').click();assert r['model_zh'] in d.locator('.d02-sample').inner_text()
 with p.expect_response(lambda rr:r['model_audio'] in rr.url) as rr:d.locator('[data-d02=model]').click()
 assert rr.value.status in (200,206)
 assert d.locator('[data-d02=model]').inner_text()=='Dừng'
 d.locator('[data-d02=model]').click();assert d.locator('[data-d02=model]').inner_text()=='Nghe câu mẫu'
 assert not err and p.evaluate("localStorage.getItem('hanzi-lab:study')")==old
 print('PASS actual MP3 play/stop/replay and ended-gated reveal; exact question/model mapped; no FSRS change',r['item_id'])
 c.close();b.close()
s.shutdown()
