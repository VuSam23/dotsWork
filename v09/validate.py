"""Truthful integrity and audit counts for HSK4 v0.9."""
import json, collections, hashlib, re
from pathlib import Path
from jsonschema import validate
P=Path(__file__).resolve().parent;D=P.parent/'dist/hsk'
def get(p):return json.loads(p.read_text())
words=get(D/'vocab_master.json');core={w['id']:w for w in words if w['hsk30_level']==4}
allids={w['id'] for w in words};hanzi={w['id']:w for w in get(D/'hanzi_base.json')}
assert len(words)==len(allids)==2000 and len(core)==1000 and len(hanzi)==1096
assert all(''.join(hanzi[c]['char'] for c in w['hanzi_ids'])==w['hanzi'] for w in words)
p5=get(P.parent/'v05/vocab_patch.json');remain=get(P/'vocab_remaining.json');hv=get(P/'han_viet_review.json');blind=get(P/'blind_audit.json');bz=get(P/'blind_zh.json');meta=get(P/'word_metadata.json');tone_raw=get(P/'tone_data.json');tone=tone_raw['entries'];grammar=get(D/'grammar_master.json');gex=get(P/'grammar_ex.json');ga=get(P/'grammar_audit.json')
assert set(p5)|set(remain)==set(core) and not set(p5)&set(remain) and len(remain)==543 and len(p5)==457
assert all(v['meaning_vi'] and v['meaning_vi_original']==core[id]['meaning_vi'] and v['ai_reviewed'] and v['native_reviewed'] is False for id,v in remain.items())
assert len(hv)==58 and all(k in core and len(v['sources'])<=2 and v['native_reviewed'] is False for k,v in hv.items())
assert all(v.get('han_viet') is None for v in hv.values() if v['needs_review'])
assert set(blind)==set(bz)==set(meta)==set(tone)==set(core)
digest=hashlib.sha256((P/'blind_zh.json').read_bytes()).hexdigest()
assert digest==(P/'blind_zh.sha256').read_text().split()[0]
assert all(x['ai_reviewed'] and x['native_verified'] is False and x['status'] in ['semantic_match','needs_review'] for x in blind.values())
assert all(x['native_reviewed'] is False and x['is_separable'] in [True,False,None] and x['register'] in ['spoken','written','workplace','neutral',None] for x in meta.values())
assert all(x['native_verified'] is False and x['sandhi_surface_verified'] is False for x in tone.values())
assert len(grammar)==len({g['id'] for g in grammar})==97 and set(gex)=={g['id'] for g in grammar}
validate(grammar,get(P.parent/'v03/schemas/grammar_master.schema.json'))
g4=[g for g in grammar if g['hsk30_level']==4]; gids={g['id'] for g in grammar};assert len(g4)==94
for g in g4:
 c=g['tier2']['contrast_pair'];e=gex[g['id']]
 assert len({c['wrong_zh'],c['right_zh'],e['listening']['text_zh'],e['production']['reference_zh']})==4
 assert g['audit']['fields']['native_review']['verified'] is False
assert ga['total']==94
packs=get(P/'context_packs.json')
assert len(packs)==len({x['pack_id'] for x in packs})==12
coverage=[]; exposed=set()
for p in packs:
 assert 6<=len(p['items'])<=10
 total=matched=0
 for l in p['items']:
  assert ''.join(t['t'] for t in l['tokens'])==l['zh']
  assert l['vi'] and l['phonetic_notes'] and l['sct2_trap_hint']
  assert all(i in gids for i in l['grammar_ids'])
  for t in l['tokens']:
   if not re.search(r'[\u3400-\u9fff]',t['t']):continue
   total+=1
   v=t.get('v_id')
   if v is not None:
    assert v in allids and next(w for w in words if w['id']==v)['hanzi']==t['t']
    matched+=1
    if v in core:exposed.add(v)
  assert all(i in allids for i in l['vocab_ids'])
 assert p.get('reading') and p.get('rewrite') and p.get('speaking') and p['audio']['kind']=='tts'
 assert p['audio']['native_audio'] is False and p['audio']['timestamps'] is None
 assert matched/total>=.95,(p['pack_id'],matched,total)
 coverage.append({'pack_id':p['pack_id'],'matched':matched,'total':total,'coverage':round(100*matched/total,2)})
# Explicit categories. Context-dependence of tone is not a confirmed error.
needs={
 'meaning_vi':[{'id':i,'notes':v['notes']} for i,v in remain.items() if v.get('needs_review')],
 'han_viet':get(P/'han_viet_needs_review.json'),
 'blind_examples':[{'id':i,'notes':x.get('notes','Cần kiểm tra'),'severity':x.get('severity','unknown'),'vi_suggestion':x.get('vi_suggestion')} for i,x in blind.items() if x['status']=='needs_review'],
 'separable':[{'id':i,'reason':v['separable_note']} for i,v in meta.items() if v['is_separable'] is None],
 'tone_lexical':[{'id':i,'flags':v['flags'],'source':v['source_pinyin']} for i,v in tone.items() if v.get('lexical_tone_pattern') is None],
 'tone_context':[{'id':i,'flags':v['flags']} for i,v in tone.items() if any('context_required' in f for f in v.get('flags',[]))],
 'grammar':get(P/'grammar_needs_review.json'),
 'adapter_compatibility':[{'target':'SCT2','reason':'Target importer schema/sample unavailable'}, {'target':'Listening4','reason':'Target importer schema/sample unavailable'}]}
# each status auditable, independent of automatic structural checks
review_manifest={}
for id,w in core.items():
 review_manifest[id]={'meaning':{'auto_checked':id in p5 and w['status']=='matched','ai_reviewed':True,'native_reviewed':False,'source':'v0.5 contextual synthesis or v0.7 item review'},
 'example':{'auto_checked':True,'ai_reviewed':blind[id]['ai_reviewed'],'native_reviewed':False,'status':blind[id]['status']},
 'han_viet':{'auto_checked':id in hv,'ai_reviewed':id in hv,'native_reviewed':False,'status':hv.get(id,{}).get('review_status','retained_source')},
 'metadata':{'auto_checked':True,'ai_reviewed':True,'native_reviewed':False,'needs_review':meta[id]['needs_review']},
 'tone':{'auto_checked':True,'ai_reviewed':False,'native_reviewed':False,'surface_pronunciation_verified':False}}
summary={'overview':'1.000 nghĩa Việt rà soát AI; 1.000 kiểm định mù; 94 bài ngữ pháp đối chiếu; 12 gói hội thoại.',
 'total_words':len(words),'hsk4_words':len(core),'v07_meanings_newly_reviewed':len(remain),'v07_hanviet_resolved':sum(v['han_viet'] is not None for v in hv.values()),'v07_blind_checked':len(blind),'blind_semantic_match':sum(v['status']=='semantic_match' for v in blind.values()),
 'grammar_reviewed':len(g4),'metadata_all':len(meta),'separable':dict(collections.Counter(str(v['is_separable']) for v in meta.values())),'register':dict(collections.Counter(v['register'] for v in meta.values())),
 'tone_source_nonnull':sum(v.get('tone_pattern') is not None for v in tone.values()),'tone_lexical_nonnull':sum(v.get('lexical_tone_pattern') is not None for v in tone.values()),
 'contexts':len(packs),'context_lines':sum(len(p['items']) for p in packs),'context_coverage':coverage,'hsk4_unique_dialogue_exposure':len(exposed),'needs_review_counts':{k:len(v) for k,v in needs.items()},'native_reviewed_count':0,
 'adapter_compatibility':'unverified_target_importer','learner_data':'no synthetic logs; historical records preserved'}
(P/'needs_review.json').write_text(json.dumps(needs,ensure_ascii=False,indent=2))
(P/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
(P/'field_review_status.json').write_text(json.dumps(review_manifest,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False,indent=2))
print('PASS: catalog, 1000 reviews, blind hash, tone/metadata, 94 grammar contrasts, 12 context coverage, no native review')
