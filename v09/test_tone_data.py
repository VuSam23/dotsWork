#!/usr/bin/env python3
import json
from pathlib import Path
from build_tone_data import sandhi_rule_check
def check(h,tones,candidate,joins,source=None):
    r=sandhi_rule_check(h,tones,source or tones,joins)
    assert r['conditional_candidate_tone_pattern']==candidate,(h,r)
    return r
check('一定',[1,4],[2,4],{0})
check('一天',[1,1],[4,1],{0})
check('一年',[1,2],[4,2],{0})
check('一起',[1,3],[4,3],{0})
check('不对',[4,4],[2,4],{0})
check('不难',[4,2],[4,2],{0})
check('你好',[3,3],[2,3],{0})
check('你好',[3,3],None,set())
check('很想买',[3,3,3],None,{0,1})
check('第一场',[4,1,3],None,{0,1})
check('一',[1],None,set())
check('看一看',[4,1,4],None,{0,1})
check('好不好',[3,4,3],None,{0,1})
check('受不了',[4,4,3],None,{0,1},[4,5,3])
check('好好',[3,3],None,{0})
check('不得不',[4,2,4],None,{0,1})
check('差点儿',[4,3],None,{0})
data=json.loads((Path(__file__).parent/'tone_data.json').read_text())
rows=data['entries'];by={r['hanzi']:r for r in rows.values()}
assert len(rows)==1000
assert by['不必']['tone_pattern']==[2,4] and by['不必']['readings'][0]['dictionary_tone_pattern']==[4,4]
assert by['不必']['readings'][0]['sandhi']['conditional_candidate_tone_pattern']==[2,4]
assert by['一生']['tone_pattern']==[4,1] and by['一生']['readings'][0]['dictionary_tone_pattern']==[1,1]
assert by['一生']['readings'][0]['sandhi']['conditional_candidate_tone_pattern']==[4,1]
assert by['差点儿']['tone_pattern']==[4,3] and by['差点儿']['syllables']==['chà','diǎnr']
assert by['干活儿']['tone_pattern']==[4,2] and by['干活儿']['syllables']==['gàn','huór']
assert len(by['熟']['readings'])==2 and by['熟']['tone_pattern'] is None
assert all(a['sandhi']['context_surface_tone_pattern'] is None for r in rows.values() for a in r['readings'])
assert data['meta']['all_alternatives_segmented']==1000
print('PASS 17 deterministic sandhi unit scenarios + 1000 IDs + erhua/readings/never-invent-verified-surface checks.')
