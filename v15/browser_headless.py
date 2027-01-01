"""Real disposable Chromium headless smoke. No user browser or profile is used.
Run HANZI_CHROMIUM=/path/to/chromium python3 v15/browser_headless.py.
An absent binary or non-headless user agent is a hard failure, never a skip.
"""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import json, os, sys, subprocess
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; DIST=ROOT/'dist'
OUT=Path(os.environ.get('HANZI_HEADLESS_OUT',str(ROOT/'overnight/shots/headless')));OUT.mkdir(parents=True,exist_ok=True)
exe=Path(os.environ.get('HANZI_CHROMIUM','/usr/bin/chromium')).resolve()
assert exe.is_file() and os.access(exe,os.X_OK),f'Chromium executable unavailable: {exe}'
raw=(DIST/'catalog.js').read_text();catalog=json.loads(raw.removeprefix('const HS=').strip().rstrip(';'));packs=catalog['contexts']
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(DIST)));Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
report={'browser':subprocess.check_output([str(exe),'--version'],text=True).strip(),'cases':[],'blind_first_lines':0,'audio':[],'errors':[]}

def rect(page):
 return page.evaluate("""()=>({width:innerWidth,height:innerHeight,client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth})""")
def no_overflow(frame,where):
 r=rect(frame); assert r['scroll']<=r['client']+1,(where,r);return r

def nav(page,route):
 page.locator(f'nav a[href="#{route}"]').click();page.wait_for_function('(route)=>location.hash==="#"+route',arg=route);page.wait_for_selector('main :is(button,a,input,article,iframe,h1,h2)')

def snapshot(page,tag):
 page.screenshot(path=str(OUT/f'{tag}.jpg'),type='jpeg',quality=86)

def assert_no_real_reviews(page):
 n=page.evaluate("""()=>{const s=JSON.parse(localStorage.getItem('hanzi-lab:study')||'null');return s?.migration?.per_review_log?.length||0}"""); assert n==0,n

def test_context(page,tag,check_all):
 nav(page,'ngu-canh');ids=range(1,len(packs)+1) if check_all else [1,34,len(packs)]
 for i in ids:
  p=packs[i-1];page.locator('#contextPack').select_option(str(i));assert not page.locator('#output-practice').count();assert p['items'][0]['zh'] not in page.locator('main').inner_text(),p['pack_id'];report['blind_first_lines']+=1
 page.locator('#contextPack').select_option('1');clip=page.locator('[data-action=clip]');requests=[]
 def response(r):
  if '/audio/' in r.url and '.mp3' in r.url:requests.append({'url':r.url,'status':r.status})
 page.on('response',response)
 with page.expect_response(lambda r:'/audio/' in r.url and '.mp3' in r.url):clip.click()
 page.wait_for_function("document.querySelector('[data-action=clip]').classList.contains('playing')")
 clip.click();assert not clip.evaluate("e=>e.classList.contains('playing')")
 assert requests and requests[0]['status'] in (200,206),requests;report['audio']+=requests
 page.locator('[data-action=step][data-v="1"]').first.click();assert page.locator('#output-practice').count()==1
 page.locator('#output-practice summary').first.click();p=packs[0];r=p['reading_questions'][0];option=page.locator(f'[data-action=readingoption][data-v="0:{r["answer_index"]}"]');option.press('Enter');assert option.get_attribute('aria-pressed')=='true';assert option.evaluate('e=>document.activeElement===e');assert page.locator('#reading-feedback-0').inner_text().startswith('Đúng ·')
 assert option.evaluate('e=>e.getBoundingClientRect().height')>=44
 wrong=(r['answer_index']+1)%len(r.get('options_zh',r.get('options_vi')));bad=page.locator(f'[data-action=readingoption][data-v="0:{wrong}"]');bad.click();assert page.locator('#reading-feedback-0').inner_text().startswith('Chưa đúng ·');assert option.get_attribute('aria-pressed')=='false'
 assert 'Lần đầu: đúng' in page.locator('#reading-first-0').inner_text()
 # A new visit starts clean. A wrong-first then corrected result must not masquerade as first-try mastery.
 page.locator('#contextPack').select_option('2');page.locator('#contextPack').select_option('1');page.locator('[data-action=step][data-v="1"]').first.click();page.locator('#output-practice summary').first.click()
 assert not page.locator('#reading-first-0').inner_text();bad=page.locator(f'[data-action=readingoption][data-v="0:{wrong}"]');bad.click();assert 'Lần đầu: chưa đúng' in page.locator('#reading-first-0').inner_text()
 option=page.locator(f'[data-action=readingoption][data-v="0:{r["answer_index"]}"]');option.click();assert page.locator('#reading-feedback-0').inner_text().startswith('Đúng ·');assert 'Lần đầu: chưa đúng' in page.locator('#reading-first-0').inner_text()
 no_overflow(page,tag+'-reading');snapshot(page,tag+'-reading')
 page.locator('#output-practice summary').nth(1).click();draft='测试草稿，不写入学习记录。';page.locator('#contextRewriteDraft').fill(draft);page.locator('#contextPack').select_option('2');page.locator('#contextPack').select_option('1');page.locator('[data-action=step][data-v="1"]').first.click();page.locator('#output-practice summary').nth(1).click();assert page.locator('#contextRewriteDraft').input_value()==draft
 assert_no_real_reviews(page)

def test_writing(page,tag):
 nav(page,'noi-viet');f=page.frame_locator('iframe');f.locator('[data-act=write]').click();d='测试草稿 <标签> &';f.locator('#draft').fill(d);f.locator('[data-act=next]').click();f.locator('[data-act=prev]').click();assert f.locator('#draft').input_value()==d
 nav(page,'kho');nav(page,'noi-viet');f=page.frame_locator('iframe');f.locator('[data-act=write]').click();assert f.locator('#draft').input_value()==d
 page.reload();page.locator('nav a[href="#noi-viet"]').wait_for();f=page.frame_locator('iframe');f.locator('[data-act=write]').click();assert f.locator('#draft').input_value()==d
 # iframe actual viewport, not a CSS-only mock
 fr=page.frames[1];no_overflow(fr,tag+'-write');snapshot(page,tag+'-write');assert_no_real_reviews(page)
 f.locator('#topic').select_option('30');f.locator('#draft').fill('sheng1 - sống');f.locator('[data-act=check]').click();assert 'Cách nói phù hợp' in f.locator('#feedback').inner_text()
 f.locator('#draft').fill('sheng3, sống');assert not f.locator('#feedback').inner_text();f.locator('[data-act=check]').click();assert 'Cần sửa theo đề' in f.locator('#feedback').inner_text();snapshot(page,tag+'-pinyin')
 f.locator('#draft').fill('sheng1');f.locator('[data-act=check]').click();assert 'còn thiếu nghĩa' in f.locator('#feedback').inner_text();assert_no_real_reviews(page)
 f.locator('#topic').select_option('35');f.locator('#draft').fill('我想少花点时间看手机。');f.locator('[data-act=check]').click();assert 'Cách diễn đạt tương đương về nghĩa' in f.locator('#feedback').inner_text();snapshot(page,tag+'-transfer');f.locator('#draft').fill('我想多花点时间看手机。');f.locator('[data-act=check]').click();assert 'Cần tự đối chiếu' in f.locator('#feedback').inner_text();assert_no_real_reviews(page)

def test_retell(page,tag):
 nav(page,'ngu-canh');page.locator('#contextPack').select_option('34');page.locator('[data-action=step][data-v="1"]').first.click();page.locator('[data-action=retell]').click();f=page.frame_locator('iframe')
 assert f.locator('#retellFacts').count()==0;f.locator('[data-act=start]').click();f.locator('[data-act=finish]').click();f.locator('[data-act=advance]').click();assert f.locator('#retellFacts').count()==0
 f.locator('[data-act=start]').click();f.locator('[data-act=finish]').click();f.locator('[data-act=advance]').click();f.locator('#retellFacts summary').click();assert f.locator('#retellFacts li').count()==3
 no_overflow(page.frames[1],tag+'-retell');snapshot(page,tag+'-retell');assert_no_real_reviews(page)

try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=str(exe),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--mute-audio'])
  report['version']=browser.version
  for width,height in [(390,844),(1280,800)]:
   for theme in ['light','dark']:
    context=browser.new_context(viewport={'width':width,'height':height},color_scheme=theme)
    page=context.new_page();errors=[]
    page.on('pageerror',lambda e:errors.append('pageerror: '+str(e)))
    page.on('console',lambda msg:errors.append('console: '+msg.text) if msg.type=='error' else None)
    tag=f'{width}x{height}-{theme}'
    page.goto(base+'/#hoc');page.wait_for_selector('nav a[href="#hoc"]');ua=page.evaluate('navigator.userAgent');assert 'HeadlessChrome' in ua,ua
    assert rect(page)['width']==width and rect(page)['height']==height;assert page.locator('html').get_attribute('data-theme')==theme
    for route in ['hoc','ngu-canh','noi-viet','kho']:
     nav(page,route)
     if route=='noi-viet':page.frame_locator('iframe').locator('[data-act=write]').wait_for()
     r=no_overflow(page,tag+'-'+route);snapshot(page,tag+'-'+route);report['cases'].append({'viewport':[width,height],'theme':theme,'route':route,**r})
    test_context(page,tag,check_all=(width==390 and theme=='light'))
    test_writing(page,tag);test_retell(page,tag)
    report['errors']+=errors
    assert not errors,(tag,errors)
    context.close();print('PASS',tag,flush=True)
  # Real browser UI, isolated test clock (no elapsed human study time is claimed).
  context=browser.new_context(viewport={'width':390,'height':844});page=context.new_page();page.clock.install();page.goto(base+'/#hoc');page.wait_for_selector('nav a[href="#hoc"]')
  page.locator('[data-action=session-start]').click();assert page.locator('#session-total-clock').inner_text().startswith('Còn 25:00')
  page.clock.fast_forward(435000);assert '45 giây' in page.locator('#session-clock-note').inner_text();snapshot(page,'390x844-pacing-warning')
  page.clock.fast_forward(55000);assert 'Hết thời lượng chặng' in page.locator('#session-clock-note').inner_text();total=page.locator('#session-total-clock').inner_text();page.locator('[data-action=session-pause]').click();page.clock.fast_forward(60000);assert page.locator('#session-total-clock').inner_text()==total;assert 'Tạm dừng' in page.locator('#session-clock-note').inner_text();snapshot(page,'390x844-pacing-paused')
  page.locator('[data-action=session-pause]').click();page.locator('[data-action=session-next]').last.click();assert page.locator('#session-total-clock').inner_text()==total;assert_no_real_reviews(page);report['pacing']='PASS mock-clock UI';context.close()
  # Isolated injected offline case: real browser/UI, intentionally mocked OS voices.
  c=browser.new_context(viewport={'width':390,'height':844});c.add_init_script("""window.__speechCalls=[];window.SpeechSynthesisUtterance=class{constructor(text){this.text=text}};Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{getVoices:()=>[{lang:'en-US'}],cancel(){},speak(u){window.__speechCalls.push(u.lang);u.onend?.()}}});""")
  c.route('**/audio_map.json*',lambda route:route.abort('failed'));page=c.new_page();page.goto(base+'/#ngu-canh');page.locator('[data-action=clip]').click();page.get_by_text('Không có giọng tiếng Trung. Hãy kiểm tra giọng đọc trên thiết bị.',exact=True).wait_for();assert page.evaluate('window.__speechCalls.length')==0;assert not page.locator('[data-action=clip]').evaluate('e=>e.classList.contains("playing")');snapshot(page,'390x844-offline-no-voice');c.close()
  c=browser.new_context(viewport={'width':390,'height':844});c.add_init_script("""window.__speechCalls=[];window.SpeechSynthesisUtterance=class{constructor(text){this.text=text}};Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{getVoices:()=>[{lang:'zh-Hans-CN'}],cancel(){},speak(u){window.__speechCalls.push(u.lang);u.onend?.()}}});""")
  pending=[];c.route('**/audio_map.json*',lambda route:pending.append(route));page=c.new_page();page.goto(base+'/#ngu-canh');page.locator('[data-action=clip]').click()
  try:
   page.wait_for_function('window.__speechCalls.length===1',timeout=8000);assert not page.locator('[data-action=clip]').evaluate('e=>e.classList.contains("playing")');assert 'MP3' in page.locator('#toast').inner_text();snapshot(page,'390x844-offline-map-timeout')
  finally:
   for route in pending:route.abort('failed')
   c.close()
  report['offline']='PASS blocked/hanging map; simulated OS voice, no human listening'
  # Two true tabs, same disposable browser profile; unrelated drafts must merge.
  c=browser.new_context(viewport={'width':390,'height':844});a=c.new_page();b=c.new_page()
  for pg in [a,b]:pg.goto(base+'/#noi-viet');pg.frame_locator('iframe').locator('[data-act=write]').click()
  af=a.frame_locator('iframe');bf=b.frame_locator('iframe');af.locator('#draft').fill('A 草稿');bf.locator('[data-act=next]').click();bf.locator('#draft').fill('B 草稿');a.reload();af=a.frame_locator('iframe');af.locator('[data-act=write]').click();assert af.locator('#draft').input_value()=='A 草稿';af.locator('[data-act=next]').click();assert af.locator('#draft').input_value()=='B 草稿';af.locator('[data-act=prev]').click();af.locator('[data-act=clear]').click();b.reload();bf=b.frame_locator('iframe');bf.locator('[data-act=write]').click();assert not bf.locator('#draft').input_value();bf.locator('[data-act=next]').click();assert bf.locator('#draft').input_value()=='B 草稿';snapshot(b,'390x844-multitab-writing')
  for pg,n in [(a,'1'),(b,'2')]:nav(pg,'ngu-canh');pg.locator('#contextPack').select_option(n);pg.locator('[data-action=step][data-v="1"]').first.click();pg.locator('#output-practice summary').nth(1).click();pg.locator('#contextRewriteDraft').fill('Draft '+n)
  a.reload();a.locator('#contextPack').select_option('1');a.locator('[data-action=step][data-v="1"]').first.click();a.locator('#output-practice summary').nth(1).click();assert a.locator('#contextRewriteDraft').input_value()=='Draft 1';a.locator('#contextPack').select_option('2');a.locator('[data-action=step][data-v="1"]').first.click();a.locator('#output-practice summary').nth(1).click();assert a.locator('#contextRewriteDraft').input_value()=='Draft 2';assert_no_real_reviews(a);snapshot(a,'390x844-multitab-context');report['multi_tab_drafts']='PASS independent IDs and explicit clear';c.close()
  # Real two-tab stale-profile conflict. The only ratings here are intentionally in this disposable QA context.
  c=browser.new_context(viewport={'width':390,'height':844});a=c.new_page();b=c.new_page();a.goto(base+'/#hoc');b.goto(base+'/#hoc');a.locator('[data-action=session-start]').click();a.locator('[data-action=session-next]').last.click();a.locator('[data-action=flip]').click();a.locator('[data-action=session-recall]').click();a.locator('[data-action=answer]').click();a.locator('[data-action=rate][data-v=pass]').click();latest=a.evaluate("localStorage.getItem('hanzi-lab:study')");assert len(json.loads(latest)['migration']['per_review_log'])==1
  b.locator('#storage-warning').wait_for();assert 'tab khác' in b.locator('#storage-warning').inner_text();b.locator('[data-action=session-start]').click();b.locator('[data-action=session-next]').last.click();b.locator('[data-action=flip]').click();b.locator('[data-action=session-recall]').click();b.locator('[data-action=answer]').click();b.locator('[data-action=rate][data-v=pass]').click();assert b.evaluate("localStorage.getItem('hanzi-lab:study')")==latest;assert 'tab khác' in b.locator('#storage-warning').inner_text();snapshot(b,'390x844-stale-profile-blocked');nav(a,'kho');a.locator('main a[href="#tien-do"]').first.click();panel=a.locator('#core-learning-progress');panel.wait_for();assert '1 / 1000' in panel.inner_text();assert '0 / 94' in panel.inner_text();assert 'không đồng nghĩa đã thuộc' in panel.inner_text();assert a.evaluate("localStorage.getItem('hanzi-lab:study')")==latest;snapshot(a,'390x844-progress-learning-split');c.close();report['study_conflict']='PASS stale rating blocked; exact latest QA profile bytes preserved';report['progress']='PASS 1/1000 attempted and 0/94 grammar after one QA rating, no extra history'
  # Local-only JSON export/import of practice drafts, no FSRS changes or network upload.
  c=browser.new_context(viewport={'width':390,'height':844},accept_downloads=True);page=c.new_page();page.goto(base+'/#noi-viet');f=page.frame_locator('iframe');f.locator('[data-act=write]').click();f.locator('#draft').fill('keep writing');nav(page,'ngu-canh');page.locator('[data-action=step][data-v="1"]').first.click();page.locator('#output-practice summary').nth(1).click();page.locator('#contextRewriteDraft').fill('keep context');nav(page,'kho');before=page.evaluate("localStorage.getItem('hanzi-lab:study')");page.locator('[data-action=settings]:visible').first.click()
  with page.expect_download() as d:page.locator('[data-action=practice-export]').click()
  exported=json.loads(Path(d.value.path()).read_text());assert exported['schema']=='hanzi-lab-practice-backup';assert exported['writingDrafts']['v11_probe_01']=='keep writing';assert exported['contextDrafts'][packs[0]['pack_id']]=='keep context';assert 'records' not in exported
  incoming={'schema':exported['schema'],'version':1,'seen':{},'contextDrafts':{packs[0]['pack_id']:'conflict',packs[1]['pack_id']:'new context'},'writingDrafts':{'v11_probe_01':'conflict','v11_probe_02':'new writing'}}
  page.locator('#practiceImporter').set_input_files({'name':'practice-test.json','mimeType':'application/json','buffer':json.dumps(incoming).encode()});page.locator('[data-action=practice-accept]').click();assert 'Giữ nguyên 2 nháp xung đột' in page.locator('dialog').inner_text();assert page.evaluate("localStorage.getItem('hanzi-lab:study')")==before;results=page.evaluate("()=>({w:JSON.parse(localStorage.getItem('hanzi-lab:writing-drafts:v1')),c:JSON.parse(localStorage.getItem('hanzi-lab:session-v11')).drafts})");assert results['w']['v11_probe_01']=='keep writing' and results['w']['v11_probe_02']=='new writing';assert results['c'][packs[0]['pack_id']]=='keep context' and results['c'][packs[1]['pack_id']]=='new context';snapshot(page,'390x844-practice-backup');c.close();report['practice_backup']='PASS real local download/import; 2 conflicts retained; FSRS bytes unchanged'
  # Exact user-style lookup inputs; do not use internal search functions in this UI check.
  c=browser.new_context(viewport={'width':390,'height':844});page=c.new_page();page.goto(base+'/#kho');page.locator('#catalogSearch').fill('gong4 tong2');entry=page.locator('[data-action=entry][data-v="v_gongtong_01"]');entry.wait_for();assert page.locator('#catalogSearch').evaluate('e=>document.activeElement===e');snapshot(page,'390x844-lookup-pinyin');page.locator('#catalogSearch').fill('gong3tong2');assert not entry.count();page.locator('[data-action=filter][data-v=grammar]').click();page.locator('#catalogSearch').fill('即使也');page.locator('[data-action=detail][data-v="g_jishi_ye_01"]').wait_for();snapshot(page,'390x844-lookup-grammar');assert_no_real_reviews(page);report['lookup']='PASS pinyin numeric tone and grammar query, focus retained';c.close()
  c=browser.new_context(viewport={'width':390,'height':844});page=c.new_page();page.goto(base+'/#ngu-canh');page.locator('#contextPack').select_option('77');page.locator('[data-action=step][data-v="1"]').first.click();page.locator('#output-practice summary').first.click();wrong=page.locator('[data-action=readingoption][data-v="1:0"]');correct=page.locator('[data-action=readingoption][data-v="1:4"]');assert wrong.inner_text()=='先通知大家再请他自己改时间';assert correct.inner_text()=='帮他找合适的时间并通知大家';wrong.click();assert page.locator('#reading-feedback-1').inner_text().startswith('Chưa đúng ·');correct.click();assert page.locator('#reading-feedback-1').inner_text().startswith('Đúng ·');assert 'Lần đầu: chưa đúng' in page.locator('#reading-first-1').inner_text();snapshot(page,'390x844-distractor-overlay');assert_no_real_reviews(page);c.close();report['distractors']='PASS actual rendered selected overlay and original answer index'
  browser.close()
 report['status']='PASS';assert len(report['cases'])==16;assert len(report['audio'])>=4
 print(json.dumps({k:v for k,v in report.items() if k!='cases'},ensure_ascii=False),flush=True)
finally:
 server.shutdown();(OUT/'report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False))
