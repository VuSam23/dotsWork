"""Disposable 25-min workflow and no-voice fallback; no human learning claim."""
import os, json
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Q,directory=str(root/'dist')));Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('HANZI_CHROMIUM','/tmp/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--mute-audio'])
 c=b.new_context(viewport=dict(width=390,height=844));p=c.new_page();p.set_default_timeout(12000);errs=[]
 p.on('pageerror',lambda e:errs.append(str(e)))
 p.goto(base+'/#hoc')
 a=p.locator
 a('#lesson-index').select_option('1')
 a('[data-action=session-start]').click()
 a('.course-word [data-action=lesson-learn][data-v=v_hsk25_1848]').evaluate("e=>e.closest('details').open=true")
 a('.course-word [data-action=lesson-learn][data-v=v_hsk25_1848]').click()
 a('[data-action=flip]').click();a('[data-action=session-recall]').click();a('[data-action=answer]').click()
 a('[data-action=rate][data-v=pass]').click()
 a('[data-action=session-next]').click()
 d=a('.d02[data-kind=session]');assert d.count()==1
 assert d.get_attribute('data-ids')=='v_hsk25_1848'
 old=p.evaluate("localStorage.getItem('hanzi-lab:study')");deadline=p.evaluate('session.deadline')
 d.locator('summary').click()
 # Simulate missing clip, no alternative device voice; real UI must suggest read without revealing.
 p.route('**/d02-audio/**',lambda r:r.abort())
 p.evaluate("speechSynthesis.getVoices=()=>[]")
 d.locator('[data-d02=question]').click()
 assert 'luyện đọc' in d.locator('.d02-status').inner_text(timeout=6000) or d.locator('.d02-status').get_by_text('luyện đọc').count()
 d.locator('[data-d02=show]').click();assert not d.locator('.d02-sample').count()
 d.locator('[data-d02=read]').click();d.locator('[data-d02=show]').click();assert d.locator('.d02-sample').count()==1
 assert p.evaluate("localStorage.getItem('hanzi-lab:study')")==old and p.evaluate('session.deadline')==deadline
 assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
 a('[data-action=session-next]').click()
 assert a('.d02[data-kind=session]').count()==0 # only one eligible learned word
 print('PASS real session route: one optional D02 transfer, no added rating/extended phase deadline; simulated MP3 failure/no voice keeps prompt blind, explicit reading fallback works.')
 c.close();b.close()
server.shutdown()
