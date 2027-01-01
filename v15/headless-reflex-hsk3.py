"""Actual Chromium UI: 40 prompts, real 2s timeout, hidden model, no profile writes."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parents[1];out=Path(os.environ['HANZI_REFLEX_OUT']);out.mkdir(parents=True,exist_ok=True)
rows=[s.split('\t') for s in (root/'v15/reflex-hsk3.tsv').read_text().splitlines()]
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root/'dist')));Thread(target=srv.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{srv.server_port}'
report=[]
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ['HANZI_CHROMIUM'],headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-zygote','--disable-gpu'])
  for width,height in [(390,844),(1280,800)]:
   for theme in ['light','dark']:
    c=b.new_context(viewport={'width':width,'height':height},color_scheme=theme);pg=c.new_page();errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
    pg.goto(base+'/#ngu-canh');assert 'HeadlessChrome' in pg.evaluate('navigator.userAgent');assert pg.locator('html').get_attribute('data-theme')==theme
    # Existing context draft must survive the drill.
    pg.locator('#contextPack').select_option('34');pg.locator('[data-action=step][data-v="1"]').first.click()
    pg.locator('#output-practice summary').nth(1).click();pg.locator('#contextRewriteDraft').fill('QA reflex draft')
    before=pg.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')
    tag=f'{width}-{theme}';count=0;expired=0
    pg.locator('main [data-action=reflex-open]').click();box=pg.locator('#reflex-drill')
    for set in range(4):
     if set>0:box.locator('[data-action=reflex-open]').click()
     box.locator(f'[data-action=reflex-set][data-v="{set}"]').click()
     for j in range(10):
      q=rows[set*10+j]
      start=box.locator('[data-action=reflex-start]');assert start.bounding_box()['height']>=44
      assert q[1] not in box.inner_html();start.press('Enter')
      assert q[1] in box.inner_text() and q[2] not in box.inner_html()
      if set==0 and j==0:
       pg.screenshot(path=str(out/(tag+'-prompt.jpg')),quality=86)
       pg.locator('#reflex-clock').wait_for(state='visible')
       pg.wait_for_function("document.querySelector('#reflex-clock').textContent.includes('Đã qua 2 giây')",timeout=5000)
       expired+=1;assert q[2] not in box.inner_html();pg.screenshot(path=str(out/(tag+'-expired.jpg')),quality=86)
      box.locator('[data-action=reflex-reveal]').press('Enter')
      assert q[2] in box.inner_text() and 'chưa duyệt bản ngữ' in box.inner_text()
      if set==0 and j==0:assert 'sau mốc 2 giây' in box.inner_text()
      assert box.locator('audio, [data-action=speak], [data-action=play]').count()==0
      assert pg.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1')
      assert pg.locator('dialog').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
      if j==0:pg.screenshot(path=str(out/(tag+f'-model-{set}.jpg')),quality=86)
      box.locator('[data-action=reflex-next]').press('Enter');count+=1
     assert '10/10' in box.inner_text()
    pg.locator('[data-action=close]').click();assert pg.locator('#contextRewriteDraft').input_value()=='QA reflex draft'
    # Close during countdown; reopen, wait beyond old deadline without starting new prompt.
    pg.locator('main [data-action=reflex-open]').click();box.locator('[data-action=reflex-set]').first.click();box.locator('[data-action=reflex-start]').click()
    pg.keyboard.press('Escape');pg.locator('main [data-action=reflex-open]').click();box.locator('[data-action=reflex-set]').first.click()
    pg.wait_for_timeout(2200);assert box.locator('[data-action=reflex-start]').count()==1 and box.locator('#reflex-clock').count()==0
    pg.locator('[data-action=close]').click();assert pg.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')==before
    assert not errors,errors
    report.append(dict(viewport=[width,height],theme=theme,items=count,real_timeout=expired,close_reopen='PASS',draft='PASS',console=errors,local_storage_unchanged=True))
    c.close()
  b.close()
finally:srv.shutdown()
(out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
