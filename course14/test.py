from pathlib import Path
exec(Path('v15/browser_headless.py').read_text().split('\ntry:\n with sync_playwright()')[0])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=str(exe),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--no-zygote','--mute-audio'])
 for w,h in [(390,844),(1280,800)]:
  page=b.new_page(viewport=dict(width=w,height=h))
  page.set_default_timeout(4200)
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  try:
   page.goto(base+'/#hoc')
   a=page.locator
   a('#lesson-index').wait_for()
   assert 'HeadlessChrome' in page.evaluate('navigator.userAgent')
   assert a('header [data-action=settings]').is_visible()
   a('header [data-action=settings]').click()
   assert 'tuần' in a('#popup').inner_text()
   page.keyboard.press('Escape')
   assert page.evaluate('state.daily_new_cap')==6
   assert a('#lesson-index option').count()==77
   print(page.evaluate("""()=>[queueForDay().plan.map(e=>e.w.hanzi||e.w.pattern),effective(catalog.get('v_hsk25_1601')).example,HS.words.filter(w=>w.hsk30_level===4&&!effective(w).han_viet).length]"""))
   results=page.evaluate("""()=>{
    const missing=new Set(),blocks=[],broken=[],ids=new Set(),bad=[],n=s=>s.replace(/[^一-鿿]/g,'')
    for(const [i,p] of HS.contexts.entries()){
     Course.set(i)
     const el=document.createElement('div');el.innerHTML=Course.pageView()
     if(el.querySelectorAll('.course-ex section').length!==4||/undefined|\\[object Object\\]/.test(el.textContent))bad.push(i)
     const s=n(el.querySelector('.passage').textContent)
     blocks.push(s.length)
     if(s!==n(p.items.map(l=>l.zh).join('')))bad.push('tokens'+i)
     if([...n(p.rewrite.chunks_zh.join(''))].sort().join('')!==[...n(p.rewrite.answer_zh)].sort().join(''))broken.push(i)
     for(const t of p.items.flatMap(l=>l.tokens)){
      const word=catalog.get(t.v_id)
      if(n(t.t)&&(!t.p||!(word&&effective(word).meaning_vi||glossTest(t))))missing.add(t.t)
     }
     el.querySelectorAll('[data-action=lesson-skip]').forEach(e=>ids.add(e.dataset.v))
    }
    Course.set(0)
    return [Math.min(...blocks),Math.max(...blocks),[...missing],broken,bad,ids.size]
   }""".replace('glossTest(t)',"("+Path('dist/course.js').read_text().split('const gloss=')[1].splitlines()[0]+")[t.t]"))
   print('PASSAGE',results,flush=True)
   assert results[0]>=100 and results[1]<=200 and not any(results[2:5])
   a('a[href="#bai-hoc"]').click()
   a('.course summary').first.click()
   a('[data-action=lesson-skip]').first.click()
   assert 'Học lại' in a('.course').inner_text()
   assert_no_real_reviews(page)
   a('.course summary').first.click()
   a('.course summary').nth(3).click()
   no_overflow(page,'reader');snapshot(page,f'{w}-reader')
   a('.lex').first.click();assert 'Tra nhanh' in a('#popup').inner_text()
   page.keyboard.press('Escape')
   a('#lesson-index').select_option('12')
   a('#lesson-write').fill('我想去。你呢？一起走吧。')
   a('#lesson-blank').fill(a('#blank-result').get_attribute('data-answer'))
   a('[data-action=lesson-check]').click();assert 'Khớp' in a('#blank-result').inner_text()
   a('[data-action=lesson-part]').first.click()
   a('[data-action=lesson-pick]').first.click()
   no_overflow(page,'exercise')
   page.reload();assert '一起走' in a('#lesson-write').input_value()
   assert a('#lesson-index').input_value()=='12'
   a('[data-action=lesson-done]').click()
   assert a('#lesson-index').input_value()=='13'
   snapshot(page,f'{w}-continue')
   a('[data-action=session-start]').click()
   assert 'Bài 14' in a('main').inner_text()
   assert_no_real_reviews(page)
   assert results[5]==1000
   a('.course-word [data-action=lesson-learn]').first.evaluate("e=>e.closest('details').open=true")
   learn=a('.course-word [data-action=lesson-learn]').first
   uid=learn.get_attribute('data-v')
   learn.click()
   a('[data-action=flip]').click()
   a('[data-action=session-recall]').click()
   a('[data-action=answer]').click()
   assert_no_real_reviews(page)
   a('[data-action=rate][data-v=fail]').click()
   assert page.evaluate("id=>state.migration.per_review_log.length===1 && state.migration.fsrs_cards[id].listening.reps===1",uid)
   page.goto(base+'/#tien-do')
   assert '1 / 1000' in a('#core-learning-progress').inner_text()
   assert a('#core-learning-progress [data-action=detail]').first.get_attribute('data-v')==uid
   assert not errors,errors
   print('PASS',w,h,'settings, lesson, skip, popup, exercises, draft, completion, resume, no fake reviews')
  finally:
   print('errors',errors)
   page.close()
 b.close()
server.shutdown()
