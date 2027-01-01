import json, pathlib, re, unicodedata, collections
P=pathlib.Path(__file__).resolve().parent
def load(name):return json.loads((P/'../dist/hsk'/f'{name}.json').read_text())
a=load('vocab_master')
v={r['id']:r for r in a if r['hsk30_level']==4}
q={r['id']:r for r in load('ambiguity_queue')}
han={r['id']:r for r in load('hanzi_base')}
overrides={
'1473': dict(zh='过两天我再给你打电话。', pinyin='Guò liǎng tiān wǒ zài gěi nǐ dǎ diànhuà.', en='I will call you again in a couple of days.',vi='Vài hôm nữa tôi sẽ gọi lại cho bạn.',source='ai-original-v0.5'),
'1771': dict(zh='我们以质量为标准。',pinyin='Wǒmen yǐ zhìliàng wéi biāozhǔn.',en='We take quality as our standard.',vi='Chúng tôi lấy chất lượng làm tiêu chuẩn.',source='ai-original-v0.5'),
'1975': dict(zh='这块表走得很准。',pinyin='Zhè kuài biǎo zǒu de hěn zhǔn.',en='This watch keeps very accurate time.',vi='Chiếc đồng hồ này chạy rất đúng giờ.',source='ai-original-v0.5'),
'1585': dict(zh='妹妹在学弹琴。',pinyin='Mèimei zài xué tán qín.',en='My younger sister is learning to play a musical instrument.',vi='Em gái đang học chơi đàn.',source='hsk3-vocabulary')
}
patch={}
for line in (P/'vocab_pending.tsv').read_text().splitlines():
 n,choice,vi,notes=line.split('\t'); id='v_hsk25_'+n
 x=v[id]; y=q[id]; candidates=y['candidates' if choice[0]=='c' else 'other_readings']; idx=int(choice[1:]); c=candidates[idx]
 src={'pool':'candidates' if choice[0]=='c' else 'other_readings','index':idx,'cc_line':c.get('cc_line'),'cv_lines':c.get('cv_lines'),'pinyin':c['pinyin'],'en':c['en']}
 row=dict(meaning_vi=vi,meaning_vi_original=x.get('meaning_vi'),review_status='ai_context_reviewed',ready_for_study=True,notes=notes,source_candidate=src,provenance=['existing_hsk30-2025','existing_hsk3-vocabulary','existing_cc-cedict','existing_cvdict','AI contextual synthesis'],human_verified=False,native_verified=False,pinyin_hsk=x['pinyin'],traditional=c['traditional'])
 # Only surface candidate's Sino-Vietnamese if each character has verified matching readings in the database.
 # Missing/multiple/unverified remains a suggestion with its source, not silently promoted.
 hv=c.get('han_viet',''); toks=hv.lower().split()
 if hv and len(toks)==len(x['hanzi_ids']) and all(t in [r.lower() for r in han[h]['han_viet']] and han[h]['audit']['han_viet']['verified'] for h,t in zip(x['hanzi_ids'],toks)):
  row['han_viet']=hv;row['han_viet_provenance']='selected dictionary candidate and verified hanzi_base readings per character'
 else:
  row['han_viet_suggestion']=hv or None
  row['han_viet_provenance']='selected dictionary candidate only; not independently verified'
 if n in overrides: row['example_override']=overrides[n]
 patch[id]=row
assert len(patch)==96==sum(r['status']=='pending' for r in v.values())
(P/'vocab_patch.json').write_text(json.dumps(patch,ensure_ascii=False,indent=2))
print('pending patch:',len(patch),'strict character-sourced Han-Viet:',sum('han_viet' in x for x in patch.values()))
