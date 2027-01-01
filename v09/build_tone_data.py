#!/usr/bin/env python3
"""Audit HSK source Pinyin without guessing context pronunciation.

Usage: python build_tone_data.py path/vocab_master.json path/cedict.gz output.json
Full-word CC-CEDICT matching uses explicitly delimited numeric syllables, preserves HSK
tones (including source-spelled sandhi), and records dictionary tones separately.
Character pronunciation fallback is explicitly provisional; no invented surface tones.
"""
import argparse, json, gzip, unicodedata as U, re, hashlib, functools
from pathlib import Path
from collections import defaultdict, Counter
SOURCES={
 'official_hsk':'https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf',
 'cc_cedict':'https://www.mdbg.net/chinese/dictionary?page=cc-cedict',
 'cc_cedict_download':'https://www.mdbg.net/chinese/export/cedict/cedict_1_0_ts_utf-8_mdbg.txt.gz',
 'cc_cedict_license':'CC BY-SA 4.0; attribution CC-CEDICT project, published by MDBG',
 'pinyin_standard':'GB/T 16159-2012: https://std.samr.gov.cn/gb/search/gbDetailed?id=71F772D7E196D3A7E05397BE0A0AB82A',
 'sandhi_rules':'https://pressbooks.uiowa.edu/zheng/open/download?type=pdf#page=65',
 'prosodic_boundary_research':'https://discovery.ucl.ac.uk/id/eprint/10225810/'
}
TONES={'\u0304':1,'\u0301':2,'\u030c':3,'\u0300':4}
def normalize_base(s):
    s=U.normalize('NFD',s.lower().replace('u:','ü').replace('v','ü').replace('ɑ','a').replace('ɡ','g'))
    return U.normalize('NFC',''.join(c for c in s if c not in TONES))
def normalize_reading(s):
    return ''.join(c for c in U.normalize('NFC',s.lower().replace('u:','ü').replace('v','ü').replace('ɑ','a').replace('ɡ','g')) if c not in "'’·. -\t")
def tone_of(s):
    nums=[TONES[c] for c in U.normalize('NFD',s) if c in TONES]
    return nums[0] if len(nums)==1 else 5 if not nums else None
def numeric_syllables(s):
    tokens=s.split()
    result=[]
    for token in tokens:
        m=re.fullmatch(r"([A-Za-züÜêÊ:vV]+)([1-5])",token)
        if not m:return None
        b,t=normalize_base(m[1]),int(m[2])
        # CC-CEDICT may encode erhua as a suffix token r5. It merges into
        # the preceding spoken syllable; do not treat r5 as a neutral-tone syllable.
        if b=='r' and t==5 and result:
            prevb,prevt=result[-1];result[-1]=(prevb+'r',prevt)
        else:result.append((b,t))
    return tuple(result) if result else None

def load_cedict(path,words):
    lookup=defaultdict(set)
    version={}
    with gzip.open(path,'rt',encoding='utf-8-sig') if str(path).endswith('.gz') else open(path,encoding='utf-8-sig') as f:
        for line in f:
            if line.startswith('#!'):
                a=line[2:].strip().split('=',1)
                if len(a)==2:version[a[0]]=a[1]
            m=re.match(r'^(\S+) (\S+) \[([^\]]+)\] /',line)
            if not m or m[2] not in words:continue
            sylls=numeric_syllables(m[3])
            if sylls:lookup[m[2]].add(sylls)
    return lookup,version
def split_source(s,bases):
    # NFC source accents are encoded in one code point for normal Pinyin letters.
    # For atypical uncomposed marks, count grapheme bases rather than code points.
    clusters=[]
    for c in U.normalize('NFD',s):
        if U.combining(c) and clusters:clusters[-1]+=c
        else:clusters.append(c)
    clusters=[U.normalize('NFC',c) for c in clusters]
    base=''.join(normalize_base(c) for c in clusters)
    if base!=''.join(bases):return None
    out=[];n=0
    for b in bases:
        picked=[]
        acc=''
        while n<len(clusters) and len(acc)<len(b):
            picked.append(clusters[n]);acc+=normalize_base(clusters[n]);n+=1
        if acc!=b:return None
        syll=U.normalize('NFC',''.join(picked))
        if tone_of(syll) is None:return None
        out.append(syll)
    return out if n==len(clusters) else None
def sig(c):return tuple(x[0] for x in c)
def ts(c):return tuple(x[1] for x in c)
def sandhi_rule_check(hanzi, citation, source, joined_pairs=()):
    """Conditional rule engine. joined_pairs supplies starts of explicitly joined
    adjacent syllables (same speaking chunk, no pause); unknown boundaries omitted.
    It never predicts a triple-T3 chain or ordinal/neutral/reduplication case.
    No acoustic verification and no context verification are implied.
    """
    checks=[]; unresolved=[]; out=list(citation) if citation else None
    if not citation or len(citation)!=len(hanzi):
        return {'rule_checks':[],'unresolved':['missing_reliable_character_syllable_alignment'],'conditional_candidate_tone_pattern':None}
    joined=set(joined_pairs)
    nums='零〇一二三四五六七八九十百千万亿两'
    def unavailable(i,rule,reason):
        checks.append({'index':i,'rule':rule,'expected':None,'status':'context_unresolved','reason':reason})
        unresolved.append(reason)
    def candidate(i,rule,t,compare_spelled=False):
        out[i]=t
        item={'index':i,'rule':rule,'citation':citation[i],'next_citation':citation[i+1],'expected':t,'status':'conditional_candidate'}
        if source and compare_spelled:
            item['source_spelled_tone']=source[i]
            item['source_spelling_matches_rule']=source[i]==t
        checks.append(item)
    for i,c in enumerate(hanzi):
        if c not in ('一','不'):continue
        name='yi' if c=='一' else 'bu'
        if i==len(hanzi)-1:
            unavailable(i,name,'next_syllable_outside_entry_or_isolation');continue
        if i not in joined:
            unavailable(i,name,'prosodic_boundary_unknown');continue
        if c=='一' and i>0 and hanzi[i-1]=='第':
            unavailable(i,name,'ordinal_number_context');continue
        if c=='一' and (hanzi[i+1] in nums or (i>0 and hanzi[i-1] in ('一','第'))):
            unavailable(i,name,'possible_digit_sequence_ordinal_or_reduplication');continue
        if (i>0 and i<len(hanzi)-1 and hanzi[i-1]==hanzi[i+1]) or (i>0 and hanzi[i-1]==c) or hanzi[i+1]==c:
            unavailable(i,name,'possible_reduplication_neutral_tone');continue
        if (source and source[i]==5) or citation[i]==5 or citation[i+1]==5:
            unavailable(i,name,'neutral_tone_or_unstressed_context');continue
        if c=='不' and i>0:
            unavailable(i,name,'medial_bu_potential_or_other_unstressed_context');continue
        if citation[i]!=(1 if c=='一' else 4) or citation[i+1] not in (1,2,3,4):
            unavailable(i,name,'citation_tone_not_confirmed');continue
        t=2 if citation[i+1]==4 else 4
        candidate(i,name+'_before_tone_'+str(citation[i+1]),t,True)
    for i in range(len(citation)-1):
        if tuple(citation[i:i+2])!=(3,3):continue
        chain=(i>0 and citation[i-1]==3) or (i+2<len(citation) and citation[i+2]==3)
        if chain:
            unavailable(i,'third_tone_pair','three_or_more_third_tones_prosodic_chunk_unknown');continue
        if hanzi[i]==hanzi[i+1]:
            unavailable(i,'third_tone_pair','reduplication_specific_tone_context');continue
        if i not in joined:
            unavailable(i,'third_tone_pair','prosodic_boundary_unknown');continue
        candidate(i,'third_tone_pair',2)
    complete=bool(checks) and not unresolved and any(x['status']=='conditional_candidate' for x in checks)
    return {'rule_checks':checks,'unresolved':sorted(set(unresolved)),
            'conditional_candidate_tone_pattern':out if complete else None}

def align_reading(hanzi,source,lookup):
    src=normalize_reading(source)
    flat=normalize_base(src)
    if not flat or not all(c.isalpha() for c in flat):return {'source_reading':source,'syllables':None,'source_tone_pattern':None,'dictionary_tone_pattern':None,'lexical_tone_pattern':None,'basis':'unparsed_source','flags':['unparsed_source']}
    matches=sorted(c for c in lookup.get(hanzi,set()) if ''.join(sig(c))==flat)
    combos=[]
    for bases in sorted(set(sig(c) for c in matches)):
        split=split_source(src,bases)
        if split:
            tones=tuple(tone_of(x) for x in split)
            cand=sorted(set(ts(c) for c in matches if sig(c)==bases))
            combos.append((bases,split,tones,cand))
    exact=[c for c in combos if c[2] in c[3]]
    flags=[]
    chosen=None
    lexical=None;dict_tones=None;possible=[]
    if len(exact)==1:
        chosen=exact[0]
        basis='cedict_word_exact_source_tones'
        dict_tones=chosen[2]
        lexical=chosen[2]
    elif len(exact)>1:
        basis='ambiguous_word_segmentation'
        flags.append('ambiguous_exact_word_segmentation')
        possible=[list(c[1]) for c in exact]
    elif len(combos)==1:
        chosen=combos[0]
        basis='cedict_word_spelling_only'
        flags.append('source_dictionary_tone_difference')
        if len(chosen[3])==1:
            dict_tones=chosen[3][0]
            # Explicitly separate dictionary-stored vs underlying. No lexical claim
            # when dictionary and syllabus conflict; especially 一/不.
            flags.append('lexical_tone_not_confirmed')
        else:
            flags.append('multiple_dictionary_tone_candidates')
    elif len(combos)>1:
        basis='ambiguous_word_segmentation'
        flags.append('ambiguous_unmarked_word_segmentation')
        possible=[list(c[1]) for c in combos]
    else:
        # Do not invent segmentation of erhua or incomplete alphabet token.
        if len(hanzi)==1:
            tone=tone_of(src)
            if tone:
                chosen=((flat,),[src],(tone,),[])
                basis='hsk_single_character_source'
                flags.append('no_matching_full_word_cedict_reading')
        elif '儿' in hanzi and flat.endswith('r'):
            basis='unresolved_erhua'
            flags.extend(['no_matching_full_word_cedict_reading','erhua_syllable_alignment_uncertain'])
        else:
            # Match each source segment against an attested single-character
            # dictionary entry. Keep only unambiguous exact-tone alignment.
            @functools.lru_cache(None)
            def paths(i,j):
                if i==len(hanzi):return ((),) if j==len(flat) else ()
                ps=[]
                for c in sorted(lookup.get(hanzi[i],set())):
                    if len(c)!=1:continue
                    b,t=c[0]
                    if flat.startswith(b,j):
                        for suffix in paths(i+1,j+len(b)):
                            ps.append(((b,t),)+suffix)
                return tuple(sorted(set(ps)))
            char_candidates=paths(0,0)
            exact_char=[]
            for c in char_candidates:
                split=split_source(src,sig(c))
                if split and tuple(tone_of(x) for x in split)==ts(c):
                    exact_char.append((sig(c),split,ts(c),[ts(c)]))
            by_base={a[0]:a for a in exact_char}
            if len(by_base)==1:
                chosen=next(iter(by_base.values()))
                basis='source_aligned_to_cedict_characters_provisional'
                flags.extend(['no_matching_full_word_cedict_reading','character_segmentation_not_word_verified'])
                # source tones are visible, but character reading composition is not
                # a verified compound dictionary reading.
            elif len(by_base)>1:
                basis='ambiguous_character_segmentation'
                possible=[list(c[1]) for c in by_base.values()]
                flags.extend(['no_matching_full_word_cedict_reading','ambiguous_character_segmentation'])
            else:
                basis='unresolved_segmentation'
                flags.extend(['no_matching_full_word_cedict_reading','unresolved_source_segmentation'])
        if chosen is None and 'basis' not in locals():basis='unresolved_source'
    syl=chosen[1] if chosen else None
    source_tones=list(chosen[2]) if chosen else None
    # Dictionary data may give multiple source-attested readings; never invent
    # a unique alternative or a surface form from a toneless match.
    dict_candidates=([list(x) for x in chosen[3]] if chosen else [])
    if '一' in hanzi or '不' in hanzi:
        flags.append('yi_bu_context_required')
        if syl and len(syl)==len(hanzi):
            for i,c in enumerate(hanzi):
                if c in '一不' and (source_tones[i]!=(1 if c=='一' else 4)):
                    flags.append('hsk_source_has_non_citation_yi_bu_tone')
        # Existing dictionary citation may itself encode variants; require
        # separate context review rather than assert underlying yi/bu for all
        # uses. Preserve dictionary tones, but don't label lexical certainty.
        if lexical is not None:
            lexical=None
            flags.append('lexical_yi_bu_context_qualification')
    third=[]
    # Use source tones, and dictionary-stored alternative separately if it differs.
    for i in range(1,len(source_tones or [])):
        if source_tones[i-1:i+1]==[3,3]:third.append([i-1,i])
    if third:flags.append('adjacent_third_tone_context_required')
    if len(third)>1 and any(a[1]==b[0] for a,b in zip(third,third[1:])):
        flags.append('third_tone_chain_boundary_required')
    dicthird=[]
    for i in range(1,len(dict_tones or [])):
        if dict_tones[i-1:i+1]==(3,3):dicthird.append([i-1,i])
    if dicthird and not third:flags.append('dictionary_adjacent_third_tone_context_required')
    if syl and len(syl)!=len(hanzi):
        flags.append('hanzi_syllable_count_differs')
        if '儿' in hanzi and any(normalize_base(x).endswith('r') and normalize_base(x)!='er' for x in syl):flags.append('erhua_suffix_attached_not_separate_tone')
    # Only full-word exact tones, or spelling-only match with unique dictionary
    # tones differing solely at 一/不, serve as a citation candidate basis.
    reliable_citation=None
    if dict_tones and source_tones and len(dict_tones)==len(hanzi)==len(source_tones):
        differences=[i for i,(a,b) in enumerate(zip(source_tones,dict_tones)) if a!=b]
        if basis=='cedict_word_exact_source_tones' or (basis=='cedict_word_spelling_only' and all(hanzi[i] in '一不' for i in differences)):
            reliable_citation=list(dict_tones)
    # For dictionary card reading, condition the rule on an adjacent pair within
    # the entry being spoken without prosodic interruption. For longer entries
    # unknown tone chains/morphology remain flagged. A dictionary entry is not
    # evidence about boundary placement in a real sentence.
    known_joins=[]
    if reliable_citation:
        if len(hanzi)==2:
            known_joins=[0]
        elif len(hanzi)==3 and reliable_citation[-1]==5 and reliable_citation[:2]==[3,3]:
            known_joins=[0]
        elif hanzi.startswith(('一','不')):
            known_joins=[0]
    rule_data=sandhi_rule_check(hanzi,reliable_citation,source_tones,known_joins)
    # Avoid suggesting generic unresolved when no relevant sandhi is even present.
    relevant='yi_bu_context_required' in flags or bool(third) or bool(dicthird)
    if not relevant:rule_data={'rule_checks':[],'unresolved':[],'conditional_candidate_tone_pattern':None}
    if rule_data['conditional_candidate_tone_pattern'] is not None:
        flags.append('conditional_word_sandhi_candidate')
    if rule_data['unresolved']:flags.append('sandhi_rule_context_unresolved')
    return {'source_reading':source,'syllables':syl,'source_tone_pattern':source_tones,
            'dictionary_tone_pattern':list(dict_tones) if dict_tones else None,
            'dictionary_tone_candidates':dict_candidates,
            'lexical_tone_pattern':list(lexical) if lexical else None,
            'basis':basis,'flags':sorted(set(flags)),
            'ambiguous_syllable_candidates':possible,
            'sandhi':{'status':'context_review_required' if third or dicthird or any(f in flags for f in ('yi_bu_context_required','source_dictionary_tone_difference','erhua_suffix_attached_not_separate_tone')) else 'not_assessed_in_sentence',
                      'yi_bu_hanzi_indices':[i for i,c in enumerate(hanzi) if c in '一不'],
                      'yi_bu_syllable_indices':[i for i,c in enumerate(hanzi) if c in '一不'] if syl and len(syl)==len(hanzi) else None,
                      'source_adjacent_tone3_pairs':third,'dictionary_adjacent_tone3_pairs':dicthird,
                      'context_surface_tone_pattern':None,'candidate_basis':'conditional reading of an isolated dictionary entry with joined syllables (not verified speech); do not reuse blindly in sentence',**rule_data}}

def main():
    p=argparse.ArgumentParser();p.add_argument('vocabulary');p.add_argument('cedict');p.add_argument('output');args=p.parse_args()
    vocab=[r for r in json.loads(Path(args.vocabulary).read_text()) if r['hsk30_level']==4]
    assert len(vocab)==1000
    all_words={r['hanzi'] for r in vocab};all_words.update(''.join(all_words))
    dic,version=load_cedict(args.cedict,all_words)
    data={}
    for row in vocab:
        h=row['hanzi']
        readings=row.get('normalized_pinyin') or re.split(r'[/／]',row['pinyin'])
        conv=[align_reading(h,s,dic) for s in readings]
        source_pattern=conv[0]['source_tone_pattern'] if len(conv)==1 else None
        syllables=conv[0]['syllables'] if len(conv)==1 else None
        rootflags=set(f for a in conv for f in a['flags'])
        if len(conv)>1:rootflags.add('multiple_official_readings')
        data[row['id']]={'id':row['id'],'hanzi':h,'source_pinyin':row['pinyin'],
                        'tone_pattern':source_pattern,'syllables':syllables,
                        'lexical_tone_pattern':conv[0]['lexical_tone_pattern'] if len(conv)==1 else None,
                        'readings':conv,'flags':sorted(rootflags),
                        'native_verified':False,'source_tones_extracted_from_project_hsk_data':True,
                        'sandhi_surface_verified':False}
    assert len(data)==1000 and set(data)=={r['id'] for r in vocab}
    counts=Counter(x['basis'] for r in data.values() for x in r['readings'])
    flags=Counter(f for r in data.values() for f in r['flags'])
    meta={'sources':SOURCES,'cc_cedict_header':version,'cc_cedict_sha256':hashlib.sha256(Path(args.cedict).read_bytes()).hexdigest(),
          'vocab_sha256':hashlib.sha256(Path(args.vocabulary).read_bytes()).hexdigest(),
          'note':'tone_pattern is the HSK source Pinyin reading pattern, not actual speech or a predicted sandhi output. Tone 5 means unmarked Pinyin in source (usually neutral; dictionary confirmation separate). dictionary_tone_pattern is the matched dictionary-recorded tone, lexical_tone_pattern is populated only with exact full-word source/dictionary agreement and no 一/不 context qualification. Source spelling-only/char alignment flagged; no surface tone inferred. Multiple readings stay separate. Erhua suffix r5 in CC-CEDICT is merged with preceding syllable and does not receive a separate neutral-tone syllable. All indices zero-based.',
          'input_count':len(vocab),'source_tone_pattern_nonnull':sum(r['tone_pattern'] is not None for r in data.values()),
          'all_alternatives_segmented':sum(all(a['source_tone_pattern'] for a in r['readings']) for r in data.values()),
          'lexical_tone_pattern_nonnull':sum(r['lexical_tone_pattern'] is not None for r in data.values()),
          'reading_basis_counts':dict(counts),'flag_counts':dict(flags),
          'conditional_candidate_word_count':sum(any(a['sandhi']['conditional_candidate_tone_pattern'] is not None for a in r['readings']) for r in data.values()),
          'conditional_rule_checks_count':sum(sum(x['status']=='conditional_candidate' for x in a['sandhi']['rule_checks']) for r in data.values() for a in r['readings']),
          'unresolved_rule_word_count':sum(any(a['sandhi']['unresolved'] for a in r['readings']) for r in data.values())}
    result={'meta':meta,'entries':data}
    Path(args.output).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(meta,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
