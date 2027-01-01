"""Keep the closed pinyin feedback source identical in the two existing inline evaluators."""
from pathlib import Path
block=Path('v15/pinyin_rubric.js.txt').read_text().rstrip()+'\n'
for name,entry in [('dist/app.js','function evaluateDrill(d,input){'),('dist/luyen-noi-viet.html','function evaluate(d,input){')]:
 p=Path(name);s=p.read_text();assert s.count(entry)==1
 if 'function contextualPinyinFeedback(' not in s:s=s.replace(entry,'// BEGIN v15 pinyin rubric\n'+block+'// END v15 pinyin rubric\n'+entry,1)
 else:
  start=s.index('// BEGIN v15 pinyin rubric\n');end=s.index('// END v15 pinyin rubric\n',start)+len('// END v15 pinyin rubric\n');s=s[:start]+'// BEGIN v15 pinyin rubric\n'+block+'// END v15 pinyin rubric\n'+s[end:]
 anchor=" if(d.kind==='audit_probe'&&frameMatch(d,normalized))" if name.endswith('app.js') else ' if(frameMatch(d,v))'
 hook=" const phonetic=contextualPinyinFeedback(d,input);if(phonetic)return phonetic\n"
 if hook not in s:assert s.count(anchor)==1;s=s.replace(anchor,hook+anchor,1)
 p.write_text(s)
