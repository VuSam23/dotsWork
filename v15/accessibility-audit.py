"""Computed color/target audit in actual Chromium headless; not full WCAG certification."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import os,json,sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];out=Path(os.environ.get('HANZI_A11Y_OUT',str(root/'overnight/a11y-r18.json')));exe=Path(os.environ.get('HANZI_CHROMIUM','/usr/bin/chromium')).resolve();assert exe.is_file()
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root/'dist')));Thread(target=srv.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{srv.server_port}'
JS=r'''()=>{
 const issues=[],targets=[],lin=n=>{n/=255;return n<=.04045?n/12.92:Math.pow((n+.055)/1.055,2.4)},lum=a=>.2126*lin(a[0])+.7152*lin(a[1])+.0722*lin(a[2]),ratio=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)},rgba=s=>{const a=s.match(/[\d.]+/g)?.map(Number)||[];return a.length===3?[...a,1]:a},blend=(a,b)=>a.slice(0,3).map((x,i)=>x*a[3]+b[i]*(1-a[3]));
 function background(el){const layers=[];let complex=false;for(let e=el;e;e=e.parentElement){const st=getComputedStyle(e);if(st.backgroundImage!=='none')complex=true;const a=rgba(st.backgroundColor);if(a.length===4&&a[3]>0)layers.push(a);if(a[3]===1)break}let b=[255,255,255];for(const a of layers.reverse())b=blend(a,b);return {b,complex}}
 const visible=e=>{let r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>0&&r.height>0&&s.display!=='none'&&s.visibility==='visible'&&!e.closest('[hidden]')&&!(e.closest('details:not([open])')&&!e.closest('summary'))};let tested=0,complexSkipped=0;
 for(const el of document.querySelectorAll('body *'))if(visible(el)){
  const st=getComputedStyle(el),text=[...el.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent.trim()).filter(Boolean).join(' '),rect=el.getBoundingClientRect();
  if(text&&!['OPTION','SCRIPT','STYLE'].includes(el.tagName)&&!el.closest('button:disabled,select:disabled,[aria-disabled=true]')){const bg=background(el);if(bg.complex){complexSkipped++}else{let fg=rgba(st.color);if(fg.length===4){const base=blend(fg,bg.b),value=ratio(base,bg.b),large=parseFloat(st.fontSize)>=24||(parseFloat(st.fontSize)>=18.66&&Number(st.fontWeight)>=700);tested++;if(value+0.01<(large?3:4.5))issues.push({tag:el.tagName,cls:el.className?.baseVal??String(el.className),text:text.slice(0,70),color:st.color,bg:bg.b.map(x=>Math.round(x)),ratio:+value.toFixed(2),font:st.fontSize})}}}
  if(el.matches('button:not([disabled]),select:not([disabled]),a.btn,nav a,a.brand')&&(rect.width<43.9||rect.height<43.9))targets.push({tag:el.tagName,cls:el.className?.baseVal??String(el.className),text:(el.innerText||el.getAttribute('aria-label')||'').slice(0,45),w:+rect.width.toFixed(1),h:+rect.height.toFixed(1)})
 }
 return {tested,complexSkipped,issues,targets,client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth}
}'''
report=[]
def take(page,tag):
 frames=[page.main_frame]
 for iframe in page.locator('iframe').all():
  if iframe.is_visible():
   handle=iframe.element_handle();frame=handle.content_frame() if handle else None
   if frame and not frame.is_detached():frames.append(frame)
 for i,f in enumerate(frames):
  try:r=f.evaluate(JS);report.append({'tag':tag,'frame':i,**r})
  except Exception as e:report.append({'tag':tag,'frame':i,'error':str(e)})
def nav(page,route):page.locator(f'nav a[href="#{route}"]').click();page.wait_for_function('(v)=>location.hash==="#"+v',arg=route)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=str(exe),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--mute-audio'])
  for w,h in [(390,844),(1280,800)]:
   for theme in ['light','dark']:
    c=b.new_context(viewport={'width':w,'height':h},color_scheme=theme);page=c.new_page();page.goto(base+'/#hoc');page.wait_for_selector('nav a[href="#hoc"]');tag=f'{w}-{theme}';assert 'HeadlessChrome' in page.evaluate('navigator.userAgent');take(page,tag+'-home')
    page.locator('[data-action=session-start]').click();page.locator('[data-action=session-next]').last.click();take(page,tag+'-card-front');page.locator('[data-action=flip]').click();take(page,tag+'-card-back');page.locator('[data-action=session-recall]').click();page.locator('[data-action=answer]').click();take(page,tag+'-listening-key');page.locator('[data-action=rate][data-v=pass]').click();take(page,tag+'-production');nav(page,'ngu-canh');page.locator('#contextPack').select_option('34');page.locator('[data-action=step][data-v="2"]').first.click();page.locator('#output-practice summary').first.click();take(page,tag+'-context');page.locator('#output-practice summary').nth(1).click();take(page,tag+'-rewrite');nav(page,'noi-viet');f=page.frame_locator('iframe');f.locator('[data-act=write]').click();take(page,tag+'-writing');f.locator('#topic').select_option('30');f.locator('#draft').fill('sheng3, sống');f.locator('[data-act=check]').click();take(page,tag+'-writing-feedback');nav(page,'kho');take(page,tag+'-lookup');page.locator('[data-action=settings]:visible').first.click();take(page,tag+'-settings');page.locator('dialog').press('Escape');page.locator('main a[href="#tien-do"]').first.click();page.locator('#core-learning-progress').wait_for();take(page,tag+'-progress');c.close()
  b.close()
finally:srv.shutdown();out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
issues=[dict(tag=x['tag'],frame=x['frame'],**i) for x in report for i in x.get('issues',[])];targets=[dict(tag=x['tag'],frame=x['frame'],**i) for x in report for i in x.get('targets',[])];print(json.dumps({'views':len(report),'textTested':sum(x.get('tested',0) for x in report),'complexSkipped':sum(x.get('complexSkipped',0) for x in report),'contrastCount':len(issues),'targetCount':len(targets),'contrast':issues[:80],'targets':targets[:80]},ensure_ascii=False,indent=2))

assert all('error' not in r for r in report),[r for r in report if 'error' in r]
assert len(report)==56, len(report)
assert all(r['scroll']<=r['client']+1 for r in report)
assert not issues, issues[:5]
assert not targets, targets[:5]
