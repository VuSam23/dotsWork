from pathlib import Path
import json
cfg=json.loads(Path('v15/reading-distractors.json').read_text());assert cfg['native_reviewed'] is False
catalog=json.loads(Path('dist/catalog.js').read_text().removeprefix('const HS=').strip().rstrip(';'));packs={p['pack_id']:p for p in catalog['contexts']};out={}
for u in cfg['overrides']:
 q=packs[u['pack_id']]['reading_questions'][u['question']];old=q.get('options_zh') or q['options_vi'];assert q['answer_index']==u['correct_index'];assert old[q['answer_index']]==u['options'][q['answer_index']];assert len(old)==len(u['options'])==len(set(u['options']));out[u['pack_id']+':'+str(u['question'])]=u['options']
block='// BEGIN v15 distractor overlay\nconst practiceReadingOverrides='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+";\nfunction readingOptions(pack,qi,r){const original=r.options_zh||r.options_vi,choice=practiceReadingOverrides[pack.pack_id+':'+qi];return choice&&choice.length===original.length&&choice[r.answer_index]===original[r.answer_index]?choice:original}\n// END v15 distractor overlay\n"
p=Path('dist/app.js');s=p.read_text();anchor='function contextExercises(pack){'
if '// BEGIN v15 distractor overlay' not in s:s=s.replace(anchor,block+anchor,1)
else:
 a=s.index('// BEGIN v15 distractor overlay');b=s.index('// END v15 distractor overlay\n',a)+len('// END v15 distractor overlay\n');s=s[:a]+block+s[b:]
a="readingOrder((r.options_zh||r.options_vi).length,pack.pack_id,qi,readingNonce).map(i=>btn('readingoption',zh(escapeHTML((r.options_zh||r.options_vi)[i]))";b="readingOrder(readingOptions(pack,qi,r).length,pack.pack_id,qi,readingNonce).map(i=>btn('readingoption',zh(escapeHTML(readingOptions(pack,qi,r)[i]))";assert a in s or b in s;s=s.replace(a,b,1);p.write_text(s)
