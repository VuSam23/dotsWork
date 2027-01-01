"""Repack after original source files plus separately labeled v0.5 overlays."""
import json
from pathlib import Path
d=Path('dist/hsk')
def read(name, origin=d):
    return json.loads((origin/(name+'.json')).read_text())
data={k:read(v) for k,v in [('words','vocab_master'),('chars','hanzi_base'),('queue','ambiguity_queue'),('info','sources')]}
data['simulation']=read('simulation',Path('v03'))
data['grammar']=read('grammar_master')
data['grammar_ex']=read('grammar_ex',Path('v05'))
data['v05']={k:read(v,Path('v05')) for k,v in [('vocab','vocab_patch'),('examples','example_vi')]}
audit=read('vocab_audit',Path('v05')); sim=read('simulation',Path('v05'))
data['v05']['audit']={k:v for k,v in audit.items() if k!='rows'}
data['v05']['simulation']={k:sim[k] for k in ['metadata','groups'] if k in sim}
mix=read('simulation_mixed',Path('v05'))
data['v05']['mixed_simulation']={k:mix[k] for k in ['metadata','groups'] if k in mix}

Path('dist/catalog.js').write_text('const HS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
