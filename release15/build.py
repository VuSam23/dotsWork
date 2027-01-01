"""Generate only eligible learner-facing D02/L2 data from reviewed main snapshots."""
from pathlib import Path
import csv,json,collections,re
root=Path(__file__).resolve().parents[1];dist=root/'dist';a=root/'auto_lab'
def load(p):return json.loads(Path(p).read_text())
def js(name,obj):return 'window.'+name+'='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';\n'
def han(x):return ''.join(re.findall(r'[\u3400-\u9fff]',x))
def all_native_false(x):
 if isinstance(x,dict):
  assert x.get('native_reviewed',False) is False
  for v in x.values():all_native_false(v)
 elif isinstance(x,list):
  for v in x:all_native_false(v)
hold=[]
def put_hold(stream,id,zh,py,vi,why):hold.append(dict(stream=stream,item_id=id,zh=zh,pinyin=py,vi=vi,reason_vi=why,native_reviewed=False))
legacy=load(root/'d02/summary.json')
raw=json.loads((dist/'d02-data.js').read_text().removeprefix('window.HanziSituations=').strip().rstrip(';'))
source={r['item_id']:r for i in range(1,15) for r in load(a/f'D02-batch-{i:02}.json')['rows']}
decisions={r['item_id']:r for i in range(1,15) for r in load(root/f'd02/review-{i:02}.json')}
assert len(source)==len(decisions)==657 and len(raw)==len({r['word_id'] for r in raw})==656
assert {r['item_id'] for r in raw}=={k for k,r in decisions.items() if r['status'] in ('PASS','FIXED')}
for x in decisions.values():
 if x['status'] in ('HOLD','REJECT'):
  r=source[x['item_id']];put_hold('D02',r['item_id'],r['model_zh'],r['model_pinyin'],r['model_vi'],x['reason'])
active=[]
for r in raw:
 assert r['native_reviewed'] is False and r['ai_reviewed'] and r['status'] in ('PASS','FIXED')
 if r['qa_indirect']:
  put_hold('D02',r['item_id'],r['model_zh'],r['model_pinyin'],r['model_vi'],'Câu đáp gián tiếp: chờ xác nhận mức phù hợp/sắc thái theo câu hỏi.')
 else:active.append(r)
# Entire original D02 data file (including audio mapping) and MP3 remain byte-identical.
# Only eligible subset is loaded by the new index. Keep opaque legacy vocabulary IDs
# to validate existing backups without exposing any archived sentences in study routes.
(dist/'d02-active.js').write_text(js('HanziSituations',active)+js('HanziD02DraftIds',[r['word_id'] for r in raw]))
assert len(active)==641
d5=a/'D05_confusables';d6=a/'D06_grammar_diag'
patches={x['drill_id']:x for x in load(d5/'D05-review-R13-overlays.json')['patches']}
blocks={
'D05-B01-015-C01':'减少劳动负担 cũng có thể đúng; câu chọn một đáp án chưa đủ phân biệt với 减轻.',
'D05-B02-015-C03':'责任 cũng có thể chỉ trách nhiệm hoàn thành báo cáo trong tuần; cần bối cảnh loại trừ.',
'D05-B02-018-C02':'有什么目标 và 有什么目的 đều có thể đúng trong câu hỏi thiếu bối cảnh.'
}
pairs=[];all_drills=[];used=set();selfprompts={}
for i in (1,2):
 src=load(d5/f'D05-batch-{i:02}.json');all_native_false(src)
 for p in src['pairs']:
  pairs.append({k:p[k] for k in ('pair_id','hanzi_group','pinyin_group','distinction_vi','topic_group','native_reviewed')})
 for r in src['drills']:
  if r['self_prompt_vi']:selfprompts[r['pair_id']]=r['self_prompt_vi']
  if r['drill_id'] in patches:
   q=patches[r['drill_id']];assert q['native_reviewed'] is False and all(r[k]==v for k,v in q['before'].items())
   r={**r,**q['after']};used.add(q['drill_id'])
  if r['drill_id'] in blocks:
   put_hold('D05',r['drill_id'],r['model_zh'],r['model_pinyin'],r['model_vi'],blocks[r['drill_id']]);continue
  assert r['model_zh']==r['sentence_blank_zh'].replace('___',r['answer_zh']) and r['answer_zh'] in r['options_zh'].split(';') and r['native_reviewed'] is False
  assert not han(r['model_vi'])
  all_drills.append({k:r[k] for k in ('drill_id','pair_id','context_vi','sentence_blank_zh','options_zh','answer_zh','model_zh','model_pinyin','model_vi','why_others_wrong_vi','self_prompt_vi','native_reviewed')})
assert len(used)==4 and len(pairs)==52 and len(all_drills)==153
for p in pairs:
 p['drills']=[r for r in all_drills if r['pair_id']==p['pair_id']]
 assert p['drills'];p['self_prompt_vi']=selfprompts[p['pair_id']]
 # The whole group's practice (including self prompt carried by a held drill) remains optional.
base=load(d6/'D06-grammar-diagnosis.json');all_native_false(base)
qpatch={}
for f in d6.glob('D06-QA-Q*.json'):
 for z in load(f)['patches']:
  assert z['field']=='wrong_gloss_vi';qpatch[z['ref_id']]=z
baseDiag=[]
for r in base['diagnoses']:
 if r['diagnosis_id'] in qpatch:
  z=qpatch[r['diagnosis_id']];assert r['wrong_gloss_vi']==z['before'];r={**r,'wrong_gloss_vi':z['after']}
 baseDiag.append(r)
diag_fields='diagnosis_id context_vi intended_meaning_vi wrong_zh error_type wrong_gloss_vi correct_zh correct_pinyin correct_vi explanation_vi valid_alternative_zh valid_alternative_vi native_reviewed'.split()
rw_fields='rewrite_id prompt_vi model_zh model_pinyin model_vi valid_alternative_zh valid_alternative_vi permissive_rubric_vi native_reviewed'.split()
groups=[]
for g in base['groups']:
 gid=g['group_id'];groups.append({'id':gid,'label':g['name_vi'],'diagnoses':[{k:r[k] for k in diag_fields} for r in baseDiag if r['group_id']==gid],'rewrites':[{k:r[k] for k in rw_fields} for r in base['rewrites'] if r['group_id']==gid],'native_reviewed':False})
for f in sorted(d6.glob('D06-queue-G*.json')):
 x=load(f);all_native_false(x);assert x['status']=='AI_draft_only_not_applied'
 groups.append({'id':x['queue_id'],'label':x['source_pattern'],'diagnoses':[{k:r[k] for k in diag_fields} for r in x['diagnoses']],'rewrites':[{k:r[k] for k in rw_fields} for r in x['rewrites']],'native_reviewed':False})
assert len(groups)==13 and sum(len(g['diagnoses']) for g in groups)==39 and sum(len(g['rewrites']) for g in groups)==13
assert all(not han(r[k]) for g in groups for r in g['diagnoses'] for k in ('wrong_gloss_vi','intended_meaning_vi','correct_vi','valid_alternative_vi'))
assert all(not han(r[k]) for g in groups for r in g['rewrites'] for k in ('model_vi','valid_alternative_vi'))
payload={'schema':'hanzi-lab-l2-public-v15','native_reviewed':False,'pairs':pairs,'grammar':groups}
all_native_false(payload)
(dist/'l2-data.js').write_text(js('HanziL2Data',payload))
hold.sort(key=lambda r:(r['stream'],r['item_id']))
with (root/'hold_for_native_review.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,list(hold[0]),delimiter='\t',lineterminator='\n');w.writeheader()
 for v in hold:w.writerow({**v,'native_reviewed':'false'})
summary={'D02_source':657,'D02_legacy_audio_items':656,'D02_active':len(active),'D02_audio_preserved':1312,'D05_groups':len(pairs),'D05_active_drills':len(all_drills),'D06_groups':len(groups),'D06_diagnoses':39,'D06_rewrites':13,'hold':dict(collections.Counter(r['stream'] for r in hold))}
(root/'release15/summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(summary)
