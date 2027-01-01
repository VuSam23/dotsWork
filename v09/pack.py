"""Hanzi Lab v0.9 packer: keep original source catalog, merge independently audited overlays at runtime."""
import json
from pathlib import Path
d=Path('dist/hsk')
def read(name,origin=d):return json.loads((origin/(name+'.json')).read_text())
data={k:read(v) for k,v in [('words','vocab_master'),('chars','hanzi_base'),('queue','ambiguity_queue'),('info','sources')]}
data['simulation']=read('simulation',Path('v03'))
data['grammar']=read('grammar_master')
data['grammar_ex']=read('grammar_ex',Path('v09'))
data['contexts']=read('context_packs',Path('v09'))
data['v05']={k:read(v,Path('v05')) for k,v in [('vocab','vocab_patch'),('examples','example_vi')]}
audit=read('vocab_audit',Path('v05')); sim=read('simulation',Path('v05'))
data['v05']['audit']={k:v for k,v in audit.items() if k!='rows'}
data['v05']['simulation']={k:sim[k] for k in ['metadata','groups'] if k in sim}
mix=read('simulation_mixed',Path('v05'))
data['v05']['mixed_simulation']={k:mix[k] for k in ['metadata','groups'] if k in mix}
v09=Path('v09')
data['v09']={k:read(f,v09) for k,f in [('vocab','vocab_remaining'),('hanviet','han_viet_review'),('metadata','word_metadata'),('tone','tone_data'),('blind','blind_audit'),('summary','summary')]}
if 'entries' in data['v09']['tone']:
    data['v09']['tone_meta']=data['v09']['tone']['meta'];data['v09']['tone']=data['v09']['tone']['entries']
Path('dist/catalog.js').write_text('const HS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
