"""Embed a closed AI-authored variant set in both UI evaluators; do not edit the catalog."""
from pathlib import Path
import json
x=json.loads(Path('v15/translation-variants.json').read_text());assert x['native_reviewed'] is False
block='// BEGIN v15 closed translation variants\nconst additionalWritingVariants='+json.dumps(x['variants'],ensure_ascii=False,separators=(',',':'))+";\nfunction explicitTranslationVariant(d,input,normalize){const known=additionalWritingVariants[d.id];if(!known||!known.some(s=>normalize(s)===normalize(input)))return null;return {status:'variant',message:'Cách diễn đạt tương đương về nghĩa. Hãy so sánh cấu trúc mục tiêu trong mẫu. '+(d.reason_vi||'')}}\n// END v15 closed translation variants\n"
for name,entry,norm in [('dist/app.js','function evaluateDrill(d,input){','normalizeDrill'),('dist/luyen-noi-viet.html','function evaluate(d,input){','norm')]:
 p=Path(name);s=p.read_text();assert s.count(entry)==1
 if '// BEGIN v15 closed translation variants' not in s:s=s.replace(entry,block+entry,1)
 else:
  a=s.index('// BEGIN v15 closed translation variants');b=s.index('// END v15 closed translation variants\n',a)+len('// END v15 closed translation variants\n');s=s[:a]+block+s[b:]
 anchor=' const phonetic=contextualPinyinFeedback(d,input);if(phonetic)return phonetic\n';hook=f' const explicit=explicitTranslationVariant(d,input,{norm});if(explicit)return explicit\n';assert s.count(anchor)==1
 if hook not in s:s=s.replace(anchor,hook+anchor,1)
 p.write_text(s)
