"""Actual Chromium tests for all 20 new reading distractor overlays."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parents[1];out=Path(os.environ['HANZI_L09_OUT']);out.mkdir(parents=True,exist_ok=True)
rows=json.loads((root/'v15/reading-distractors-l09.json').read_text())['overrides'];packs=json.loads((root/'dist/catalog.js').read_text().removeprefix('const HS=').strip().rstrip(';'))['contexts'];idx={p['pack_id']:i+1 for i,p in enumerate(packs)}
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
    tag=f'{width}-{theme}';before=pg.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')
    count=wrong=0
    for k in (range(20) if width==390 and theme=='light' else [0,9,19]):
     r=rows[k];n=idx[r['pack_id']];q=r['question'];ci=r['correct_index']
     pg.locator('#contextPack').select_option('1');pg.locator('#contextPack').select_option(str(n))
     assert pg.locator('#output-practice').count()==0
     for option in r['options']:assert option not in pg.locator('main').inner_html()
     pg.locator('[data-action=step][data-v="1"]').first.click();pg.locator('#output-practice summary').first.click()
     buttons=pg.locator(f'[data-action=readingoption][data-v^="{q}:"]');assert buttons.count()==5
     for j in range(5):
      opt=pg.locator(f'[data-action=readingoption][data-v="{q}:{j}"]')
      assert opt.inner_text().strip()==r['options'][j] and opt.bounding_box()['height']>=44
      if j==ci:continue
      opt.press('Enter');assert pg.locator(f'#reading-feedback-{q}').inner_text().startswith('Chưa đúng ·');wrong+=1
     good=pg.locator(f'[data-action=readingoption][data-v="{q}:{ci}"]');good.press('Enter')
     assert pg.locator(f'#reading-feedback-{q}').inner_text().startswith('Đúng ·')
     assert 'Lần đầu: chưa đúng' in pg.locator(f'#reading-first-{q}').inner_text()
     assert good.get_attribute('aria-pressed')=='true'
     assert pg.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1')
     if k in [0,9,19]:
      good.scroll_into_view_if_needed();pg.screenshot(path=str(out/f'{tag}-{k}.jpg'),quality=86)
     count+=1
    assert pg.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')==before
    assert not errors,errors;report.append(dict(viewport=[width,height],theme=theme,items=count,wrong_checked=wrong,console=errors,original_correct='PASS',first_attempt_preserved=True,blind='PASS'))
    c.close()
  b.close()
finally:srv.shutdown()
(out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
