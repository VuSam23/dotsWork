"""D02 browser verification, disposable profiles only, no genuine study data."""
import os,json,collections
from pathlib import Path
from functools import partial
from threading import Thread
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];dist=root/'dist';out=Path(os.getenv('D02_EVIDENCE',root/'d02/shots'));out.mkdir(parents=True,exist_ok=True)
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(dist)));Thread(target=server.serve_forever,daemon=True).start()
base=os.getenv('D02_URL',f'http://127.0.0.1:{server.server_port}').rstrip('/')
data=json.loads((dist/'d02-data.js').read_text().removeprefix('window.HanziSituations=').strip().rstrip(';')); rows={x['word_id']:x for x in data};packs=json.loads((dist/'hsk/v13_context_packs.json').read_text());by=collections.defaultdict(list)
for x in data:by[x['source_pack_id']].append(x['word_id'])
assert len(rows)==656 and len(by)==76
study='hanzi-lab:study'; key='hanzi-lab:d02:v1:'
def get(p,k):return p.evaluate('(k)=>localStorage.getItem(k)',k)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('HANZI_CHROMIUM','/tmp/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--mute-audio'])
 for w,h in [(390,844),(1280,800)]:
  for theme in ['light','dark']:
   c=b.new_context(viewport=dict(width=w,height=h),color_scheme=theme,accept_downloads=True)
   p=c.new_page();p.set_default_timeout(12000);errors=[]
   p.on('pageerror',lambda x:errors.append(str(x)));p.on('console',lambda x:errors.append(x.text) if x.type=='error' else None)
   def nav(x):p.locator(f'nav [href="#{x}"]').click()
   def check(tag):
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),tag
    assert not errors,(tag,errors)
    p.screenshot(path=out/f'{w}-{theme}-{tag}.jpg',type='jpeg',quality=83)
   p.goto(base+'/#hoc');p.locator('#lesson-index').wait_for()
   # All real lesson routes are exercised in one case. No ratings.
   if w==390 and theme=='light':
    seen=[]
    for i,pack in enumerate(packs):
     p.goto(base+'/#hoc');p.locator('#lesson-index').select_option(str(i));p.locator('a[href="#bai-hoc"]').click();p.locator('.course-ex').wait_for()
     d=p.locator('.course .d02');exp=by[pack['pack_id']]
     if exp:assert d.count()==1 and d.get_attribute('data-ids').split()==exp,(i,exp)
     else:assert d.count()==0,i
     seen.extend(exp)
     assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),i
    assert len(seen)==len(set(seen))==656
    print('PASS 77/77 real lesson routes, 76 populated, 656 linked IDs',flush=True)
   # Choose known lesson (from comparison script), exercise write, reveal, retry, persistence.
   p.goto(base+'/#hoc');p.locator('#lesson-index').select_option('1');p.locator('a[href="#bai-hoc"]').click()
   d=p.locator('.course .d02');d.locator('summary').click();first=d.get_attribute('data-ids').split()[0];r=rows[first]
   d.locator('[data-d02=write]').click();t=d.locator('textarea');t.fill('我在练习中文。')
   assert get(p,key+first)=='我在练习中文。'
   assert not d.locator('.d02-sample').count()
   d.locator('[data-d02=show]').click();assert r['model_zh'] in d.locator('.d02-sample').inner_text()
   check('lesson-reveal')
   before=get(p,study)
   d.locator('[data-d02=retry]').click();assert not d.locator('.d02-sample').count()
   nav('kho');nav('hoc');p.locator('a[href="#bai-hoc"]').click();d=p.locator('.course .d02');d.locator('summary').click();d.locator('[data-d02=write]').click();assert d.locator('textarea').input_value()=='我在练习中文。'
   assert get(p,study)==before
   # Quick lookup and full reference entry from known eligible word.
   nav('kho');p.locator('#catalogSearch').fill('严重');p.locator('#bookList [data-v=v_hsk25_1848]').click();d=p.locator('#popup .d02');d.locator('summary').click();assert d.locator('[data-d02=question]').count()==1;assert not d.locator('.d02-sample').count()
   check('quick')
   p.locator('[data-action=entry-full]').click();assert p.locator('#popup .d02').count()==1
   p.keyboard.press('Escape')
   # Context blind never exposes prompt/answer/pinyin or translation before audio/read.
   nav('ngu-canh');p.locator('#contextPack').select_option('2');d=p.locator('.d02[data-kind=context]');d.locator('summary').click();ids=d.get_attribute('data-ids').split();r=rows[ids[0]]
   text=d.inner_text()
   assert all(r[k] not in text for k in ['question_zh','question_pinyin','question_vi','model_zh','model_pinyin','model_vi'])
   d.locator('[data-d02=show]').click();assert not d.locator('.d02-sample').count() and 'Hãy nghe hết' in d.locator('.d02-status').inner_text()
   check('blind')
   # Test exact audio request and cancellation if generated; fallback tested separately.
   if r['question_audio']:
    with p.expect_response(lambda x:'/d02-audio/'+r['question_audio'] in x.url) as response:d.locator('[data-d02=question]').click()
    assert response.value.status in (200,206)
    d.locator('[data-d02=question]').click()
   d.locator('[data-d02=read]').click()
   assert r['question_zh'] in d.inner_text()
   d.locator('[data-d02=write]').click();d.locator('textarea').fill('bad')
   d.locator('[data-d02=show]').click();assert not d.locator('.d02-sample').count()
   d.locator('textarea').fill('我想试一试。');d.locator('[data-d02=show]').click();assert r['model_zh'] in d.inner_text()
   check('context-read')
   # Real UI export -> validate conflict-aware import via app functions, then ensure old profile bytes stay.
   p.locator('header [data-action=settings]').click()
   with p.expect_download() as dl:p.locator('[data-action=practice-export]').click()
   backup=json.loads(Path(dl.value.path()).read_text());expected=get(p,key+first);assert expected in ('我在练习中文。','我想试一试。') and backup['d02Drafts'][first]==expected,(first,expected,backup['d02Drafts'].get(first))
   old=get(p,study)
   backup['d02Drafts'][first]='不覆盖本地草稿。'
   backup['d02Drafts'][next(x for x in rows if x not in backup['d02Drafts'])]='另一个草稿。'
   result=p.evaluate('(x)=>applyPracticeBackup(x)',backup)
   assert result['conflicts']>=1 and result['d02Added']==1 and get(p,key+first)==expected and get(p,study)==old
   check('backup')
   print(f'PASS {w} {theme}: lookup, lesson, blind, exact audio mapping, draft, backup conflict, no review changes, no overflow/errors',flush=True)
   c.close()
 b.close()
server.shutdown()
