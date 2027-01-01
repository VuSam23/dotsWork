"""Actual Chromium UI test for L-14 optional examples; disposable profile only."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parents[1];out=Path(os.environ['HANZI_L14_OUT']);out.mkdir(parents=True,exist_ok=True)
rows=dict((r[0],r[1:]) for r in (root/'v15/vocab-extra-examples.tsv').read_text().strip().splitlines() for r in [r.split('\t')])
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root/'dist')))
Thread(target=server.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{server.server_port}'
def overflow(pg):
 assert pg.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1')
 assert pg.locator('dialog').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
report=[]
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ['HANZI_CHROMIUM'],headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-zygote','--disable-gpu'])
  for width,height in [(390,844),(1280,800)]:
   for theme in ['light','dark']:
    c=browser.new_context(viewport={'width':width,'height':height},color_scheme=theme);pg=c.new_page();errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
    pg.goto(base+'/#kho');assert 'HeadlessChrome' in pg.evaluate('navigator.userAgent');assert pg.locator('html').get_attribute('data-theme')==theme;assert pg.evaluate('innerWidth')==width
    for id,word in [('v_hsk25_1924','着'),('v_hsk25_1959','种'),('v_hsk25_1103','从来')]:
     pg.locator('#catalogSearch').fill(word);pg.locator(f'[data-action=entry][data-v="{id}"]').click()
     block=pg.locator('dialog .extra-example');summary=block.locator(':scope > summary');assert summary.bounding_box()['height']>=44;summary.press('Enter')
     z,py,vi=rows[id];assert block.get_by_text(z,exact=True).is_visible() and block.get_by_text(py,exact=True).is_visible()
     assert not block.get_by_text(vi,exact=True).is_visible()
     meaning=block.locator('details summary');assert meaning.bounding_box()['height']>=44;meaning.press('Enter');assert block.get_by_text(vi,exact=True).is_visible();assert 'chưa có MP3 riêng' in block.inner_text()
     overflow(pg);pg.screenshot(path=str(out/f'{width}-{theme}-{id}.jpg'),quality=86)
     pg.locator('[data-action=close]').click()
    assert not errors,errors;assert pg.evaluate("()=>!JSON.parse(localStorage.getItem('hanzi-lab:study')||'null')?.migration?.per_review_log?.length")
    report.append({'viewport':[width,height],'theme':theme,'entries':3,'errors':errors,'status':'PASS'});c.close()
  browser.close()
finally:server.shutdown()
(out/'extra-example-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
