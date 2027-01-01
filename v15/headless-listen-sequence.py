"""Actual Chromium media playback, all 20 x 3 source-mapped MP3s in four isolated contexts."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
import json,os
root=Path(__file__).resolve().parents[1];out=Path(os.environ['HANZI_SEQUENCE_OUT']);out.mkdir(parents=True,exist_ok=True)
d=json.loads((root/'dist/catalog.js').read_text().removeprefix('const HS=').strip().rstrip(';'));packs=d['contexts'][33:53];mapping=json.loads((root/'dist/audio_map.json').read_text())
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root/'dist')));Thread(target=srv.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{srv.server_port}'
def verify(cfg):
 group,width,height,theme=cfg;tag=f'{width}-{theme}';error=[];requests=[];evidence=[]
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ['HANZI_CHROMIUM'],headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-zygote','--disable-gpu','--mute-audio','--autoplay-policy=no-user-gesture-required'])
  c=browser.new_context(viewport={'width':width,'height':height},color_scheme=theme);pg=c.new_page()
  pg.on('pageerror',lambda e:error.append(str(e)));pg.on('console',lambda m:error.append(m.text) if m.type=='error' else None)
  pg.on('response',lambda r:requests.append((r.url.split('?')[0].split('/audio/')[-1],r.status)) if '/audio/' in r.url and '.mp3' in r.url else None)
  pg.goto(base+'/#ngu-canh');assert 'HeadlessChrome' in pg.evaluate('navigator.userAgent');assert pg.locator('html').get_attribute('data-theme')==theme
  # Existing QA draft stays intact.
  pg.locator('#contextPack').select_option('34');pg.locator('[data-action=step][data-v="1"]').first.click();pg.locator('#output-practice summary').nth(1).click();pg.locator('#contextRewriteDraft').fill('QA sequence draft')
  before=pg.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')
  pg.locator('main [data-action=sequence-open]').click();box=pg.locator('#sequence-drill');box.locator(f'[data-action=sequence-set][data-v="{group}"]').click()
  for j in range(5):
   pack=packs[group*5+j];expected=[mapping[l['line_id']].split('/')[-1] for l in pack['items'][:3]]
   start=len(requests);box.locator('[data-action=sequence-play]').click()
   assert box.locator('#sequence-transcript').count()==0 and box.locator('[data-action=sequence-reveal]').count()==0
   for line in pack['items'][:3]:assert line['zh'] not in box.inner_html() and line['vi'] not in box.inner_html()
   if j==0:pg.screenshot(path=str(out/f'{tag}-playing.jpg'),quality=86)
   if j==0:
    # Actual cancellation before the first clip ends; stale media must not unlock.
    box.locator('[data-action=sequence-cancel]').click();assert box.locator('[data-action=sequence-reveal]').count()==0
    start=len(requests);box.locator('[data-action=sequence-play]').click()
   box.locator('[data-action=sequence-reveal]').wait_for(state='visible',timeout=50000)
   assert box.locator('#sequence-transcript').count()==0
   for line in pack['items'][:3]:assert line['zh'] not in box.inner_html()
   observed=[name for name,status in requests[start:] if status in (200,206)]
   # Cache may satisfy a repeated first clip after cancel; explicitly require all expected names in full capture.
   if j==0:observed=[name for name,status in requests if status in (200,206)]
   assert all(name in observed for name in expected),(expected,observed)
   assert observed.index(expected[1])<observed.index(expected[2]),observed
   if j!=0:assert observed.index(expected[0])<observed.index(expected[1]),observed
   box.locator('[data-action=sequence-reveal]').click()
   for line in pack['items'][:3]:
    assert line['zh'] in box.locator('#sequence-transcript').inner_text() and line['vi'] in box.locator('#sequence-transcript').inner_text()
   assert box.locator('#sequence-transcript .section').count()==3
   assert box.locator('#sequence-transcript').evaluate('e=>document.activeElement===e')
   assert pg.locator('dialog').evaluate('e=>e.scrollTop<=1')
   assert pg.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1')
   assert pg.locator('dialog').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
   if j<2:pg.screenshot(path=str(out/f'{tag}-reveal-{j}.jpg'),quality=86)
   evidence.append(dict(pack=pack['pack_id'],expected=expected,observed=observed))
   box.locator('[data-action=sequence-next]').click()
  assert '5/5' in box.inner_text();pg.locator('[data-action=close]').click()
  assert pg.locator('#contextRewriteDraft').input_value()=='QA sequence draft'
  assert pg.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')==before
  assert not error,error
  c.close()
  # A deliberately missing MP3 in a fresh isolated profile: no second clip, no transcript.
  c=browser.new_context(viewport={'width':width,'height':height},color_scheme=theme);pg=c.new_page();blocked=[]
  pg.route('**/audio/*.mp3*',lambda route:(blocked.append(route.request.url),route.abort('failed')))
  pg.goto(base+'/#ngu-canh');pg.locator('main [data-action=sequence-open]').click();box=pg.locator('#sequence-drill');box.locator('[data-action=sequence-set]').first.click();box.locator('[data-action=sequence-play]').click()
  pg.wait_for_function("document.querySelector('#sequence-status').textContent.includes('Chưa phát đủ 3 câu')",timeout=12000)
  assert len(blocked)==1 and box.locator('[data-action=sequence-reveal]').count()==0 and box.locator('#sequence-transcript').count()==0
  pg.screenshot(path=str(out/f'{tag}-blocked.jpg'),quality=86);c.close();browser.close()
 return dict(viewport=[width,height],theme=theme,items=5,clips=15,actual_media='PASS ended-event sequence',cancel='PASS',blocked='PASS',draft='PASS',no_console=True,files=evidence)
try:
 with ThreadPoolExecutor(max_workers=4) as threads:report=list(threads.map(verify,[(0,390,844,'light'),(1,390,844,'dark'),(2,1280,800,'light'),(3,1280,800,'dark')]))
finally:srv.shutdown()
(out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
