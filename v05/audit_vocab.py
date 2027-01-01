import json,re,unicodedata,pathlib,collections
P=pathlib.Path(__file__).resolve().parent
a=json.loads((P/'../dist/hsk/vocab_master.json').read_text())
# Latin script is normal for Vietnamese: look for explicit dictionary/English markers, not ASCII words generally.
marker=re.compile(r'(?i)\b(?:CL|LT|abbr\.?|fig\.?|lit\.?|pron\.?|var\.?|surname|variant|classifier|bound form|loanword|i\.e\.|e\.g\.|Internet slang|Taiwan pr|in the|of the|to be|to have|one of|refers to)\b|\[[^\]]*\d[^\]]*\]')
foreign=re.compile(r'(?i)\b(?:baijiu|computer|software|online|website|Internet|email|Wi-Fi|CD|DVD|TV|Kangxi|massage|Karaoke|OK|Internet|gram|kilogram|kilomet(?:er|re)|haiku|tennis|golf|club|dollar|football|volleyball|basketball|poker|shampoo|sandwich|cafe|café|hamburger|pizza|curry|hobby|blog|post|video|film|fu|kungfu|cookie|camping|hiking|tour|guide|check-in|supermarket|shopping|mall|gym|yoga|jazz|rock|rap|pop|folk|show|stage|band|model|guitar|piano|design|fashion|stress|shock|logo|marketing|market|business|manager|boss|staff|team|job|full-time|part-time|online|offline|download|upload|smartphone|tablet|laptop|mobile|PC|app|server|data|network|keyboard|mouse|screen|monitor|printer|speaker|camera|battery|USB|GPS|visa|passport|ID|ticket|cash|credit card|bank|office|hotel|restaurant|bar|menu|coffee|tea|milk|juice|beer|wine|chocolate|cake|ice cream)\b')
# Explicit English fragments; ordinary Vietnamese loanwords are merely review flags.
def packed(s):
 return ''.join(c for c in unicodedata.normalize('NFC',s).lower() if c.isalpha() or unicodedata.combining(c))
def base(s):
 return ''.join(c for c in unicodedata.normalize('NFD',packed(s)) if c not in '\u0300\u0301\u0304\u030c')
def no_tone(s):
 return ''.join(c for c in unicodedata.normalize('NFD',packed(s)) if not unicodedata.combining(c))
def flag(x):
 m=x.get('meaning_vi') or ''; sample=x.get('example',{})
 r=[]
 if marker.search(m): r.append('dictionary_notation_or_english')
 if foreign.search(m):r.append('foreign_loanword_or_possible_english')
 if re.search(r'[\u3400-\u9fff]',m):r.append('embedded_hanzi')
 if len(m)>110 or len(m.split())>20 or len(m.split('·'))>5:r.append('long_or_many_senses')
 p=x.get('normalized_pinyin',[]) or [x['pinyin']]
 ep=sample.get('pinyin','')
 if x['hanzi'] in sample.get('zh','') and ep:
  if not any(packed(k) in packed(ep) for k in p):
   r.append('tone_or_neutral_variant' if any(no_tone(k) in no_tone(ep) for k in p) else 'pinyin_not_aligned_in_example')
 if x['audit']['pinyin']['verified'] is not True:r.append('source_pinyin_unverified')
 return r
rows=[]
for x in a:
 if x['hsk30_level']==4 and x['status']=='matched':
  r=flag(x)
  if r: rows.append({'id':x['id'],'hanzi':x['hanzi'],'pinyin':x['pinyin'],'gloss_en':x['gloss_en'],'meaning_vi_original':x['meaning_vi'],'example':x['example'],'flags':r})
result={'scope':'904 matched HSK4 IDs only','methods':{'long':'>110 chars or >20 whitespace terms or >5 dot-separated senses','foreign':'explicit CEDICT/English markers, selected loanwords, embedded Hanzi; flags do not prove error','pinyin':'substring of normalized example pinyin with and without tones; neutral tones and sandhi caveats; no transcription model'},'count':len(rows),'counts_by_flag':dict(collections.Counter(k for r in rows for k in r['flags'])),'rows':rows}
(P/'vocab_audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(result['count'],result['counts_by_flag'])
