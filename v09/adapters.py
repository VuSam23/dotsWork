"""One-way export contracts for Hanzi Lab data.
Actual external SCT2 / 4-step app importer schema has not been provided.
The JSON is expressly a target-specific interchange proposal, not verified native import.
No personal learner data is exported.
"""
import json, pathlib, copy
from jsonschema import validate
P=pathlib.Path(__file__).resolve().parent
D=P.parent/'dist/hsk'
def load(p): return json.loads(p.read_text())
words={x['id']:x for x in load(D/'vocab_master.json')}
chars={x['id']:x for x in load(D/'hanzi_base.json')}
grammar={x['id']:x for x in load(D/'grammar_master.json')}
grammar_ex=load(P/'grammar_ex.json')
p5=load(P.parent/'v05/vocab_patch.json');ex5=load(P.parent/'v05/example_vi.json')
remaining=load(P/'vocab_remaining.json');hvreview=load(P/'han_viet_review.json');metadata=load(P/'word_metadata.json');tones=load(P/'tone_data.json');tones=tones.get('entries',tones)
packs=load(P/'context_packs.json')
def fmt_word(id):
 w=words[id];a=p5.get(id,{});b=remaining.get(id,{});h=hvreview.get(id,{})
 e=a.get('example_override') or w['example']
 ex=dict(e,vi=e.get('vi') or ex5.get(id,{}).get('vi'))
 hv=h.get('han_viet') if isinstance(h,dict) and 'han_viet' in h else a.get('han_viet') or w.get('han_viet')
 return {'id':id,'hanzi':w['hanzi'],'pinyin':w['pinyin'],'han_viet':hv,'meaning_vi':b.get('meaning_vi') or a.get('meaning_vi') or w.get('meaning_vi'),
 'meaning_vi_original':w.get('meaning_vi'),'hsk30_level':w['hsk30_level'],'example':ex,
 'subtlex_rank':w['tier1'].get('subtlex_rank'),'hanzi_ids':w['hanzi_ids'],
 'metadata':metadata.get(id),'tone':tones.get(id),'native_reviewed':False}
def pack_refs(pack):
 word_ids=list(dict.fromkeys(id for line in pack['items'] for id in line['vocab_ids']))
 grammar_ids=list(dict.fromkeys(id for line in pack['items'] for id in line['grammar_ids']))
 rid=pack.get('rewrite',{}).get('grammar_id')
 if rid and rid not in grammar_ids:grammar_ids.append(rid)
 return word_ids,grammar_ids
def sct2(pack):
 ids,gids=pack_refs(pack)
 vocab=[fmt_word(i) for i in ids]
 char_ids=list(dict.fromkeys(c for i in ids for c in words[i]['hanzi_ids']))
 return {'schema_version':'0.9.0','contract':'hanzi-lab-sct2-draft-v1','compatibility':'unverified_target_importer','source_pack_id':pack['pack_id'],
 'vocab_master':vocab,'hanzi_base':[chars[i] for i in char_ids],
 'grammar_master':[grammar[i] for i in gids],'grammar_exercises':{i:grammar_ex[i] for i in gids},
 'translation_exercises':[{'id':l['line_id'],'prompt_vi':l['vi'],'reference_zh':l['zh'],'tokens':l['tokens'],'vocab_ids':l['vocab_ids'],'grammar_ids':l['grammar_ids'],'sct2_trap_hint':l['sct2_trap_hint']} for l in pack['items']],
 'rewrite':pack.get('rewrite'),'native_reviewed':False}
def listening(pack):
 return {'schema_version':'0.9.0','contract':'hanzi-lab-listening4-draft-v1','compatibility':'unverified_target_importer','pack_id':pack['pack_id'],'topic':pack['topic'],'level':pack['level'],
 'steps':['blind_listening','show_hanzi','split_tokens','shadowing'],
 'audio':{'kind':'tts','source':'device zh-CN speech Synthesis','native_audio':False,'audio_ref':None,'timestamps':None},
 'items':[{'line_id':l['line_id'],'speaker':l['speaker'],'zh':l['zh'],'vi':l['vi'],'tokens':l['tokens'],'phonetic_notes':l['phonetic_notes'],'vocab_ids':l['vocab_ids'],'grammar_ids':l['grammar_ids'],'timestamps':None,'audio_ref':None} for l in pack['items']],'speaking':pack.get('speaking'),'native_reviewed':False}
def save(name,obj):
 (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
for pack in packs:
 for l in pack['items']:
  assert ''.join(t['t'] for t in l['tokens'])==l['zh']
  for token in l['tokens']:
   if token.get('v_id'):assert words[token['v_id']]['hanzi']==token['t']
  assert all(x in words for x in l['vocab_ids'])
  assert all(x in grammar for x in l['grammar_ids'])
s=[sct2(p) for p in packs];a=[listening(p) for p in packs]
tok={'type':'object','required':['t','p','v_id'],'properties':{'t':{'type':'string','minLength':1},'p':{'type':'string'},'v_id':{'type':['string','null']}}}
line={'type':'object','required':['id','prompt_vi','reference_zh','tokens','vocab_ids','grammar_ids','sct2_trap_hint'],'properties':{'id':{'type':'string'},'prompt_vi':{'type':'string','minLength':1},'reference_zh':{'type':'string','minLength':1},'tokens':{'type':'array','items':tok},'vocab_ids':{'type':'array','items':{'type':'string'}},'grammar_ids':{'type':'array','items':{'type':'string'}},'sct2_trap_hint':{'type':'string','minLength':1}}}
listen_line={'type':'object','required':['line_id','speaker','zh','vi','tokens','phonetic_notes','timestamps','audio_ref'],'properties':{'line_id':{'type':'string'},'speaker':{'type':'string'},'zh':{'type':'string','minLength':1},'vi':{'type':'string','minLength':1},'tokens':{'type':'array','items':tok},'phonetic_notes':{'type':'string'},'timestamps':{'type':'null'},'audio_ref':{'type':'null'}}}
common={'type':'object','properties':{'schema_version':{'const':'0.9.0'},'compatibility':{'const':'unverified_target_importer'},'native_reviewed':{'const':False}},'required':['schema_version','compatibility','native_reviewed']}
ss={**common,'required':common['required']+['source_pack_id','vocab_master','hanzi_base','grammar_master','translation_exercises','grammar_exercises'],'properties':{**common['properties'],'source_pack_id':{'type':'string'},'vocab_master':{'type':'array','items':{'type':'object','required':['id','hanzi','pinyin','meaning_vi','hanzi_ids']}},'hanzi_base':{'type':'array','items':{'type':'object','required':['id','char']}},'grammar_master':{'type':'array','items':{'type':'object','required':['id','pattern','tier2']}},'translation_exercises':{'type':'array','minItems':6,'maxItems':10,'items':line},'grammar_exercises':{'type':'object'}}}
ls={**common,'required':common['required']+['pack_id','topic','steps','audio','items'],'properties':{**common['properties'],'pack_id':{'type':'string'},'topic':{'type':'string'},'steps':{'const':['blind_listening','show_hanzi','split_tokens','shadowing']},'audio':{'type':'object','required':['kind','native_audio','audio_ref','timestamps'],'properties':{'kind':{'const':'tts'},'native_audio':{'const':False},'audio_ref':{'type':'null'},'timestamps':{'type':'null'}}},'items':{'type':'array','minItems':6,'maxItems':10,'items':listen_line}}}
for p in s:
 validate(p,ss);assert len(p['translation_exercises'])>=6 and len(p['translation_exercises'])<=10
 for x in p['translation_exercises']: assert ''.join(t['t'] for t in x['tokens'])==x['reference_zh'] and x['sct2_trap_hint']
for p in a:
 validate(p,ls);assert len(p['steps'])==4
 for x in p['items']: assert ''.join(t['t'] for t in x['tokens'])==x['zh'] and x['timestamps'] is None
for name,obj in [('SCT2_sample.json',s[0]),('Listening4_sample.json',a[0]),('SCT2_all.json',s),('Listening4_all.json',a)]:save(name,obj)
(P/'adapter_contracts.json').write_text(json.dumps({'sct2':ss,'listening4':ls,'status':'provisional; target schemas unavailable; no attempted real import'},ensure_ascii=False,indent=2))
print('PASS: exported',len(s),'SCT2 draft packs and',len(a),'listening draft packs, ID/references and join tests; external interoperability UNKNOWN')
