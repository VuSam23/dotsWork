#!/usr/bin/env python3
"""Overlay gate. Reads pinned main catalog/D03 and baseline D05/D06, never writes."""
from pathlib import Path
from collections import Counter
import csv,copy,hashlib,json,re,subprocess
HERE=Path(__file__).resolve().parent; REPO=HERE.parents[1]
BASE='d5cd71cc911fd1cfbdbba7094244552336400679'
HAN=r'[\u3400-\u9fff\U00020000-\U000323af]'
PURE={'model_vi','correct_vi','intended_meaning_vi','valid_alternative_vi','wrong_gloss_vi'}
KNOWN_DEBT={
'D06-JIANYU-01':'Trật tự sai trong mẫu kiêm ngữ; thiếu 的 nếu muốn làm định ngữ.',
'D06-BURU-03':'Cách phối hợp 很 trong mẫu so sánh này không tự nhiên.'}
DIAG='diagnosis_id group_id group_zh grammar_id source_scope hsk30_level source_pattern d03_lookup_ids official_detail context_target_count focus_gap context_vi intended_meaning_vi wrong_zh error_type wrong_gloss_vi correct_zh correct_pinyin correct_vi explanation_vi valid_alternative_zh valid_alternative_vi alternative_relation authorship audio_status native_reviewer native_reviewed'.split()
RW='rewrite_id group_id group_zh grammar_id source_scope hsk30_level source_pattern d03_lookup_ids official_detail context_target_count focus_gap prompt_vi model_zh model_pinyin model_vi valid_alternative_zh valid_alternative_vi permissive_rubric_vi grading_policy authorship audio_status native_reviewer native_reviewed'.split()
def git(*a):return subprocess.check_output(['git','-C',str(REPO),*a])
def hz(s):return ''.join(re.findall(HAN,s))
def sources():
 assert git('rev-parse','origin/main').decode().strip()==BASE
 catraw=git('show','origin/main:dist/catalog.js');d03raw=git('show','origin/main:auto_lab/D03-grammar-crosswalk.json')
 c=json.JSONDecoder().raw_decode(catraw.decode().removeprefix('const HS='))[0]
 d03=json.loads(d03raw);cards={x['id']:x for x in c['grammar'] if x['hsk30_level']==4}
 cross={x['app_id']:x for x in d03['rows']};counts=Counter(x['target_grammar_id'] for x in c['contexts'])
 assert len(cards)==94 and len(cross)==94 and set(cards)==set(cross) and len(c['contexts'])==77
 assert sum(counts[k]==0 for k in cards)==53 and all(counts[k]==cross[k]['context_target_count'] for k in cards)
 existing=set();ids=set();covered=set();debt={}
 def baseline_row(row):
  for k,v in row.items():
   if k in PURE and isinstance(v,str) and hz(v):
    assert k=='wrong_gloss_vi' and KNOWN_DEBT.get(row.get('diagnosis_id'))==v
    debt[row['diagnosis_id']]=v
  for k in ('model_zh','correct_zh','wrong_zh','valid_alternative_zh'):
   if row.get(k):existing.add(hz(row[k]))
  for k in ('pair_id','drill_id','diagnosis_id','rewrite_id'):
   if row.get(k) and k!='pair_id':ids.add(row[k])
 orig=json.loads((HERE/'D06-grammar-diagnosis.json').read_text())
 covered={x['grammar_id'] for x in orig['diagnoses']+orig['rewrites']}
 for r in orig['diagnoses']+orig['rewrites']:baseline_row(r)
 for b in (1,2):
  d=json.loads((REPO/'auto_lab/D05_confusables'/f'D05-batch-{b:02d}.json').read_text())
  for r in d['drills']:baseline_row(r)
 assert debt==KNOWN_DEBT
 for w in c['words']:
  if w.get('example',{}).get('zh'):existing.add(hz(w['example']['zh']))
 for g in c['grammar']:
  pair=g.get('tier2',{}).get('contrast_pair',{})
  for k in ('wrong_zh','right_zh'):
   if pair.get(k):existing.add(hz(pair[k]))
 return cards,cross,counts,existing,ids,covered,debt,hashlib.sha256(catraw).hexdigest(),hashlib.sha256(d03raw).hexdigest()
def tsv(path,fields):
 with path.open(encoding='utf-8',newline='') as f:
  r=csv.DictReader(f,delimiter='\t');assert r.fieldnames==fields
  rows=list(r)
 for r in rows:
  assert set(r)==set(fields) and all(isinstance(x,str) for x in r.values())
  assert r['native_reviewed']=='false' and r['focus_gap']=='true' and r['native_reviewer']==''
  r['native_reviewed']=False;r['focus_gap']=True
  r['context_target_count']=int(r['context_target_count']);r['hsk30_level']=int(r['hsk30_level'])
 return rows
def validate(data,S):
 cards,cross,counts,existing,ids,covered,debt,catsha,crosssha=S
 assert data['schema']=='hanzi-lab-D06-queue-overlay-v1' and data['source_commit']==BASE
 assert data['catalog_sha256']==catsha and data['D03_sha256']==crosssha
 qid=data['queue_id'];assert re.fullmatch(r'G-\d{3}',qid)
 assert data['native_reviewed'] is False and data['native_reviewer']=='' and data['audio_status']=='chờ edge-tts' and data['status']=='AI_draft_only_not_applied'
 card=data['grammar_id'];assert card in cards and card not in covered and counts[card]==0
 c=cards[card];ref=cross[card]
 assert data['source_scope']=='direct_HSK4' and data['source_pattern']==c['pattern'] and data['source_formula']==c['tier2']['formula']
 assert 2<=len(data['diagnoses'])<=3 and len(data['rewrites'])==1
 seen_ids=set();seen_sentences=set();baseid=qid.replace('-','');diagnosis_count=0
 for r in data['diagnoses']+data['rewrites']:
  diag='diagnosis_id' in r;fields=DIAG if diag else RW
  assert set(r)==set(fields) and all(r[k]!='' for k in fields if k!='native_reviewer')
  assert r['group_id']==qid and r['group_zh']==c['pattern'] and r['grammar_id']==card and r['source_scope']=='direct_HSK4'
  assert r['source_pattern']==c['pattern'] and r['d03_lookup_ids']==';'.join(map(str,ref['lookup_ids'])) and r['official_detail']==';'.join(t['detail'] for t in ref['lookup_categories'])
  assert r['hsk30_level']==4 and r['context_target_count']==0 and r['focus_gap'] is True
  assert r['native_reviewed'] is False and r['native_reviewer']=='' and r['audio_status']=='chờ edge-tts' and r['authorship']=='AI_draft_no_empirical_frequency_claim'
  for k in PURE&set(r):assert not hz(r[k]),f'{qid} {k}: Han in pure VI'
  if diag:
   diagnosis_count+=1;assert r['diagnosis_id']==f'D06-{baseid}-D{diagnosis_count:02d}'
   rid=r['diagnosis_id'];assert r['error_type'] in {'form_marker','form_order','form_modifier','role_order','meaning_reversal','meaning_scope','collocation'}
   # 1–2 sentences maximum; punctuation inside Chinese examples absent or only at end.
   sentences=[x.strip() for x in re.split(r'[.!?。！？]+',r['explanation_vi']) if x.strip()]
   assert 1<=len(sentences)<=2
   if r['error_type'].startswith('meaning_'): assert r['wrong_gloss_vi']!=r['intended_meaning_vi']
   assert r['alternative_relation'] in {'equivalent_different_pattern','equivalent_same_pattern','equivalent_other_passive_marker','equivalent_optional_agent'}
   py=r['correct_pinyin'];zhkeys=['wrong_zh','correct_zh','valid_alternative_zh']
  else:
   rid=r['rewrite_id'];assert rid==f'D06-{baseid}-R01'
   assert r['grading_policy']=='self_compare_no_machine_autograde' and len(r['permissive_rubric_vi'])>=60
   py=r['model_pinyin'];zhkeys=['model_zh','valid_alternative_zh']
  assert rid not in ids and rid not in seen_ids;seen_ids.add(rid)
  assert any(c.isalpha() for c in py) and not hz(py)
  for key in zhkeys:
   normalized=hz(r[key]);assert normalized and normalized not in seen_sentences and normalized not in existing,(qid,key,normalized)
   seen_sentences.add(normalized)
 return set(seen_ids),set(seen_sentences)
def main():
 S=sources();files=sorted(HERE.glob('D06-queue-G[0-9][0-9][0-9].json'))
 assert files
 seen=set();cards_seen=set();qids=set();sents=set();diags=rewrites=0;data_for_fixture=None
 for p in files:
  d=json.loads(p.read_text());assert p.stem==('D06-queue-'+d['queue_id'].replace('-',''))
  assert tsv(p.with_name(p.stem+'-diagnoses.tsv'),DIAG)==d['diagnoses']
  assert tsv(p.with_name(p.stem+'-rewrites.tsv'),RW)==d['rewrites']
  ids,ss=validate(d,S)
  assert not seen.intersection(ids) and not sents.intersection(ss) and d['grammar_id'] not in cards_seen and d['queue_id'] not in qids
  seen.update(ids);sents.update(ss);cards_seen.add(d['grammar_id']);qids.add(d['queue_id'])
  diags+=len(d['diagnoses']);rewrites+=len(d['rewrites']);data_for_fixture=d
 d=data_for_fixture
 bad=[
 ('fake ID',lambda a:a.update(grammar_id='fake')),
 ('fake focus',lambda a:a['diagnoses'][0].update(context_target_count=1)),
 ('Han in pure VI',lambda a:a['diagnoses'][0].update(correct_vi='Bản dịch 敢')),
 ('overlong explanation',lambda a:a['diagnoses'][0].update(explanation_vi='Một câu. Hai câu. Ba câu.')),
 ('duplicate sentence',lambda a:a['diagnoses'][1].update(correct_zh=a['diagnoses'][0]['correct_zh'])),
 ('duplicate ID',lambda a:a['diagnoses'][1].update(diagnosis_id=a['diagnoses'][0]['diagnosis_id'])),
 ('missing rewrite',lambda a:a['rewrites'].pop()),
 ('fake native',lambda a:a['diagnoses'][0].update(native_reviewed=True)),
 ('fake audio',lambda a:a['rewrites'][0].update(audio_status='complete')),
 ('autograde',lambda a:a['rewrites'][0].update(grading_policy='strict_exact')),
 ('duplicate baseline ID',lambda a:a.update(grammar_id='g_hsk4_2025_p393_23')),
 ('wrong alternative equals correction',lambda a:a['diagnoses'][0].update(valid_alternative_zh=a['diagnoses'][0]['correct_zh'])),
 ]
 for name,fn in bad:
  b=copy.deepcopy(d);fn(b)
  try:validate(b,S)
  except AssertionError:continue
  raise AssertionError('fixture unexpectedly passed: '+name)
 print(json.dumps({'queue_cards':len(cards_seen),'diagnoses':diags,'rewrites':rewrites,'D06_prior_missing_covered':9,'D06_proposal_missing_covered':9+len(cards_seen),'D06_runtime_missing_unchanged':53,'TSV_JSON':'PASS exact','new_pure_VI_Han':0,'legacy_wrong_gloss_debt':list(S[6]),'negative_fixtures_rejected':len(bad),'native_reviewed':False,'runtime_tested':False,'audio_status':'chờ edge-tts'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
