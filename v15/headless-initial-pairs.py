"""Real headless UI; device speech callbacks deliberately simulated, not ear validation."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright
import json,os
root=Path(__file__).resolve().parents[1];out=Path(os.environ['HANZI_INITIAL_OUT']);out.mkdir(parents=True,exist_ok=True)
rows=[r.split('\t') for r in (root/'v15/initial-pairs.tsv').read_text().splitlines()]
initials={z:t for base,a,b,c,d,e,f in rows for z,t in [(a,base),(d,base+'h')]}
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root/'dist')));Thread(target=srv.serve_forever,daemon=True).start();base=f'http://127.0.0.1:{srv.server_port}'
mock="""window.__utterances=[];window.__voiceLang='zh-CN';window.__autoEnd=false;
window.SpeechSynthesisUtterance=class{constructor(text){this.text=text}};
Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{speaking:false,getVoices:()=>window.__voiceLang?[{lang:window.__voiceLang}]:[],cancel(){this.speaking=false;},speak(u){this.speaking=true;window.__utterances.push(u);if(window.__autoEnd){this.speaking=false;u.onend?.()}}}});
window.__finish=()=>{const u=window.__utterances.at(-1);window.speechSynthesis.speaking=false;u.onend?.()};
window.__fail=()=>{window.__utterances.at(-1).onerror?.({error:'synthesis-failed'})};
"""
def check_blind(pg):
 panel=pg.locator('#tone-drill')
 assert not any(z in panel.inner_text() or z in panel.inner_html() for z in initials)
 assert not any(p in panel.inner_html() for r in rows for p in (r[2],r[5]))
 assert pg.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1')
 assert pg.locator('dialog').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
 return panel
def shot(pg,name):pg.screenshot(path=str(out/(name+'.jpg')),quality=86)
report=[]
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ['HANZI_CHROMIUM'],headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--no-zygote','--disable-gpu'])
  for width,height in [(390,844),(1280,800)]:
   for theme in ['light','dark']:
    c=browser.new_context(viewport={'width':width,'height':height},color_scheme=theme);c.add_init_script(mock);pg=c.new_page();errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
    pg.goto(base+'/#ngu-canh');assert 'HeadlessChrome' in pg.evaluate('navigator.userAgent');assert pg.locator('html').get_attribute('data-theme')==theme
    pg.locator('[data-action=initial-open]').click();panel=check_blind(pg);assert panel.locator('[data-action=tone-answer]').first.is_disabled();tag=f'{width}-{theme}'
    shot(pg,tag+'-blind')
    pg.evaluate("window.__voiceLang='en-US'");panel.locator('[data-action=tone-play]').click();assert 'Chưa nghe được' in panel.inner_text();assert pg.evaluate('window.__utterances.length')==0;assert panel.locator('[data-action=tone-answer]').first.is_disabled();shot(pg,tag+'-no-voice')
    pg.evaluate("window.__voiceLang='zh-CN'");panel.locator('[data-action=tone-play]').click();assert panel.locator('[data-action=tone-answer]').first.is_disabled();pg.evaluate('window.__fail()');assert 'Chưa nghe được' in panel.inner_text();assert panel.locator('[data-action=tone-answer]').first.is_disabled()
    seen=[];correct=0
    for i in range(10):
     check_blind(pg);panel.locator('[data-action=tone-play]').press('Enter')
     assert panel.locator('[data-action=tone-answer]').first.is_disabled();assert 'Đang phát' in panel.inner_text()
     data=pg.evaluate("()=>{const u=window.__utterances.at(-1);return [u.text,u.lang,u.voice.lang,u.rate]}")
     z,lang,voice,rate=data;assert z in initials and lang==voice=='zh-CN' and rate==1;seen.append(z)
     pg.evaluate('window.__finish()')
     assert panel.locator('[data-action=tone-answer]').first.is_enabled();check_blind(pg)
     assert panel.locator('[data-action=tone-answer]').evaluate_all('es=>es.map(e=>e.dataset.v)')==[initials[z][0],initials[z][0]+'h']
     expected=initials[z];chosen=expected if i%2==0 else (expected[0] if expected.endswith("h") else expected+"h");correct+=chosen==expected
     choice=panel.locator(f'[data-action=tone-answer][data-v="{chosen}"]');assert choice.bounding_box()['height']>=44;choice.press('Enter')
     assert ('Đúng ·' if chosen==expected else 'Chưa đúng ·') in panel.inner_text();assert z in panel.inner_text()
     if i==0:
      shot(pg,tag+'-answer')
      pg.evaluate('window.__autoEnd=true')
      for t in [expected[0],expected[0]+"h"]:
       n=pg.evaluate('window.__utterances.length');panel.locator(f'[data-action=tone-compare][data-v="{t}"]').click()
       pg.wait_for_function('(n)=>window.__utterances.length>n',arg=n)
       zz=pg.evaluate('window.__utterances.at(-1).text');assert initials[zz]==t and zz in panel.inner_text()
      pg.evaluate('window.__autoEnd=false')
     panel.locator('[data-action=tone-next]').click()
    assert len(set(seen))==10 and sorted(sum(initials[z][0]==k for z in seen) for k in ["z","c","s"])==[2,4,4]
    for k in ["z","c","s"]:assert sum(initials[z]==k for z in seen)==sum(initials[z]==k+"h" for z in seen)
    assert f'{correct}/10' in panel.inner_text();shot(pg,tag+'-score')
    # Close while speech pending, then invoke stale callback: must not reveal a question or change study log.
    panel.locator('[data-action=initial-open]').click();panel.locator('[data-action=tone-play]').click();pg.locator('[data-action=close]').click();pg.evaluate('window.__finish()');assert not pg.locator('dialog').is_visible()
    assert pg.evaluate("()=>!JSON.parse(localStorage.getItem('hanzi-lab:study')||'null')?.migration?.per_review_log?.length")
    # A stalled synthesis must time out and a late completion cannot unlock grading.
    pg.clock.install();pg.locator('[data-action=initial-open]').click();panel=check_blind(pg);panel.locator('[data-action=tone-play]').click()
    pg.clock.fast_forward(8100);assert 'Chưa nghe được' in panel.inner_text();assert panel.locator('[data-action=tone-answer]').first.is_disabled()
    pg.evaluate('window.__finish()');assert panel.locator('[data-action=tone-answer]').first.is_disabled();shot(pg,tag+'-timeout');pg.locator('[data-action=close]').click()
    # Start the other mode: fresh score and exactly 1/3 controls, not consonant choices.
    pg.locator('[data-action=tone-open]').click();panel=pg.locator('#tone-drill');assert 'Lượt 1/10' in panel.inner_text()
    assert panel.locator('[data-action=tone-answer]').evaluate_all('es=>es.map(e=>e.dataset.v)')==['1','3']
    assert panel.locator('[data-action=tone-answer]').first.is_disabled();pg.locator('[data-action=close]').click()
    assert not errors,errors;report.append({'viewport':[width,height],'theme':theme,'round':10,'groups':'2/4/4 mixed; each pair balanced','correct':correct,'no_voice_and_error':'PASS','pair_replay':'PASS','cross_mode_reset':'PASS','timeout':'PASS','stale_close':'PASS','errors':errors,'voice':'simulated device callbacks; human audio not evaluated'});c.close()
  browser.close()
finally:srv.shutdown()
(out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))
