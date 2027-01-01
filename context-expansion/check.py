import json,collections,re
from pathlib import Path
P=Path(__file__).resolve().parent;ROOT=P.parent
w=json.loads((ROOT/'dist/hsk/v11_vocab_master.json').read_text());by=collections.defaultdict(list)
for x in w:by[x['hanzi']].append(x)
mapping=dict(x.split('|') for x in (P/'normalize.txt').read_text().splitlines() if x.strip())
punct=set('。！？，、；：“”')
def norm(s):
 return [t for a in s.split() for t in (mapping.get(a,a) if a not in by else a).split()]
def lex(s):return [t for t in norm(s) if t not in punct]
def known(t):return t.split('#')[0] in by
allunk=collections.Counter()
for f in sorted(P.glob('packs-*.txt')):
 for l in f.read_text().splitlines()+['@end']:
  if l.startswith('@'):
   if 'pid' in globals():
    print(pid, len(ts),len(unk), round(100*(len(ts)-len(unk))/max(1,len(ts)),2), ' '.join(unk));allunk.update(unk)
   pid=l.split('|')[0];ts=[];unk=[]
  if l.startswith('L'):
   tt=lex(l.split('|')[1]);ts.extend(tt);unk.extend(x for x in tt if not known(x))
print('OOV aggregate',allunk.most_common())
