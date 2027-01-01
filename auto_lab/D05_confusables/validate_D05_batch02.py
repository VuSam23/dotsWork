#!/usr/bin/env python3
"""Static independent gates for D05 batch02 and cross-batch checks; reads origin/main and optional pinned L1, never writes app."""
from pathlib import Path
from collections import Counter, defaultdict
import copy, csv, json, re, subprocess, unicodedata, hashlib, argparse

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[1]
BASE='d5cd71cc911fd1cfbdbba7094244552336400679'
PAIR_FIELDS='pair_id batch word_ids hanzi_group pinyin_group distinction_vi confusion_type overlap_with_d02 topic_group source_commit native_reviewer native_reviewed'.split()
DRILL_FIELDS='drill_id pair_id context_index context_vi sentence_blank_zh options_zh answer_zh answer_id model_zh model_pinyin model_vi why_others_wrong_vi self_prompt_vi audio_status native_reviewer native_reviewed'.split()
def git(*args):return subprocess.check_output(['git','-C',str(REPO),*args],text=True)
def norm(x):return ''.join(c for c in unicodedata.normalize('NFC',x.lower()) if c.isalpha())
def zh(x):return ''.join(c for c in x if '\u3400'<=c<='\u9fff')
def read_tsv(name,fields):
    with (HERE/name).open(encoding='utf-8',newline='') as f:
        reader=csv.DictReader(f,delimiter='\t')
        assert reader.fieldnames==fields,(name,reader.fieldnames)
        rows=list(reader)
    assert all(set(r)==set(fields) and all(isinstance(x,str) for x in r.values()) for r in rows)
    return rows
def load_main(l1):
    assert git('rev-parse','origin/main').strip()==BASE
    catalog=json.JSONDecoder().raw_decode(git('show','origin/main:dist/catalog.js').removeprefix('const HS='))[0]
    d02={}
    prior=[]
    for n in range(1,4):
        data=json.loads(git('show',f'origin/main:auto_lab/D02-batch-0{n}.json'))['rows']
        prior.extend(data)
        for x in data: d02.setdefault(x['word_id'],[]).append(x['item_id'])
    assert len(prior)==150 and len({x['word_id'] for x in prior})==150
    extra=json.loads((HERE/'D02-overlap-readonly-b04.json').read_text())
    assert extra['source_commit']=='82a14fe2d8ea484bf2a5f4b0057714ed32ab7de7'
    assert extra['source_path']=='auto_lab/D02-batch-04.json'
    assert len(extra['refs'])==50 and len({x['word_id'] for x in extra['refs']})==50
    assert not set(d02).intersection(x['word_id'] for x in extra['refs'])
    if l1 and l1.is_dir():
        # Read pinned commit, not the concurrently changing worktree.
        raw=subprocess.check_output(['git','-C',str(l1),'show',extra['source_commit']+':'+extra['source_path']])
        assert hashlib.sha256(raw).hexdigest()==extra['source_sha256']
        native=json.loads(raw)['rows']
        assert extra['refs']==[{k:x[k] for k in ['word_id','item_id']} for x in native]
        prior.extend(native)
    for x in extra['refs']: d02.setdefault(x['word_id'],[]).append(x['item_id'])
    assert len(d02)==200
    prior_models={zh(x['model_zh']) for x in prior}
    # Also prevent exact copies of the official vocabulary examples.
    prior_models|={zh(x.get('example',{}).get('zh','')) for x in catalog['words']}
    return {x['id']:x for x in catalog['words']},d02,prior_models,len(prior)

def validate(data,words,d02,prior_models):
    assert data['schema']=='hanzi-lab-D05-recovery-v1' and data['source_commit']==BASE
    assert data['batch']==2 and data['native_reviewed'] is False and data['audio_status']=='chờ edge-tts'
    assert data['answer_policy']=='self_compare_best_choice_no_autograde_accept_natural_alternatives'
    p,d=data['pairs'],data['drills']
    assert 20<=len(p)<=30 and len(d)==3*len(p)
    pids=set(); unique_groups=set(); unique_words=set()
    pmap={}
    assert [r['pair_id'] for r in p]==[f'D05-B02-{n:03d}' for n in range(1,len(p)+1)]
    for r in p:
        assert set(r)==set(PAIR_FIELDS)
        assert r['pair_id'] not in pids and r['batch']=='02' and r['source_commit']==BASE
        assert r['native_reviewed'] is False and r['native_reviewer']==''
        ids,hs,ps=(r[k].split(';') for k in ['word_ids','hanzi_group','pinyin_group'])
        assert 2<=len(ids)<=3 and len(set(ids))==len(ids)==len(hs)==len(ps)
        assert frozenset(ids) not in unique_groups and not unique_words.intersection(ids)
        assert all(i in words and words[i]['hsk30_level']==4 and words[i]['hanzi']==h and words[i]['pinyin']==py for i,h,py in zip(ids,hs,ps))
        expected=';'.join('yes:'+ref for i in ids for ref in d02.get(i,[])) or 'none'
        assert r['overlap_with_d02']==expected
        assert r['topic_group'] in {'daily','work','hsk'}
        assert r['confusion_type'] in {'near_meaning','near_form','opposite_form','same_base_pinyin_different_tone','same_pinyin_distinct'}
        assert r['distinction_vi'] and all(h in r['distinction_vi'] for h in hs)
        pids.add(r['pair_id']);unique_groups.add(frozenset(ids));unique_words.update(ids);pmap[r['pair_id']]=r
    seen=set(); models=set(); contexts=defaultdict(list); answers=defaultdict(set)
    for r in d:
        assert set(r)==set(DRILL_FIELDS) and all(r[k] for k in DRILL_FIELDS if k not in ('native_reviewer','self_prompt_vi','native_reviewed'))
        assert r['pair_id'] in pmap and r['drill_id'] not in seen
        assert r['context_index'] in ('1','2','3') and r['drill_id']==f"{r['pair_id']}-C{int(r['context_index']):02d}"
        assert r['native_reviewed'] is False and r['native_reviewer']=='' and r['audio_status']=='chờ edge-tts'
        g=pmap[r['pair_id']];opts=r['options_zh'].split(';');hs=g['hanzi_group'].split(';');ids=g['word_ids'].split(';')
        assert len(opts)==len(hs) and len(set(opts))==len(opts) and set(opts)==set(hs)
        assert r['answer_zh'] in opts and r['answer_id']==ids[hs.index(r['answer_zh'])]
        assert r['sentence_blank_zh'].count('___')==1 and r['model_zh']==r['sentence_blank_zh'].replace('___',r['answer_zh'])
        assert norm(words[r['answer_id']]['pinyin']) in norm(r['model_pinyin']),r['drill_id']
        assert all(x in r['why_others_wrong_vi'] for x in hs if x!=r['answer_zh']),r['drill_id']
        assert zh(r['model_zh']) not in models and zh(r['model_zh']) not in prior_models,r['drill_id']
        assert r['self_prompt_vi'] != '' if r['context_index']=='3' else r['self_prompt_vi']==''
        seen.add(r['drill_id']);models.add(zh(r['model_zh']));contexts[r['pair_id']].append((r['context_index'],r['context_vi']));answers[r['pair_id']].add(r['answer_zh'])
    for pair_id,ctx in contexts.items():
        assert {x[0] for x in ctx}=={'1','2','3'} and len(ctx)==3 and len({x[1] for x in ctx})==3
        assert answers[pair_id]==set(pmap[pair_id]['hanzi_group'].split(';'))
    assert set(contexts)==pids
    return {'groups':len(p),'drills':len(d),'source_word_ids':len(unique_words),'overlap_groups':sum(r['overlap_with_d02']!='none' for r in p),'overlap_words':len(unique_words.intersection(d02)),'topics':dict(Counter(r['topic_group'] for r in p))}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--l1-repo',type=Path,default=None);args=ap.parse_args()
    words,d02,prior_models,sentence_scope=load_main(args.l1_repo)
    old=json.loads((HERE/'D05-batch-01.json').read_text())
    assert old['batch']==1 and len(old['pairs'])==26 and len(old['drills'])==78
    old_ids={i for x in old['pairs'] for i in x['word_ids'].split(';')}
    assert len(old_ids)==57
    prior_models|={zh(x['model_zh']) for x in old['drills']}
    data=json.loads((HERE/'D05-batch-02.json').read_text())
    new_ids={i for x in data['pairs'] for i in x['word_ids'].split(';')}
    assert old_ids.isdisjoint(new_ids)
    assert {x['pair_id'] for x in old['pairs']}.isdisjoint({x['pair_id'] for x in data['pairs']})
    assert {x['drill_id'] for x in old['drills']}.isdisjoint({x['drill_id'] for x in data['drills']})
    for key,name,fields in [('pairs','confusable_pairs_batch02.tsv',PAIR_FIELDS),('drills','recovery_drills_batch02.tsv',DRILL_FIELDS)]:
        rows=read_tsv(name,fields)
        for row in rows:
            assert row['native_reviewed']=='false'
            row['native_reviewed']=False
        assert rows==data[key],name
    result=validate(data,words,d02,prior_models)
    fixtures=[
        ('invalid source ID',lambda a:a['pairs'][0].update(word_ids='fake;v_anshi_01;v_hsk25_1730')),
        ('missing context',lambda a:a['drills'].pop()),
        ('duplicate pair',lambda a:a['pairs'][1].update(hanzi_group=a['pairs'][0]['hanzi_group'],word_ids=a['pairs'][0]['word_ids'])),
        ('fake native review',lambda a:a['drills'][0].update(native_reviewed=True,native_reviewer='fabricated')),
        ('fake overlap',lambda a:a['pairs'][0].update(overlap_with_d02='yes:D02-B01-001')),
        ('wrong answer/model',lambda a:a['drills'][0].update(model_zh='不一致')),
        ('fake audio completion',lambda a:a['drills'][0].update(audio_status='complete')),
    ]
    for name,fn in fixtures:
        bad=copy.deepcopy(data);fn(bad)
        try: validate(bad,words,d02,prior_models)
        except AssertionError: continue
        raise AssertionError('negative fixture unexpectedly passed: '+name)
    print(json.dumps({**result,'TSV_JSON':'PASS (exact)','negative_fixtures':len(fixtures),'D02_sentence_scope':sentence_scope,'cross_batch_ID_overlap':0,'cross_batch_group_overlap':0,'cross_batch_model_overlap':0,'native_reviewed':False,'runtime_tested':False,'audio_status':'chờ edge-tts'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
