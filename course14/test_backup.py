"""Chrome headless, disposable profiles only. Run from the repository root."""
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
import json,os
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
out=Path(os.getenv('HANZI_HEADLESS_OUT',root/'course14/shots'))
out.mkdir(exist_ok=True,parents=True)
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root/'dist')))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/#hoc'
course='hanzi-lab:course-v14'
study='hanzi-lab:study'
grammar='hanzi-lab:micro-grammar:v1'
packs=[p['pack_id'] for p in json.loads((root/'dist/hsk/v13_context_packs.json').read_text())]
assert len(packs)==77
def profile():
 c=browser.new_context(viewport=dict(width=width,height=height),color_scheme=theme,accept_downloads=True)
 p=c.new_page()
 p.set_default_timeout(10000)
 p.on('pageerror',lambda exc:errors.append(str(exc)))
 p.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
 p.goto(url)
 p.locator('#lesson-index').wait_for()
 assert 'HeadlessChrome' in p.evaluate('navigator.userAgent')
 p.locator('header [data-action=settings]').click()
 p.locator('#cap').fill('51')
 p.locator('[data-action=limits]').click()
 assert json.loads(get(p,study))['daily_review_cap']==51
 return p
def get(p,key):
 return p.evaluate('(k)=>localStorage.getItem(k)',key)
def put(p,values):
 p.evaluate('items=>{for(const [k,v] of Object.entries(items))localStorage.setItem(k,JSON.stringify(v))}',values)
def snapshot(p):
 return p.evaluate('()=>({...localStorage})')
def check(p,label,shot=False):
 dims=p.evaluate("""()=>[document.documentElement,...document.querySelectorAll('dialog[open],dialog[open] #popup')].map(e=>[e.clientWidth,e.scrollWidth])""")
 assert all(x>=y for x,y in dims),(label,dims)
 assert not errors,errors
 if shot:p.screenshot(path=str(out/f'p0-{width}-{theme}-{label}.png'))
def settings(p):
 p.locator('header [data-action=settings]').click()
 p.locator('[data-action=practice-export]').wait_for()
 check(p,'settings')
def download(p,action):
 with p.expect_download() as d:p.locator('[data-action='+action+']').click()
 return d.value.suggested_filename,Path(d.value.path()).read_bytes()
def stage(p,data):
 settings(p)
 with p.expect_file_chooser() as chooser:p.locator('[data-action=practice-import]').click()
 chooser.value.set_files(dict(name='backup.json',mimeType='application/json',buffer=data))
 p.locator('[data-action=practice-accept]').wait_for()
 check(p,'confirm')
def accept(p):
 p.locator('[data-action=practice-accept]').click()
 p.locator('dialog').get_by_text('Kết quả nhập nháp').wait_for()
 check(p,'result')
 return p.locator('dialog').inner_text()
def close(p):
 p.locator('dialog [data-action=close]').first.click()
def encode(x):return json.dumps(x,ensure_ascii=False).encode()
def run():
 a=profile()
 # Real UI creates a skip, completion mark and selected lesson.
 a.locator('a[href="#bai-hoc"]').click()
 a.locator('.course summary').first.click()
 skip=a.locator('[data-action=lesson-skip]').first
 skip_id=skip.get_attribute('data-v')
 skip.click()
 a.locator('[data-action=lesson-done]').click()
 assert a.locator('#lesson-index').input_value()=='1'
 a.locator('#lesson-index').select_option('76')
 a.locator('a[href="#bai-hoc"]').click()
 write='  学习。\nTôi đọc <b> & "giữ nháp" ☀️\n'
 a.locator('#lesson-write').fill(write)
 a.locator('#lesson-blank').fill('今天')
 put(a,{course+':'+pid:{'blank':f'第{i+1}课','write':f'  备份{i}  '} for i,pid in enumerate(packs[:-1])})
 before=snapshot(a)
 settings(a)
 name,payload=download(a,'practice-export')
 assert name=='hanzi_lab_practice_backup.json' and snapshot(a)==before
 data=json.loads(payload)
 assert data['version']==1 and data['partial']==False and 'records' not in data and 'migration' not in data
 assert data['course']==dict(done=[0],skipped=[skip_id],index=76),data['course']
 assert len(data['courseDrafts'])==77 and data['courseDrafts'][packs[-1]]==dict(write=write,blank='今天')
 for pid in packs:assert data['courseDrafts'][pid]==json.loads(before[course+':'+pid])
 a.context.close()

 b=profile()
 put(b,{grammar:{'test':'unchanged'}})
 settings(b)
 filename,fsrs=download(b,'export')
 assert filename=='learner_state.json' and 'course' not in json.loads(fsrs)
 close(b)
 before=snapshot(b)
 stage(b,payload)
 assert snapshot(b)==before
 check(b,'preview',True)
 assert '77 nháp cuối bài' in b.locator('dialog').inner_text()
 msg=accept(b)
 assert '77 nháp cuối bài' in msg and '1/77' in msg and '0 nháp xung đột' in msg
 check(b,'restored',True)
 close(b)
 assert b.locator('#lesson-index').input_value()=='76'
 assert json.loads(get(b,course))==data['course']
 for pid in packs:assert json.loads(get(b,course+':'+pid))==data['courseDrafts'][pid]
 assert get(b,study)==before[study] and get(b,grammar)==before[grammar]
 settings(b)
 assert download(b,'export')[1]==fsrs
 close(b)
 b.reload()
 b.locator('a[href="#bai-hoc"]').click()
 assert b.locator('#lesson-write').input_value()==write and b.locator('#lesson-blank').input_value()=='今天'
 b.locator('#lesson-index').select_option('0')
 b.locator('.course summary').first.click()
 assert 'Học lại' in b.locator('[data-action=lesson-skip][data-v="'+skip_id+'"]').inner_text()
 check(b,'lesson')
 b.context.close()

 c=profile()
 other=c.evaluate("id=>HS.words.find(w=>w.hsk30_level===4&&w.id!==id).id",skip_id)
 k=course+':'+packs[0]
 k2=course+':'+packs[1]
 put(c,{course:{'done':[3],'skipped':[other],'index':0},k:{'write':'Bản trên máy','blank':''},k2:{'blank':'  待定  '}})
 c.reload()
 before=get(c,study)
 stage(c,payload)
 # A newer local save after the preview must win too.
 put(c,{k:{'write':'Bản mới nhất','blank':''}})
 assert 'Giữ nguyên 2 nháp xung đột' in accept(c)
 check(c,'conflicts',True)
 close(c)
 assert get(c,study)==before
 assert json.loads(get(c,k))==dict(blank='第1课',write='Bản mới nhất')
 assert json.loads(get(c,k2))==dict(blank='  待定  ',write='  备份1  ')
 assert json.loads(get(c,course))==dict(index=0,done=[3,0],skipped=[other,skip_id])
 assert c.locator('#lesson-index').input_value()=='0'
 prev=snapshot(c)
 stage(c,payload)
 assert '0 nháp cuối bài' in accept(c)
 close(c)
 assert snapshot(c)==prev
 legacy={k:data[k] for k in ('schema','version','seen','contextDrafts','writingDrafts')}
 stage(c,encode(legacy))
 accept(c)
 close(c)
 assert snapshot(c)==prev
 if width==390:
  for bad in [dict(course={'index':77}),dict(course={'done':[-1]}),dict(course={'skipped':['unknown']}),dict(courseDrafts={'__proto__':{'write':'bad'}}),dict(courseDrafts={packs[0]:{'blank':1}}),dict(courseDrafts={packs[0]:{'extra':'bad'}})]:
   settings(c)
   c.locator('#practiceImporter').set_input_files(dict(name='bad.json',mimeType='application/json',buffer=encode({**legacy,'contextDrafts':{packs[0]:'no write'},**bad})))
   c.locator('dialog').get_by_text('Không thể nhập nháp').wait_for()
   assert snapshot(c)==prev and not c.locator('[data-action=practice-accept]').count()
   close(c)
  # Simulate a full device on one lesson key. Retry must recover only the missing draft.
  c.evaluate("""k=>{localStorage.removeItem(k);const setter=Storage.prototype.setItem;
    Storage.prototype.setItem=function(key,v){if(key===k)throw Error('quota');setter.call(this,key,v)}}""",course+':'+packs[-1])
  stage(c,payload)
  assert 'Có phần chưa lưu được' in accept(c)
  assert get(c,course+':'+packs[-1]) is None and get(c,study)==before
  close(c)
  c.reload()
  stage(c,payload)
  assert '1 nháp cuối bài' in accept(c)
  close(c)
  assert snapshot(c)==prev
  c.evaluate("k=>localStorage.setItem(k,'{')",k)
  settings(c)
  partial=json.loads(download(c,'practice-export')[1])
  assert partial['partial'] and len(partial['courseDrafts'])==76
  close(c)
  stage(c,payload)
  assert 'Có phần chưa lưu được' in accept(c)
  assert get(c,k)=='{' and get(c,study)==before
 check(c,'end')
 c.context.close()
 print('PASS',width,height,theme,'77 draft round trips, local index, union, concurrent edits, repeated and legacy imports, FSRS bytes unchanged, errors',errors,flush=True)
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=os.environ.get('HANZI_CHROMIUM','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--mute-audio'])
  for width,height,theme in [(390,844,'light'),(1280,800,'dark')]:
   errors=[]
   run()
  browser.close()
finally:server.shutdown()
