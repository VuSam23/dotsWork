"""Real Chromium isolated QA of v1.5, old routes and optional new area."""
import json,os,csv,collections
from pathlib import Path
from functools import partial
from threading import Thread
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];dist=root/'dist'
out=Path(os.getenv('L2_QA_DIR',root/'release15/qa/shots'));out.mkdir(parents=True,exist_ok=True)
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Q,directory=str(dist)));Thread(target=server.serve_forever,daemon=True).start()
base=os.getenv('HANZI_PUBLIC_URL',f'http://127.0.0.1:{server.server_port}').rstrip('/')
data=json.loads((dist/'l2-data.js').read_text().removeprefix('window.HanziL2Data=').strip().rstrip(';'))
d02=json.loads((dist/'d02-active.js').read_text().removeprefix('window.HanziSituations=').split(';\n')[0])
arch=json.loads((dist/'d02-data.js').read_text().removeprefix('window.HanziSituations=').strip().rstrip(';'))
rows={r['word_id']:r for r in d02};held=[r for r in arch if r['qa_indirect']];holds={r['item_id'] for r in csv.DictReader((root/'hold_for_native_review.tsv').open(),delimiter='\t')}
packs=json.loads((dist/'hsk/v13_context_packs.json').read_text())
by=collections.defaultdict(list)
for r in d02:by[r['source_pack_id']].append(r['word_id'])
storage='hanzi-lab:study';prefix='hanzi-lab:d02:v1:'
def store(p,k):return p.evaluate('(k)=>localStorage.getItem(k)',k)
def snap(p):return p.evaluate('()=>Object.fromEntries(Object.entries(localStorage).sort())')
def no_hold(p):assert not(set(p.locator('[data-l2-id]').evaluate_all('els=>els.map(e=>e.dataset.l2Id)'))&holds)
with sync_playwright() as pw:
 launch_args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--mute-audio']
 kw=dict(executable_path=os.getenv('HANZI_CHROMIUM',str(root.parents[1]/'l100d-tools/chromium')),headless=True,args=launch_args)
 if os.getenv('HANZI_PUBLIC_URL') and os.getenv('HTTPS_PROXY'):kw['proxy']={'server':os.environ['HTTPS_PROXY']}
 b=pw.chromium.launch(**kw)
 for w,h in [(390,844),(1280,800)]:
  for theme in ['light','dark']:
   c=b.new_context(viewport=dict(width=w,height=h),color_scheme=theme,accept_downloads=True)
   p=c.new_page();p.set_default_timeout(15000);errs=[];req=[]
   p.on('pageerror',lambda e:errs.append('page: '+str(e)))
   p.on('console',lambda e:errs.append('console: '+e.text) if e.type=='error' else None)
   p.on('request',lambda r:req.append(r.url))
   def nav(route):
    p.locator(f'nav a[href="#{route}"]').click()
    p.wait_for_function('(x)=>location.hash==="#"+x',arg=route)
   def check(tag,screenshot=True):
    assert p.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1'),tag
    assert not errs,(tag,errs)
    no_hold(p)
    if screenshot:p.screenshot(path=out/f'{w}-{theme}-{tag}.jpg',type='jpeg',quality=83)
   def hit(l):
    l.evaluate("e=>e.scrollIntoView({block:'center',inline:'nearest'})")
    assert l.evaluate("""e=>{const r=e.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2,t=document.elementFromPoint(x,y);return r.height>=44&&r.width>=44&&!!t&&(t===e||e.contains(t))}"""),l.get_attribute('data-l2')
   p.goto(base+'/#hoc');p.locator('#lesson-index').wait_for()
   assert p.locator('.version').inner_text()=='v1.5'
   assert p.locator('nav a').count()==4 and p.locator('html').get_attribute('data-theme')==theme
   assert 'HeadlessChrome' in p.evaluate('navigator.userAgent')
   assert not any('/d02-data.js' in x for x in req)
   before=store(p,storage);allbefore=snap(p)
   p.locator('main a.l2-entry').click()
   p.locator('.l2-page').wait_for()
   assert 'Chưa có audio riêng' in p.locator('.l2-notice').inner_text()
   assert not p.locator('.l2-result').count()
   check('L2-start')
   # Verify all groups and their item counts in one desktop or mobile test, no auto-grade.
   if w==390 and theme=='light':
    seen=[]
    for j,grp in enumerate(data['pairs']):
     p.locator('[data-l2-select=pair]').select_option(str(j))
     for n,r in enumerate(grp['drills']):
      assert p.locator('[data-l2-id]').get_attribute('data-l2-id')==r['drill_id']
      assert not p.locator('.l2-result').count()
      seen.append(r['drill_id']);check('D05-all',False)
      if n<len(grp['drills'])-1:p.locator('[data-l2=next]').click()
    assert len(seen)==len(set(seen))==153 and not (set(seen)&holds)
   p.locator('[data-l2-select=pair]').select_option('0')
   r=data['pairs'][0]['drills'][0];bad=next(x for x in r['options_zh'].split(';') if x!=r['answer_zh'])
   q=p.locator(f'[data-l2=choose][data-value="{bad}"]');hit(q);q.click()
   assert p.locator('.l2-choice.state-wrong').count()==1 and p.locator('.l2-choice.state-correct').count()==1
   assert r['model_zh'] in p.locator('.l2-result').inner_text();check('D05-wrong')
   p.locator('[data-l2=retry]').click();assert not p.locator('.l2-result').count()
   p.locator(f'[data-l2=choose][data-value="{r["answer_zh"]}"]').click()
   assert 'Khớp đáp án' in p.locator('.l2-result').inner_text();check('D05-correct')
   p.locator('.l2-self summary').click()
   p.locator('[data-l2-draft]').fill('我会按时到工厂。')
   p.locator('[data-l2=mode][data-value=d06]').click()
   assert not p.locator('.l2-result').count()
   if w==390 and theme=='light':
    seen=[]
    for j,g in enumerate(data['grammar']):
     p.locator('[data-l2-select=gram]').select_option(str(j))
     for n,r0 in enumerate(g['diagnoses']+g['rewrites']):
      kid=r0.get('diagnosis_id',r0.get('rewrite_id'))
      assert p.locator('[data-l2-id]').get_attribute('data-l2-id')==kid and not p.locator('.l2-result').count()
      seen.append(kid);check('D06-all',False)
      if n<len(g['diagnoses']+g['rewrites'])-1:p.locator('[data-l2=next]').click()
    assert len(seen)==len(set(seen))==52
   p.locator('[data-l2-select=gram]').select_option('0')
   d=data['grammar'][0]['diagnoses'][0]
   assert d['wrong_zh'] in p.locator('.l2-stem').inner_text() and d['correct_zh'] not in p.locator('#l2-work').inner_text()
   p.locator('[data-l2-draft]').fill('请把这份报告看一看。');hit(p.locator('[data-l2=reveal]'));p.locator('[data-l2=reveal]').click()
   assert d['correct_zh'] in p.locator('.l2-result').inner_text() and d['valid_alternative_zh'] in p.locator('.l2-result').inner_text()
   check('D06-diagnosis')
   nav('kho');check('lookup');nav('hoc');p.locator('main a.l2-entry').click()
   assert p.locator('[data-l2-draft]').input_value()=='请把这份报告看一看。'
   assert p.locator('.l2-result').count()==1
   p.locator('[data-l2=next]').click();p.locator('[data-l2=next]').click();p.locator('[data-l2=next]').click()
   rw=data['grammar'][0]['rewrites'][0];assert p.locator('[data-l2-id]').get_attribute('data-l2-id')==rw['rewrite_id']
   p.locator('[data-l2-draft]').fill(rw['model_zh']);p.locator('[data-l2=reveal]').click();assert rw['valid_alternative_zh'] in p.locator('.l2-result').inner_text();check('D06-rewrite')
   p.locator('[data-l2=mode][data-value=d05]').click()
   p.locator('.l2-self summary').click()
   assert p.locator('[data-l2-draft]').input_value()=='我会按时到工厂。'
   assert store(p,storage)==before
   assert snap(p)==allbefore,(set(snap(p))-set(allbefore),[(k,allbefore.get(k),snap(p).get(k)) for k in set(snap(p))|set(allbefore) if snap(p).get(k)!=allbefore.get(k)])
   assert not any('/d02-audio/' in x or '/media/' in x or '/audio/' in x for x in req),'L2 must not play audio'
   # Old routes, including all lessons and exact D02 eligibility in one profile.
   nav('noi-viet');p.locator('iframe.practice-frame').wait_for();check('speaking')
   assert p.locator('main a.l2-entry').count()==1
   if w==390 and theme=='light' and not os.getenv('HANZI_PUBLIC_URL'):
    seen=[]
    for i,pack in enumerate(packs):
     nav('hoc');p.locator('#lesson-index').select_option(str(i));p.locator('a[href="#bai-hoc"]').click();p.locator('.course-ex').wait_for()
     d=p.locator('.course .d02');exp=by[pack['pack_id']]
     if exp:assert d.count()==1 and d.get_attribute('data-ids').split()==exp,(i,exp)
     else:assert d.count()==0,i
     seen.extend(exp);check('lesson-all',False)
    assert len(seen)==len(set(seen))==641
    print('PASS all routes 77 lessons, 641 linked D02, all 153 D05 and 52 D06 items',flush=True)
   nav('hoc');p.locator('#lesson-index').select_option('1');p.locator('a[href="#bai-hoc"]').click()
   d=p.locator('.course .d02');d.locator('summary').click();first=d.get_attribute('data-ids').split()[0];r=rows[first]
   d.locator('[data-d02=write]').click();d.locator('textarea').fill('我在练习中文。')
   d.locator('[data-d02=show]').click();assert r['model_zh'] in d.locator('.d02-sample').inner_text()
   check('D02-lesson')
   nav('kho');p.locator('#catalogSearch').fill(held[0]['hanzi']);p.locator('#bookList [data-v="'+held[0]['word_id']+'"]').click()
   assert not p.locator('#popup .d02').count();p.keyboard.press('Escape')
   nav('ngu-canh');p.locator('#contextPack').select_option('2');d=p.locator('.d02[data-kind=context]');d.locator('summary').click()
   r=rows[d.get_attribute('data-ids').split()[0]]
   assert all(r[k] not in d.inner_text() for k in ['question_zh','question_pinyin','question_vi','model_zh','model_pinyin','model_vi'])
   d.locator('[data-d02=show]').click();assert not d.locator('.d02-sample').count()
   check('D02-blind')
   with p.expect_response(lambda x:'/d02-audio/'+r['question_audio'] in x.url) as resp:d.locator('[data-d02=question]').click()
   assert resp.value.status in (200,206);d.locator('[data-d02=question]').click()
   d.locator('[data-d02=read]').click();assert r['question_zh'] in d.inner_text()
   d.locator('[data-d02=write]').click();d.locator('textarea').fill('我想试一试。')
   d.locator('[data-d02=show]').click();assert r['model_zh'] in d.inner_text()
   check('D02-read')
   # Historical held D02 drafts remain exported and restored even though card hidden.
   heldid=held[0]['word_id'];p.evaluate('(k)=>localStorage.setItem(k,"原来的草稿。")',prefix+heldid)
   assert p.evaluate('(id)=>HanziD02.snapshot()[id]',heldid)=='原来的草稿。'
   assert p.evaluate('(id)=>HanziD02.validate({[id]:"旧草稿"})[id]',heldid)=='旧草稿'
   p.locator('header [data-action=settings]').click()
   with p.expect_download() as dl:p.locator('[data-action=practice-export]').click()
   backup=json.loads(Path(dl.value.path()).read_text());assert backup['d02Drafts'][heldid]=='原来的草稿。'
   old=store(p,storage);backup['d02Drafts'][heldid]='不覆盖。'
   res=p.evaluate('(x)=>applyPracticeBackup(x)',backup)
   assert res['conflicts']>=1 and store(p,prefix+heldid)=='原来的草稿。' and store(p,storage)==old
   check('backup');assert store(p,storage)==before
   print(f'PASS {w}x{h} {theme}: D05 selection/read/self-draft, D06 correction/rewrite, hit targets, all 4 tabs, D02 blind/audio/hidden HOLD, legacy draft backup & no FSRS writes; 0 overflow/errors',flush=True)
   c.close()
 b.close()
server.shutdown()
