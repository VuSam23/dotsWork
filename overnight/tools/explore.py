from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,json
url=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8765'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844}); page.on('pageerror',lambda e: print('ERROR',e));page.on('console',lambda m: print('CONSOLE',m.text) if m.type=='error' else None)
 page.goto(url+'/#hoc');page.wait_for_selector('nav a');
 for route in ['hoc','ngu-canh','noi-viet','kho']:
  page.locator(f'nav a[href="#{route}"]').click();page.wait_for_timeout(200)
  print(route,page.locator('main').inner_text()[:900]);print('overflow',page.evaluate('document.documentElement.scrollWidth'), 'buttons',page.locator('main button').count())
  page.screenshot(path=f'overnight/shots/baseline-{route}-390.png')
  if route=='noi-viet':
   f=page.frame_locator('iframe');f.locator('[data-act=write]').click();f.locator('#draft').fill('测试草稿');f.locator('[data-act=next]').click();f.locator('[data-act=prev]').click();print('DRAFT',repr(f.locator('#draft').input_value()));print('iframe overflow',f.locator('body').evaluate('(el)=>[el.scrollWidth,el.clientWidth]'))
 b.close()
