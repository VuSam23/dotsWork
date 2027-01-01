"""Rebuild public learning material only. Never copy a learner profile into dist."""
import json, sys, hashlib
from pathlib import Path
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('../../Chinese_Learning_OS_v0.2')
def read(path):return json.loads((root/path).read_text(encoding='utf8'))
words=read('demo/vocab_master.json')
grammar=read('demo/grammar_master.json')
chars=read('demo/hanzi_base.json')
dialogue=read('demo/context_packs/ctx_qc_001.json')
keys=read('legacy_ids.json')
ex={keys[r['id']]:{k:r[k] for k in ['listening','production']} for r in read('baseline/lesson_pack.json')['items']}
for key,listen,vi,prompt,answer in [
 ('v_jiancha_01','我负责检查产品质量。','Tôi phụ trách kiểm tra chất lượng sản phẩm.','Xin hãy kiểm tra lại một lần nữa.','请再检查一次。'),
 ('v_zhengli_01','她正在整理文件。','Cô ấy đang sắp xếp lại tài liệu.','Hãy sắp xếp lại những tài liệu này.','请整理一下这些文件。'),
 ('g_ba_result_01',dialogue['items'][0]['zh'],dialogue['items'][0]['vi'],'Bạn hãy bố trí công việc hôm nay cho ổn thỏa.','请你把今天的工作安排好。')]:
 ex[key]=dict(listening=dict(text_zh=listen,reference_vi=vi),production=dict(prompt_vi=prompt,reference_zh=answer))
assert ex.keys()=={i['id'] for i in words+grammar}
def display(g):return '把…好' if g['id']=='g_ba_result_01' else g['pattern']
texts=[w['hanzi'] for w in words]+[c['zh'] for w in words for c in w['tier2']['collocations']]+[l['zh'] for l in dialogue['items']]+[r['listening']['text_zh'] for r in ex.values()]+[r['production']['reference_zh'] for r in ex.values()]+[c['char'] for c in chars]
audio={s:hashlib.sha256(s.encode()).hexdigest()[:12] for s in texts}
tests=(root/'reports/tests.txt').read_text()
assert 'OK' in tests
warnings=(root/'reports/check.txt').read_text().splitlines()[2:]
data=dict(words=words,grammar=grammar,chars=chars,dialogue=dialogue,ex=ex,audio=audio,warnings=warnings,tests=[x.split(' ')[0] for x in tests.splitlines() if x.startswith('test_')],simulation=read('reports/simulation.json'),hsk=read('demo/sources.json')['token_hsk'])
Path('dist/lesson.js').write_text('const db='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
