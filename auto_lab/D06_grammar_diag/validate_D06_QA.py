#!/usr/bin/env python3
"""Read-only QA overlays. Do not apply to source; verify resulting projection in memory."""
from pathlib import Path
from collections import Counter
import csv, copy, hashlib, json, re, subprocess
from validate_D06_queue import HERE, REPO, BASE, PURE, KNOWN_DEBT, hz, sources
SCHEMA='hanzi-lab-D06-qa-overlay-v1'
PATCH_FIELDS='queue_id ref_id grammar_id source_pattern field before after reference_zh rationale_vi native_reviewer native_reviewed'.split()
REFS={'Q-001':('D06-JIANYU-01','g_hsk4_2025_p393_28','的'),'Q-002':('D06-BURU-03','g_hsk4_2025_p394_01','很')}
PIN='9cda09d'
def sha(b):return hashlib.sha256(b).hexdigest()
def base():
    p=HERE/'D06-grammar-diagnosis.json'; t=HERE/'grammar_diagnosis.tsv'
    for file in (p,t):
        raw=subprocess.check_output(['git','-C',str(REPO),'show',f'{PIN}:{file.relative_to(REPO)}'])
        assert file.read_bytes()==raw, f'original R3 source changed: {file.name}'
    d=json.loads(p.read_text()); rows=d['diagnoses']
    ids=[r['diagnosis_id'] for r in rows]
    assert len(ids)==len(set(ids))==15
    return d,sha(p.read_bytes()),sha(t.read_bytes())
def validate(doc, original, hashes, cards):
    assert set(doc)=={'schema','source_commit','source_json_sha256','source_tsv_sha256','status','patches'}
    assert doc['schema']==SCHEMA and doc['source_commit']==BASE and doc['status']=='AI_draft_only_not_applied'
    assert [doc['source_json_sha256'],doc['source_tsv_sha256']]==hashes
    assert len(doc['patches'])==1
    p=doc['patches'][0]; assert set(p)==set(PATCH_FIELDS)
    assert p['queue_id'] in REFS
    ref,grammar,marker=REFS[p['queue_id']]
    assert p['ref_id']==ref and p['grammar_id']==grammar and p['reference_zh']==marker
    assert p['field']=='wrong_gloss_vi'
    r=original[ref]; assert r['grammar_id']==grammar and r['source_pattern']==p['source_pattern']==cards[grammar]['pattern']
    assert p['before']==r['wrong_gloss_vi']==KNOWN_DEBT[ref] and marker in p['before']
    assert isinstance(p['after'],str) and p['after'].strip() and not hz(p['after']) and p['after']!=p['before']
    assert p['rationale_vi'].strip() and p['native_reviewed'] is False and p['native_reviewer']==''
    assert r['native_reviewed'] is False and r['native_reviewer']==''
    return p
def run():
    cards=sources()[0]; d,a,b=base(); original={r['diagnosis_id']:r for r in d['diagnoses']}
    all_docs=sorted(HERE.glob('D06-QA-Q[0-9][0-9][0-9].json')); assert all_docs
    projected=copy.deepcopy(original); refs=set(); qids=set()
    for file in all_docs:
        doc=json.loads(file.read_text()); p=validate(doc,original,[a,b],cards)
        assert file.stem=='D06-QA-'+p['queue_id'].replace('-','')
        with file.with_suffix('.tsv').open(encoding='utf-8',newline='') as f:
            reader=csv.DictReader(f,delimiter='\t');assert reader.fieldnames==PATCH_FIELDS
            rows=list(reader)
        assert rows==[{**p,'native_reviewed':'false'}]
        assert p['ref_id'] not in refs and p['queue_id'] not in qids;refs.add(p['ref_id']);qids.add(p['queue_id'])
        projected[p['ref_id']][p['field']]=p['after']
        # changes to all other fields forbidden
        assert {k:v for k,v in projected[p['ref_id']].items() if k!=p['field']}=={k:v for k,v in original[p['ref_id']].items() if k!=p['field']}
    assert set(projected)==set(original) and len(projected)==15
    debt={rid:r['wrong_gloss_vi'] for rid,r in projected.items() if hz(r['wrong_gloss_vi'])}
    assert debt=={k:v for k,v in KNOWN_DEBT.items() if k not in refs}
    for r in list(projected.values())+d['rewrites']:
        for key in PURE&set(r):
            assert not hz(r[key]) or (key=='wrong_gloss_vi' and debt.get(r.get('diagnosis_id'))==r[key])
    def alter(path,value):
        return lambda a:a['patches'][0].__setitem__(path,value)
    fixtures=[alter('ref_id','fake'),alter('field','correct_zh'),alter('before','Bản dịch cũ giả'),alter('after','Dịch 的'),alter('grammar_id','fake'),alter('native_reviewed',True),alter('native_reviewer','Người duyệt giả'),alter('source_pattern','Sai'),alter('after',''),lambda a:a['patches'].append(a['patches'][0]),lambda a:a.update(source_json_sha256='0'*64)]
    sample=json.loads(all_docs[0].read_text())
    for f in fixtures:
        bad=copy.deepcopy(sample);f(bad)
        try:validate(bad,original,[a,b],cards)
        except AssertionError:continue
        raise AssertionError('bad fixture accepted')
    print(json.dumps({'base_R3_unchanged':True,'base_legacy_pure_VI_debt':list(KNOWN_DEBT),'effective_remaining_legacy_debt':list(debt),'applied_in_memory_only':sorted(refs),'new_pure_VI_Han':0,'base_active_rows':len(original),'projected_active_rows':len(projected),'unique_patch_refs':len(refs),'TSV_JSON':'PASS exact','negative_fixtures_rejected':len(fixtures),'native_reviewed':False},ensure_ascii=False,indent=2))
if __name__=='__main__':run()
