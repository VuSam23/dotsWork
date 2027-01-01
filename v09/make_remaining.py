import json,pathlib
P=pathlib.Path(__file__).resolve().parent
a=json.loads((P/'remaining_input.json').read_text())
entries={}
for line in (P/'remaining_rows.tsv').read_text().splitlines():
 i,word,m=line.split('\t'); idx=int(i)-1; x=a[idx]
 assert word==x['hanzi'],(word,x['hanzi'],idx)
 assert x['id'] not in entries
 entries[x['id']]={'meaning_vi':m,'meaning_vi_original':x['meaning_vi'],'ai_reviewed':True,'auto_checked':False,'native_reviewed':False,'notes':'Đã rà nghĩa học theo mục HSK, từ loại và câu tiếng Trung; nghĩa từ điển gốc giữ riêng. Chưa được người bản ngữ duyệt.','needs_review':False}
tmp=P/'vocab_remaining.tmp'
tmp.write_text(json.dumps(entries,ensure_ascii=False,indent=2))
tmp.replace(P/'vocab_remaining.json')
print('entries',len(entries))
