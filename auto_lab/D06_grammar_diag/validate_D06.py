#!/usr/bin/env python3
"""Read-only D06 structural checks; validates pinned catalog/D03, not human fluency."""
from pathlib import Path
from collections import Counter
import copy,csv,json,hashlib,subprocess

HERE=Path(__file__).resolve().parent; REPO=HERE.parents[1]
BASE='d5cd71cc911fd1cfbdbba7094244552336400679'
EXPECTED={
'BA':(['g_hsk4_2025_p393_23','g_hsk4_2025_p393_24','g_hsk4_2025_p393_25','g_hsk4_2025_p393_26'],[],['g_ba_result_01']),
'BEI':([],['g_hsk4_2025_p393_27'],['g_hsk4_2025_p392_15']),
'JIANYU':(['g_hsk4_2025_p393_28','g_hsk4_2025_p393_29','g_hsk4_2025_p393_30'],[],[]),
'BURU':(['g_hsk4_2025_p394_01'],[],[]),
'DOUBLE_NEG':(['g_hsk4_2025_p394_03'],[],[])}
DIAG_FIELDS='diagnosis_id group_id group_zh grammar_id source_scope hsk30_level source_pattern d03_lookup_ids official_detail context_target_count focus_gap context_vi intended_meaning_vi wrong_zh error_type wrong_gloss_vi correct_zh correct_pinyin correct_vi explanation_vi valid_alternative_zh valid_alternative_vi alternative_relation authorship audio_status native_reviewer native_reviewed'.split()
REWRITE_FIELDS='rewrite_id group_id group_zh grammar_id source_scope hsk30_level source_pattern d03_lookup_ids official_detail context_target_count focus_gap prompt_vi model_zh model_pinyin model_vi valid_alternative_zh valid_alternative_vi permissive_rubric_vi grading_policy authorship audio_status native_reviewer native_reviewed'.split()
FOCUS_FIELDS='grammar_id hsk30_level source_pattern d03_lookup_ids official_detail context_target_count focus_gap D06_group D06_relation native_reviewer native_reviewed'.split()
def git(*a):return subprocess.check_output(['git','-C',str(REPO),*a])
def zh(s):return ''.join(c for c in s if '\u3400'<=c<='\u9fff')
def load_sources():
 assert git('rev-parse','origin/main').decode().strip()==BASE
 rawcat=git('show','origin/main:dist/catalog.js');raw03=git('show','origin/main:auto_lab/D03-grammar-crosswalk.json')
 cat=json.JSONDecoder().raw_decode(rawcat.decode().removeprefix('const HS='))[0]
 d03=json.loads(raw03)
 allcards={x['id']:x for x in cat['grammar']};cards={k:v for k,v in allcards.items() if v['hsk30_level']==4}
 cross={r['app_id']:r for r in d03['rows']};n=Counter(x['target_grammar_id'] for x in cat['contexts'])
 assert len(cards)==94 and len(cross)==94 and set(cards)==set(cross) and len(cat['contexts'])==77
 assert sum(n[g]>0 for g in cards)==41 and sum(n[g]==0 for g in cards)==53
 assert d03['stats']['hsk4_cards_targeted_in_contexts']==41 and d03['stats']['hsk4_cards_not_targeted_in_contexts']==53
 assert all(cross[g]['context_target_count']==n[g] and cross[g]['official_lookup_text_verified'] is True for g in cards)
 assert sum(len(x['lookup_ids']) for x in cross.values())==95
 assert allcards['g_ba_result_01']['hsk30_level']==3 and n['g_ba_result_01']==2
 assert '被' not in cards['g_hsk4_2025_p393_27']['pattern'] and cross['g_hsk4_2025_p393_27']['lookup_categories'][0]['detail']=='被动句2'
 assert not any(x['pattern'].startswith('被') for x in cards.values())
 existing={zh(x.get('example',{}).get('zh','')) for x in cat['words']}
 for x in allcards.values():
  contrast=x.get('tier2',{}).get('contrast_pair',{})
  existing.update(zh(contrast.get(key,'')) for key in ['wrong_zh','right_zh'])
 for b in (1,2):
  d=json.loads((REPO/'auto_lab/D05_confusables'/f'D05-batch-{b:02d}.json').read_text())
  existing.update(zh(r['model_zh']) for r in d['drills'])
 return allcards,cards,cross,n,existing,hashlib.sha256(rawcat).hexdigest(),hashlib.sha256(raw03).hexdigest()
def read_tsv(filename,fields):
 with (HERE/filename).open(encoding='utf-8',newline='') as f:
  reader=csv.DictReader(f,delimiter='\t');assert reader.fieldnames==fields,(filename,reader.fieldnames)
  out=list(reader)
 for r in out:
  assert set(r)==set(fields) and all(isinstance(x,str) for x in r.values())
  assert r['native_reviewed']=='false' and r['focus_gap'] in ('true','false') and r['native_reviewer']==''
  r['native_reviewed']=False;r['focus_gap']=r['focus_gap']=='true'
  r['hsk30_level']=int(r['hsk30_level']);r['context_target_count']=int(r['context_target_count'])
 return out
def validate(data,sources):
 allcards,cards,cross,n,existing,catsha,d03sha=sources
 assert data['schema']=='hanzi-lab-D06-grammar-diag-v1' and data['source_commit']==BASE
 assert data['sources']['catalog_sha256']==catsha and data['sources']['D03_sha256']==d03sha
 assert data['native_reviewed'] is False and data['native_reviewer']=='' and data['status']=='AI_draft_only_not_applied' and data['audio_status']=='chờ edge-tts'
 groups=data['groups'];dg=data['diagnoses'];rw=data['rewrites'];focus=data['focus_crosswalk']
 assert [x['group_id'] for x in groups]==list(EXPECTED) and len(dg)==15 and len(rw)==5 and len(focus)==94
 gm={x['group_id']:x for x in groups};assigned={}
 for x in groups:
  gid=x['group_id'];assert x['native_reviewed'] is False and x['native_reviewer']==''
  assert (x['direct_HSK4_ids'],x['bridge_HSK4_ids'],x['other_source_ids'])==EXPECTED[gid]
  assert x['source_note_vi'] and x['group_zh'] and x['name_vi']
  for card in x['direct_HSK4_ids']+x['bridge_HSK4_ids']:
   assert card in cards and card not in assigned
   assigned[card]=gid
  assert all(card in allcards and card not in assigned for card in x['other_source_ids'])
 assert len(assigned)==10 and sum(n[c]==0 for c in assigned)==9
 def source_match(r):
  card=r['grammar_id'];assert card in cards and r['hsk30_level']==4
  assert r['source_pattern']==cards[card]['pattern'] and r['d03_lookup_ids']==';'.join(map(str,cross[card]['lookup_ids']))
  assert r['official_detail']==';'.join(x['detail'] for x in cross[card]['lookup_categories'])
  assert r['context_target_count']==n[card] and r['focus_gap'] is (n[card]==0)
  assert r['native_reviewed'] is False and r['native_reviewer']==''
 asserted=[]
 for row in focus:
  assert set(row)==set(FOCUS_FIELDS);source_match(row)
  card=row['grammar_id'];assert card not in asserted;asserted.append(card)
  assert row['D06_group']==assigned.get(card,'')
  expected='bridge_passive_rang_literal_bei' if card in gm['BEI']['bridge_HSK4_ids'] else 'direct_HSK4_proposal' if card in assigned else 'not_in_D06'
  assert row['D06_relation']==expected
 assert set(asserted)==set(cards) and sum(row['focus_gap'] for row in focus)==53
 dgids=set();rids=set();models=set();wrongs=set();covered=set();acc=Counter();gr=Counter()
 for kind,rows,fields in [('diag',dg,DIAG_FIELDS),('rewrite',rw,REWRITE_FIELDS)]:
  for r in rows:
   assert set(r)==set(fields) and all(r[k]!='' for k in fields if k!='native_reviewer')
   source_match(r);gid=r['group_id'];card=r['grammar_id'];g=gm[gid];assert assigned[card]==gid and r['group_zh']==g['group_zh']
   scope=r['source_scope'];correct=r['correct_zh'] if kind=='diag' else r['model_zh']
   if scope=='bridge_literal_bei':
    assert kind=='diag' and gid=='BEI' and card in g['bridge_HSK4_ids'] and '被' in correct
   elif scope=='direct_passive_rang':
    assert gid=='BEI' and card in g['bridge_HSK4_ids'] and '让' in correct
   else:assert scope=='direct_HSK4' and card in g['direct_HSK4_ids']
   assert r['authorship']=='AI_draft_no_empirical_frequency_claim' and r['audio_status']=='chờ edge-tts'
   assert zh(correct) and zh(correct) not in models and zh(correct) not in existing and zh(correct)!=zh(r['valid_alternative_zh'])
   models.add(zh(correct));covered.add(card)
   ph=r['correct_pinyin'] if kind=='diag' else r['model_pinyin']
   assert any(c.isalpha() for c in ph) and not zh(ph)
   assert r['valid_alternative_vi'] and r['valid_alternative_zh'] and zh(r['valid_alternative_zh'])
   if kind=='diag':
    acc[gid]+=1;assert r['diagnosis_id']==f'D06-{gid}-{acc[gid]:02d}' and r['diagnosis_id'] not in dgids;dgids.add(r['diagnosis_id'])
    assert zh(r['wrong_zh'])!=zh(correct) and zh(r['wrong_zh'])!=zh(r['valid_alternative_zh']) and zh(r['wrong_zh']) not in wrongs and zh(r['wrong_zh']) not in existing
    wrongs.add(zh(r['wrong_zh']))
    assert r['error_type'] in {'form_order','form_marker','form_modifier','role_order','meaning_reversal'}
    if r['error_type']=='meaning_reversal':assert 'ngược' in r['wrong_gloss_vi'] or r['wrong_gloss_vi']!=r['intended_meaning_vi']
    assert r['alternative_relation'] in {'equivalent_different_pattern','equivalent_same_pattern','equivalent_other_passive_marker','equivalent_optional_agent'}
   else:
    gr[gid]+=1;assert r['rewrite_id']==f'D06-{gid}-R01' and r['rewrite_id'] not in rids;rids.add(r['rewrite_id'])
    assert r['grading_policy']=='self_compare_no_machine_autograde' and len(r['permissive_rubric_vi'])>=60
 assert acc==Counter({g:3 for g in gm}) and gr==Counter({g:1 for g in gm})
 assert len(covered)==10 and covered==set(assigned) and models.isdisjoint(wrongs)
 assert sum(r['source_scope']=='bridge_literal_bei' for r in dg)==2 and sum(r['source_scope']=='direct_passive_rang' for r in dg+rw)==2
 expected_stats={'groups':5,'diagnoses':15,'rewrites':5,'hsk4_cards':94,'context_packs':77,'direct_focus_cards':41,'missing_direct_focus_cards':53,'D06_mapped_HSK4_cards':10,'D06_mapped_missing_focus':9,'D06_mapped_existing_focus':1,'D06_untouched_catalog':True}
 assert data['stats']==expected_stats
 return dict(expected_stats,meaning_reversal_diagnostics=sum(r['error_type']=='meaning_reversal' for r in dg),literal_bei_bridge_diagnostics=2,passive_rang_direct_examples=2)
def main():
 sources=load_sources();data=json.loads((HERE/'D06-grammar-diagnosis.json').read_text())
 for key,file,fields in [('diagnoses','grammar_diagnosis.tsv',DIAG_FIELDS),('rewrites','grammar_rewrites.tsv',REWRITE_FIELDS),('focus_crosswalk','D06_focus_crosswalk.tsv',FOCUS_FIELDS)]:
  assert read_tsv(file,fields)==data[key],f'TSV/JSON mismatch {key}'
 result=validate(data,sources)
 fixtures=[
 ('invalid ID',lambda a:a['diagnoses'][0].update(grammar_id='fake')),
 ('HSK3 masquerade',lambda a:a['diagnoses'][0].update(grammar_id='g_ba_result_01')),
 ('wrong focus count',lambda a:a['focus_crosswalk'][0].update(context_target_count=99)),
 ('mislabel 被 bridge',lambda a:a['diagnoses'][3].update(source_scope='direct_HSK4')),
 ('fake native review',lambda a:a['diagnoses'][0].update(native_reviewed=True,native_reviewer='fabricated')),
 ('missing rewrite',lambda a:a['rewrites'].pop()),
 ('missing diagnosis',lambda a:a['diagnoses'].pop()),
 ('duplicate diagnosis',lambda a:a['diagnoses'][1].update(diagnosis_id=a['diagnoses'][0]['diagnosis_id'])),
 ('missing alternative',lambda a:a['diagnoses'][0].update(valid_alternative_zh='')),
 ('wrong equals correct',lambda a:a['diagnoses'][0].update(wrong_zh=a['diagnoses'][0]['correct_zh'])),
 ('misleading grading policy',lambda a:a['rewrites'][0].update(grading_policy='strict_exact_string')),
 ('fake audio',lambda a:a['rewrites'][0].update(audio_status='complete')),
 ('wrong projection',lambda a:a['focus_crosswalk'][0].update(D06_group='BA')),
 ]
 for name,fn in fixtures:
  bad=copy.deepcopy(data);fn(bad)
  try:validate(bad,sources)
  except AssertionError:continue
  raise AssertionError('negative fixture unexpectedly passed: '+name)
 print(json.dumps({**result,'TSV_JSON':'PASS (exact)','negative_fixtures_rejected':len(fixtures),'source_D03_catalog_focus_counts':'PASS 94/94','native_reviewed':False,'runtime_tested':False,'audio_status':'chờ edge-tts'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
