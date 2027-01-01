"""Generate the v1.0 runtime from original v0.9 sources and new review overlays."""
import runpy,json,re,unicodedata
from pathlib import Path
D=Path('dist/hsk');P=Path('v10')
def read(name):return json.loads((P/(name+'.json')).read_text())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
# pack original historical data first, then selectively add overlays; v0.9 files stay intact.
runpy.run_path('v09/pack.py')
p=Path('dist/catalog.js'); data=json.loads(p.read_text().removeprefix('const HS=').rstrip().removesuffix(';'))
tier=read('tier2') if (P/'tier2.json').exists() else {}
def clean(s):return re.sub(r'[0-9\u0300-\u036f]', '',unicodedata.normalize('NFD',s)).lower()
for v in data['words']:
 v['pinyin_clean']=clean(v['pinyin'])
data['chars']=read('hanzi_base_enriched')
for x in data['chars']:x['pinyin_clean']=[clean(v) for v in x['pinyin']]
data['v10']={
 'tier2':tier,
 'needs_review':read('needs_review') if (P/'needs_review.json').exists() else json.loads((Path('v09')/'needs_review.json').read_text()),
 'corrections':read('example_corrections'),
 'grammar_units':read('grammar_units'),
 'drills':read('contrast_drills'),
 'summary':read('summary') if (P/'summary.json').exists() else {}
}
data['contexts']=read('contexts') if (P/'contexts.json').exists() else data['contexts']
# integrated JSON is a derived learning catalog; preserve original unchanged as provenance.
effective=[]
for v in data['words']:
 v=v.copy()
 if v['id'] in tier:
  k=v['id'];v['tier2']=tier[k]
  a={**data['v05']['vocab'].get(k,{}),**data['v09']['vocab'].get(k,{})}
  v['meaning_vi_original']=v.get('meaning_vi')
  if a.get('meaning_vi'):v['meaning_vi']=a['meaning_vi']
  h=data['v09']['hanviet'].get(k,{})
  if 'han_viet' in h:v['han_viet']=h['han_viet']
  elif a.get('han_viet'):v['han_viet']=a['han_viet']
  v['example_original']=v['example']
  old=a.get('example_override') or v['example']
  correction=data['v10']['corrections'].get(k)
  trans=data['v05']['examples'].get(k,{})
  v['example']={**old,'vi':old.get('vi') or old.get('example_vi') or trans.get('vi')}
  if correction:v['example']={**v['example'],**{f:correction[f] for f in ['zh','pinyin','vi']},'source':'v1.0 AI replacement'}
  v['word_metadata']=data['v09']['metadata'].get(k)
  v['tone_data']=data['v09']['tone'].get(k)
 effective.append(v)
dump(D/'v10_vocab_master.json',effective)
dump(D/'v10_hanzi_base.json',data['chars'])
for a,b in [('tier2','v10_tier2'),('needs_review','v10_needs_review'),('example_corrections','v10_example_corrections'),('grammar_units','v10_grammar_units'),('contrast_drills','v10_contrast_drills'),('summary','v10_summary')]:
 dump(D/(b+'.json'),data['v10'][{'example_corrections':'corrections','contrast_drills':'drills'}.get(a,a)])
dump(D/'v10_context_packs.json',data['contexts'])
p.write_text('const HS='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
