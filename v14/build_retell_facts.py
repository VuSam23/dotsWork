"""Choose three source lines per new pack; copy existing text exactly, not a new lesson."""
from pathlib import Path
import json
catalog=json.loads(Path('dist/catalog.js').read_text().removeprefix('const HS=').strip().rstrip(';'))
packs=catalog['contexts'][33:]
choices=[
(1,3,6),(2,4,6),(2,3,6),(2,5,6),(2,4,6),(3,5,6),(1,4,5),(2,4,6),
(1,4,6),(1,3,5),(1,3,6),(2,5,6),(1,4,6),(3,4,5),(2,3,6),(1,4,6),
(2,5,6),(2,3,4),(2,3,6),(2,4,6),(2,3,6),(2,5,6),(1,5,6),(1,5,6),
(2,3,5),(2,4,6),(1,2,4),(3,4,6),(1,3,6),(1,5,6),(2,3,6),(2,4,5),
(2,3,6),(1,3,6),(1,5,6),(2,4,6),(2,4,6),(2,3,5),(1,3,5),(3,4,6),
(2,3,6),(2,3,6),(2,3,4),(3,5,6)]
assert len(packs)==len(choices)==44
facts={p['pack_id']:[{'id':p['items'][n-1]['line_id'],'zh':p['items'][n-1]['zh'],'vi':p['items'][n-1]['vi']} for n in selected] for p,selected in zip(packs,choices)}
path=Path('dist/luyen-noi-viet.html');s=path.read_text();start='// BEGIN retell facts (generated from existing catalog)\n';end='\n// END retell facts';block=start+'const retellFacts='+json.dumps(facts,ensure_ascii=False,separators=(',',':'))+end
if start in s:
 a=s.index(start);b=s.index(end,a)+len(end);s=s[:a]+block+s[b:]
else:
 token='function speakView(x){';assert s.count(token)==1;s=s.replace(token,block+'\n'+token)
path.write_text(s)
