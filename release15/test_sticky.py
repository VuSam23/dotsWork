"""Check hit target of old sticky review scoring area without opening external link."""
import os
from pathlib import Path
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Q,directory=str(root/'dist')));Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['HANZI_CHROMIUM'],headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--mute-audio'])
 for w,h in [(390,844),(1280,800)]:
  for theme in ('light','dark'):
   c=b.new_context(viewport={'width':w,'height':h},color_scheme=theme)
   p=c.new_page();p.set_default_timeout(12000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('console',lambda e:errs.append(e.text) if e.type=='error' else None)
   p.goto(f'http://127.0.0.1:{srv.server_port}/#hoc');p.locator('[data-action=session-start]').click();p.locator('[data-action=session-next]').last.click();p.locator('[data-action=flip]').click();p.locator('[data-action=session-recall]').click();p.locator('[data-action=answer]').click()
   link=p.locator('main a.lookup').last
   if not link.is_visible():
    link.evaluate("e=>{for(let n=e.parentElement;n;n=n.parentElement)if(n.tagName==='DETAILS')n.open=true}")
   link.wait_for(state='visible')
   link.evaluate("e=>e.scrollIntoView({block:'nearest'})")
   r=link.evaluate("""e=>{const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,t=document.elementFromPoint(x,y);return {hit:!!t&&(t===e||e.contains(t)),y,height:r.height,viewport:innerHeight,target:t?.outerHTML.slice(0,80)}}""")
   assert r['hit'],r
   assert p.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1') and not errs
   p.screenshot(path=root/f'release15/qa/shots/{w}-{theme}-sticky.jpg',type='jpeg',quality=83)
   print('PASS old Tra Hanzii natural scroll center',w,h,theme,r,flush=True);c.close()
 b.close()
srv.shutdown()
