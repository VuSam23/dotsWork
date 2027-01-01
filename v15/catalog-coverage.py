"""T-02: catalog integrity and packaged audio coverage; no invented translations."""
import copy,json,re
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parents[1];dist=root/'dist'
def readjs(name,prefix):
    return json.loads((dist/name).read_text().removeprefix(prefix).strip().rstrip(';'))
c=readjs('catalog.js','const HS=')
legacy=readjs('lesson.js','const db=')
audio=json.loads((dist/'audio_map.json').read_text())
speaking=json.loads((root/'v13/speaking.json').read_text())
def unique(rows,key):
    ids=[r[key] for r in rows]
    assert all(isinstance(x,str) and x.strip() for x in ids)
    assert len(ids)==len(set(ids)),f'duplicate {key}'
    return set(ids)
def required(row,fields):
    for f in fields:assert isinstance(row.get(f),str) and row[f].strip(),('missing field',f,row.get('id',row.get('line_id')))
def verify(c,audio):
    words=unique(c['words'],'id'); chars=unique(c['chars'],'id'); grammar=unique(c['grammar'],'id')
    packs=unique(c['contexts'],'pack_id'); lines=[l for p in c['contexts'] for l in p['items']];line_ids=unique(lines,'line_id')
    assert len(words|chars|grammar|packs|line_ids)==2000+1096+97+77+486
    charmap={r['id']:r['char'] for r in c['chars']}
    for w in c['words']:
        required(w,['id','hanzi','pinyin','gloss_en','drill_id','status'])
        required(w['example'],['zh','pinyin','en','source'])
        assert ''.join(charmap[h] for h in w['hanzi_ids'])==w['hanzi'],w['id']
        assert w['hsk30_level'] in (1,2,3,4)
        if w['status']=='matched':required(w,['meaning_vi'])
        else:assert w['status']=='pending' and not w['meaning_vi'],w['id']
    pending={w['id'] for w in c['words'] if w['status']=='pending'}
    assert unique(c['queue'],'id')==pending
    for g in c['grammar']:
        required(g,['pattern','name_vi'])
        required(g['tier2'],['formula','when_to_use','vn_trap'])
        required(g['tier2']['contrast_pair'],['wrong_zh','right_zh','why_vi'])
    assert set(c['grammar_ex'])==grammar
    for p in c['contexts']:assert p['target_grammar_id'] in grammar
    for line in lines:
        required(line,['line_id','zh','vi','speaker'])
        assert set(line['vocab_ids'])<=words and set(line['grammar_ids'])<=grammar
        assert ''.join(t['t'] for t in line['tokens'])==line['zh'],line['line_id']
        assert {t['v_id'] for t in line['tokens'] if t.get('v_id')}<=words
    expected=line_ids|unique(speaking[:20],'id')
    assert set(audio)==expected and len(audio)==506
    assert len(set(audio.values()))==506
    for path in audio.values():
        assert re.fullmatch(r'audio/[\w-]+\.mp3',path),path
        assert (dist/path).is_file() and (dist/path).stat().st_size>0,path
    assert set(audio.values())=={f'audio/{p.name}' for p in (dist/'audio').glob('*.mp3')}
    actual={p.stem for p in (dist/'media').glob('*.mp3')}
    assert len(actual)==110 and set(legacy['audio'].values())==actual
    return {'words':len(words),'grammar':len(grammar),'chars':len(chars),'packs':len(packs),'context_mp3':len(line_ids),'hskk_mp3':20,'legacy_mp3':len(actual),'missing_vi_source':len(pending),'missing_vi_hsk4':sum(w['id'] in pending and w['hsk30_level']==4 for w in c['words']),'native_and_ear_review':'not measured','word_audio':'not 2000 MP3; unmapped items use device TTS'}
print(json.dumps(verify(c,audio),ensure_ascii=False,indent=2))
def reject(label,mutation):
    cc,aa=copy.deepcopy(c),dict(audio);mutation(cc,aa)
    try:verify(cc,aa)
    except (AssertionError,KeyError):print('REJECT',label);return
    raise AssertionError('must reject '+label)
reject('duplicate word ID',lambda c,a:c['words'][1].update(id=c['words'][0]['id']))
reject('blank required pinyin',lambda c,a:c['words'][0].update(pinyin=''))
reject('missing mapped MP3',lambda c,a:a.pop(next(iter(a))))
reject('wrong MP3 path',lambda c,a:a.update({next(iter(a)):'audio/not-present.mp3'}))
print('PASS T-02: structural coverage and four negative fixtures')
