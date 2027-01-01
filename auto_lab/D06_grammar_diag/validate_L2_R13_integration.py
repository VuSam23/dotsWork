"""Check reviewed data-only L2 R13 import on current main; never write app or profile."""
from pathlib import Path
import csv,copy,collections,hashlib,json,re,subprocess
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]; D5=ROOT/'auto_lab/D05_confusables'
BASE='c7fa6e347d734b9cdacbf6e6a1535175bfe32e60'
PIN='d5cd71cc911fd1cfbdbba7094244552336400679'
def load(p):return json.loads(p.read_text())
def git(*a):return subprocess.check_output(['git','-C',str(ROOT),*a])
def han(s):return ''.join(re.findall(r'[\u3400-\u9fff\U00020000-\U000323af]',s))
def sha(b):return hashlib.sha256(b).hexdigest()
def tsv(p):return list(csv.DictReader(p.open(newline=''),delimiter='\t'))
def stringify(x):return str(x).lower() if isinstance(x,bool) else str(x)
def match_tsv(path,rows):
 assert [{k:stringify(v) for k,v in r.items()} for r in rows]==tsv(path),path
cat=(ROOT/'dist/catalog.js').read_bytes();d03=(ROOT/'auto_lab/D03-grammar-crosswalk.json').read_bytes()
assert cat==git('show',PIN+':dist/catalog.js') and d03==git('show',PIN+':auto_lab/D03-grammar-crosswalk.json')
catalog=json.JSONDecoder().raw_decode(cat.decode().removeprefix('const HS='))[0]
cards={r['id']:r for r in catalog['grammar'] if r['hsk30_level']==4};cross={r['app_id']:r for r in json.loads(d03)['rows']}
counts=collections.Counter(p['target_grammar_id'] for p in catalog['contexts'])
assert len(cards)==len(cross)==94 and len(catalog['contexts'])==77 and sum(not counts[k] for k in cards)==53
# Main assets, D02, L1, baseline may not change.
assert not git('diff','--name-only',BASE,'--','dist','v13','v14','d02','D02_review_results.tsv','D02_audio_queue.json','language_review_D02.md','auto_lab/D02*','auto_lab/learner_sim_100d')
pairs=[];drills=[]
for i in [1,2]:
 path=D5/f'D05-batch-{i:02}.json';assert path.read_bytes()==git('show',BASE+':'+str(path.relative_to(ROOT)))
 x=load(path);pairs+=x['pairs'];drills+=x['drills']
pairmap={r['pair_id']:r for r in pairs};drillmap={r['drill_id']:r for r in drills}
assert len(pairmap)==52 and len(drillmap)==156
wordids={r['id'] for r in catalog['words'] if r['hsk30_level']==4}
assert len({i for r in pairs for i in r['word_ids'].split(';')})==112
assert all(set(p['word_ids'].split(';'))<=wordids and p['native_reviewed'] is False for p in pairs)
d02src={r['word_id']:r['item_id'] for i in range(1,15) for r in load(ROOT/f'auto_lab/D02-batch-{i:02}.json')['rows']}
d02= json.loads((ROOT/'dist/d02-data.js').read_text().removeprefix('window.HanziSituations=').strip().rstrip(';'))
d02sent={han(r[k]) for r in d02 for k in ['question_zh','model_zh']}
assert len(d02src)==657 and len(d02)==656
over=load(D5/'D05-D02-overlap-R13.json');match_tsv(D5/'D05-D02-overlap-R13.tsv',over['rows'])
assert over['native_reviewed'] is False and len(over['rows'])==len({r['pair_id'] for r in over['rows']})==52
for r in over['rows']:
 p=pairmap[r['pair_id']]
 refs=['yes:'+d02src[i] for i in p['word_ids'].split(';') if i in d02src]
 assert r['updated_overlap']==(';'.join(refs) if refs else 'none') and r['old_overlap']==p['overlap_with_d02'] and r['hanzi_group']==p['hanzi_group'] and r['native_reviewed'] is False
patch=load(D5/'D05-review-R13-overlays.json');t=tsv(D5/'D05-review-R13-overlays.tsv')
assert len(patch['patches'])==len(t)==4 and patch['native_reviewed'] is False
def apply_d5(z,src):
 assert z['status']=='FIXED' and z['native_reviewed'] is False and z['native_reviewer']=='' and z['audio_status']=='chờ edge-tts'
 assert z['drill_id']==src['drill_id'] and z['pair_id']==src['pair_id']
 assert z['before'].keys()==z['after'].keys() and all(src[k]==v for k,v in z['before'].items())
 assert not any(k in z['after'] for k in ['drill_id','pair_id','answer_id','answer_zh','options_zh','native_reviewed','audio_status'])
 r={**src,**z['after']}
 assert r['sentence_blank_zh'].count('___')==1 and r['sentence_blank_zh'].replace('___',r['answer_zh'])==r['model_zh'] and not han(r['model_vi'])
 return r
for z,tr in zip(patch['patches'],t):
 assert {**{k:stringify(v) for k,v in z.items() if k not in ['before','after']},'before':json.dumps(z['before'],ensure_ascii=False,sort_keys=True),'after':json.dumps(z['after'],ensure_ascii=False,sort_keys=True)}==tr
 drillmap[z['drill_id']]=apply_d5(z,drillmap[z['drill_id']])
assert len({han(r['model_zh']) for r in drillmap.values()})==156 and not ({han(r['model_zh']) for r in drillmap.values()}&d02sent)
basepath=HERE/'D06-grammar-diagnosis.json';assert basepath.read_bytes()==git('show',BASE+':'+str(basepath.relative_to(ROOT)))
base=load(basepath);oldrows={r['diagnosis_id']:r for r in base['diagnoses']}
qrefs=set()
for p in sorted(HERE.glob('D06-QA-Q*.json')):
 d=load(p);match_tsv(p.with_suffix('.tsv'),d['patches'])
 assert d['native_reviewed'] is False if 'native_reviewed' in d else True
 for z in d['patches']:
  r=oldrows[z['ref_id']];assert z['field']=='wrong_gloss_vi' and z['before']==r['wrong_gloss_vi'] and not han(z['after'])
  assert z['grammar_id']==r['grammar_id'] and z['native_reviewed'] is False and z['native_reviewer']==''
  r['wrong_gloss_vi']=z['after'];qrefs.add(z['ref_id'])
assert qrefs=={'D06-JIANYU-01','D06-BURU-03'}
rows=list(oldrows.values())+base['rewrites'];ids={r.get('diagnosis_id',r.get('rewrite_id')) for r in rows}
existing={han(r['model_zh']) for r in drillmap.values()};seen=existing|{han(r[f]) for r in rows for f in ['wrong_zh','correct_zh','model_zh','valid_alternative_zh'] if r.get(f)}
covered={r['grammar_id'] for r in rows};new=[]
for p in sorted(HERE.glob('D06-queue-G*.json')):
 d=load(p);assert d['native_reviewed'] is False and d['native_reviewer']=='' and d['audio_status']=='chờ edge-tts'
 assert d['catalog_sha256']==sha(cat) and d['D03_sha256']==sha(d03)
 g=d['grammar_id'];assert g in cards and g not in covered and counts[g]==0;covered.add(g)
 assert d['source_pattern']==cards[g]['pattern'] and d['source_formula']==cards[g]['tier2']['formula']
 match_tsv(p.with_name(p.stem+'-diagnoses.tsv'),d['diagnoses']);match_tsv(p.with_name(p.stem+'-rewrites.tsv'),d['rewrites'])
 for r in d['diagnoses']+d['rewrites']:
  k=r.get('diagnosis_id',r.get('rewrite_id'));assert k not in ids;ids.add(k)
  assert r['grammar_id']==g and r['native_reviewed'] is False and r['native_reviewer']=='' and r['audio_status']=='chờ edge-tts'
  for f in ['model_zh','correct_zh','wrong_zh','valid_alternative_zh']:
   if r.get(f):v=han(r[f]);assert v not in seen and v not in d02sent,(k,f);seen.add(v)
  if 'rewrite_id' in r:assert r['grading_policy']=='self_compare_no_machine_autograde'
  new.append(r)
assert len(new)==32 and len(covered)==18 and sum(not counts[k] for k in covered)==17
for r in rows+new:
 for f in ['model_vi','correct_vi','wrong_gloss_vi','intended_meaning_vi','valid_alternative_vi']:
  if r.get(f):assert not han(r[f]),(r.get('diagnosis_id'),f)
assert not any(r['native_reviewed'] for r in rows+new+list(drillmap.values()))
# Rejection of altered schema/target, fake review, and mismatching source.
for mutate in [lambda z:z.update(native_reviewed=True),lambda z:z.update(drill_id='fake'),lambda z:z['before'].update(context_vi='fake'),lambda z:z['after'].update(answer_zh='假')]:
 z=copy.deepcopy(patch['patches'][0]);mutate(z)
 try:apply_d5(z,next(r for r in drills if r['drill_id']==patch['patches'][0]['drill_id']))
 except AssertionError:continue
 raise AssertionError('invalid overlay accepted')
print('PASS R13 integration: 52 D05 groups/156 drills/4 projected QA patches, 657 D02 reference IDs and 52 overlap rows/0 exact D02 sentence dup; 24 new diagnoses +8 rewrites, 2 old pure-VI patches, 17/53 proposals, old source exact, protected diff0, 4 negative fixtures, no native/audio/runtime mutation.')
