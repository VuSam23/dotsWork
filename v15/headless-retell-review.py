"""Real headless UI review of all 44 retell tasks, isolated test profile."""
import os,json
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];out=Path(os.environ['HANZI_RETELL_OUT']);out.mkdir(parents=True,exist_ok=True)
rows=[s.split('\t') for s in (root/'v15/retell-review.tsv').read_text().splitlines()]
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
    pg.goto(base+'/luyen-noi-viet.html?topic=0');assert 'HeadlessChrome' in pg.evaluate('navigator.userAgent')
    indices=range(44) if width==390 and theme=='light' else [0,1,18,27,43]
    count=variants=0
    for i in indices:
     row=rows[i];pg.locator('#topic').select_option(str(i))
     assert pg.locator('#retellAlternative').count()==0
     before=pg.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')
     for stage in range(2):
      assert pg.locator('#retellAlternative').count()==0
      pg.locator('[data-act=start]').click();assert pg.locator('#retellAlternative').count()==0
      pg.locator('[data-act=finish]').click();pg.locator('[data-act=advance]').click()
     assert pg.locator('#retellFacts').count()==1
     box=pg.locator('#retellAlternative')
     if row[1]=='revise':
      assert box.count()==1 and not box.locator('p').first.is_visible()
      box.locator('summary').click();assert row[3] in box.inner_text() and row[4] in box.inner_text()
      assert 'chưa duyệt bản ngữ' in box.inner_text()
      assert box.locator('audio,button,[data-act]').count()==0
      assert pg.locator('[data-act=model]').count()==1
      variants+=1
      if i in [0,18,27,43]:
       box.scroll_into_view_if_needed();pg.screenshot(path=str(out/f'{width}-{theme}-{i}.jpg'),quality=86)
     else:assert box.count()==0
     assert pg.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1')
     assert pg.evaluate('JSON.stringify(Object.fromEntries(Object.entries(localStorage)))')==before
     pg.locator('[data-act=reset]').click();assert pg.locator('#retellAlternative').count()==0
     count+=1
    pg.locator('#group').select_option('all')
    for stage in range(2):
     pg.locator('[data-act=start]').click();pg.locator('[data-act=finish]').click();pg.locator('[data-act=advance]').click()
    assert pg.locator('#retellAlternative').count()==0
    assert not errors,errors
    report.append(dict(viewport=[width,height],theme=theme,items=count,alternatives=variants,leak=False,console=errors,local_storage_unchanged=True))
    c.close()
  b.close()
finally:srv.shutdown()
(out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
