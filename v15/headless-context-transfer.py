"""Real browser interaction for 44 new oral transfer items; no grading or real profile."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import json,os
root=Path(__file__).resolve().parents[1];out=Path(os.environ['HANZI_TRANSFER_OUT']);out.mkdir(parents=True,exist_ok=True)
items=json.loads((root/'v15/context-transfer.json').read_text())
packs=json.loads((root/'dist/catalog.js').read_text().removeprefix('const HS=').strip().rstrip(';'))['contexts']
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root/'dist')));Thread(target=srv.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{srv.server_port}'
def shot(pg,name):pg.screenshot(path=str(out/(name+'.jpg')),quality=86)
def overflow(pg):
 assert pg.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1')
 assert pg.locator('dialog').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
report=[]
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ['HANZI_CHROMIUM'],headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-zygote','--disable-gpu'])
  for width,height in [(390,844),(1280,800)]:
   for theme in ['light','dark']:
    c=browser.new_context(viewport={'width':width,'height':height},color_scheme=theme)
    pg=c.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
    pg.goto(base+'/#ngu-canh');assert 'HeadlessChrome' in pg.evaluate('navigator.userAgent');assert pg.locator('html').get_attribute('data-theme')==theme
    indices=range(34,78) if width==390 and theme=='light' else [34,56,77]
    count=0;tag=f'{width}-{theme}'
    # Old pack without added transfer exercises.
    pg.locator('#contextPack').select_option('33');pg.locator('[data-action=step][data-v="1"]').first.click();assert not pg.locator('[data-action=transfer-open]').count()
    for n in indices:
     item=items[packs[n-1]['pack_id']];pg.locator('#contextPack').select_option(str(n));assert not pg.locator('[data-action=transfer-open]').count()
     assert item['answer_zh'] not in pg.locator('main').inner_html()
     pg.locator('[data-action=step][data-v="1"]').first.click()
     # Keep existing writing draft and learning profile entirely unchanged.
     testdraft=n==34
     if testdraft:
      pg.locator('#output-practice summary').nth(1).click();pg.locator('#contextRewriteDraft').fill('QA draft preserved')
     before=pg.evaluate("JSON.stringify(Object.fromEntries(Object.entries(localStorage)))")
     pg.locator('[data-action=transfer-open]').click();box=pg.locator('#context-transfer')
     assert item['prompt_vi'] in box.inner_text();assert item['target'] not in box.inner_html() and item['answer_zh'] not in box.inner_html()
     if testdraft:shot(pg,tag+'-prompt')
     hint=box.locator('[data-action=transfer-hint]');assert hint.bounding_box()['height']>=44;hint.press('Enter')
     assert item['target'] in box.inner_text() and item['pinyin'] in box.inner_text() and item['answer_zh'] not in box.inner_html()
     if testdraft:shot(pg,tag+'-hint')
     btn=box.locator('[data-action=transfer-sample]');assert btn.bounding_box()['height']>=44;btn.press('Enter')
     assert item['answer_zh'] in box.inner_text() and item['check_vi'] in box.inner_text();assert 'chưa duyệt bản ngữ' in box.inner_text()
     assert 'Không chấm đúng/sai tự động' in box.inner_text();overflow(pg)
     if n in [34,56,77]:shot(pg,tag+f'-sample-{n}')
     box.locator('[data-action=transfer-retry]').press('Enter');assert item['target'] not in box.inner_html() and item['answer_zh'] not in box.inner_html()
     pg.locator('[data-action=close]').click();assert pg.evaluate("JSON.stringify(Object.fromEntries(Object.entries(localStorage)))")==before
     if testdraft:assert pg.locator('#contextRewriteDraft').input_value()=='QA draft preserved'
     count+=1
    # Restore pack 34 after switching; existing draft persists; transfer model remains hidden.
    pg.locator('#contextPack').select_option('34');pg.locator('[data-action=step][data-v="1"]').first.click();pg.locator('#output-practice summary').nth(1).click();assert pg.locator('#contextRewriteDraft').input_value()=='QA draft preserved'
    pg.locator('[data-action=transfer-open]').click();assert not pg.locator('#transfer-sample').count();pg.locator('[data-action=close]').click()
    assert not errors,errors;assert pg.evaluate("()=>!JSON.parse(localStorage.getItem('hanzi-lab:study')||'null')?.migration?.per_review_log?.length")
    report.append({'viewport':[width,height],'theme':theme,'items':count,'draft':'PASS','blind':'PASS','hint_sample_retry':'PASS','errors':errors,'status':'PASS'})
    c.close()
  browser.close()
finally:srv.shutdown()
(out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
