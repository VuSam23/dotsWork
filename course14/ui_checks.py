"""Run the original UI cases, navigating the two new collapsed menus before old clicks."""
import os,re,sys
from pathlib import Path
for f in sorted(Path('v15').glob('headless-*.py')):
 if len(sys.argv)>1 and sys.argv[1] not in f.name:continue
 text=f.read_text()
 for var in re.findall('HANZI_[A-Z0-9_]+_OUT',text):os.environ[var]=str(Path('course14/shots')/f.stem)
 def open_menu(m):
  return "menu(pg,"+str('reflex-open' in m[0])+");"+m[0]
 def menu(page,foundation):
  page.locator('details.phonetics').wait_for(state='attached')
  if page.locator('details.phonetics:not([open])').count():page.locator('.phonetics > summary').click()
  if foundation and page.locator('details.foundation:not([open])').count():page.locator('.foundation > summary').click()
 adapted=re.sub(r"pg\.locator\('(?:main )?\[data-action=(?:sequence|reflex)-open\]'\)\.click\(\)",open_menu,text)
 if 'tone' in f.name or 'initial' in f.name:
  goto="pg.goto(base+'/#ngu-canh')"
  assert adapted.count(goto)==1
  adapted=adapted.replace(goto,goto+";menu(pg,False)")
  assert adapted.replace(";menu(pg,False)","")==text
 assert [x.strip() for x in text.split(';') if x.strip().startswith('assert ')]==[x.strip() for x in adapted.split(';') if x.strip().startswith('assert ')]
 exec(compile(adapted,str(f),'exec'),{'__file__':str(f),'__name__':'__main__','menu':menu})
 print('PASS UI',f,flush=True)
