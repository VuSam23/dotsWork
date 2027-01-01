"""Post-release live smoke in a fresh isolated Chromium profile."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
url=os.getenv('D02_URL','https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site').rstrip('/')
expected=(Path(__file__).resolve().parents[1]/'dist/revision.txt').read_text().strip()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('HANZI_CHROMIUM','/tmp/chromium'),headless=True,proxy={'server':os.environ['HTTPS_PROXY']} if os.environ.get('HTTPS_PROXY') else None,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--mute-audio'])
 for w,h in [(390,844),(1280,800)]:
  for theme in ['light','dark']:
   c=b.new_context(viewport=dict(width=w,height=h),color_scheme=theme);p=c.new_page();p.set_default_timeout(18000);err=[]
   p.on('pageerror',lambda e:err.append(str(e)));p.on('console',lambda e:err.append(e.text) if e.type=='error' else None)
   p.goto(url+'/#hoc');p.locator('#lesson-index').wait_for()
   assert p.locator('meta[name=revision]').get_attribute('content')==expected
   assert p.evaluate('window.HanziSituations.length')==656
   for route in ['hoc','ngu-canh','noi-viet','kho']:
    p.locator(f'nav [href="#{route}"]').click();p.wait_for_function('(r)=>location.hash==="#"+r',arg=route)
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   p.locator('nav [href="#hoc"]').click();p.locator('#lesson-index').select_option('1');p.locator('a[href="#bai-hoc"]').click()
   d=p.locator('.course .d02');d.locator('summary').click();assert not d.locator('.d02-sample').count()
   rid=d.get_attribute('data-ids').split()[0]
   r=p.evaluate('(id)=>HanziSituations.find(x=>x.word_id===id)',rid)
   with p.expect_response(lambda rr:r['question_audio'] in rr.url) as rr:d.locator('[data-d02=question]').click()
   assert rr.value.status in (200,206)
   d.locator('[data-d02=question]').click()
   d.locator('[data-d02=show]').click();assert r['model_zh'] in d.locator('.d02-sample').inner_text()
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
   assert p.evaluate("JSON.parse(localStorage.getItem('hanzi-lab:study')||'null')?.migration?.per_review_log?.length||0")==0
   print('PASS public',w,h,theme,expected,'4 tabs, D02 render and mapped audio; no review',flush=True)
   c.close()
 b.close()
