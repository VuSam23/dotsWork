"""Narrow v1.2 context fixes; pure generation from the v1.1 source overlays.

Run from repository root: python v12/context_patch.py
Does not touch dist, runtime code, review state or original context sources.
"""
from __future__ import annotations
from pathlib import Path
from collections import Counter
import copy
import hashlib
import json
import re
from jsonschema import validate

P = Path(__file__).resolve().parent
R = P.parent
def load(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))
def dump(p, value):
    Path(p).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n',encoding='utf-8')

PUNCT = set('。！？，、；：“”')
SEED = 'HanziLab-v1.2-reading-shuffle'

def baseline():
    # Historical authored sources are immutable. Never rebuild from dist contexts
    # (which would shuffle already shuffled questions on repeated builds).
    first = load(R/'v11/contexts.json')
    more = load(R/'context-expansion/new_contexts.json')
    assert len(first)==33 and len(more)==44
    return first+more

def norm(s):
    return re.sub(r'[\s。！？，、；：“”]', '', s)

def patch(base, words):
    packs=copy.deepcopy(base)
    by={p['pack_id']:p for p in packs}
    change=[]
    def pack(key):
        return by[f'ctx_x_{key}_011']
    def note(obj,key,before,after):
        change.append({'object':obj,'field':key,'before':before,'after':after})
    def field(obj, obj_id,key,value):
        old=copy.deepcopy(obj[key])
        if old!=value:
            obj[key]=copy.deepcopy(value)
            note(obj_id,key,old,value)
    def line(key, suffix):
        a=pack(key)
        return a, next(x for x in a['items'] if x['line_id']==a['pack_id']+'_l'+suffix)
    def copied_models(p):
        return ''.join(l['zh'] for l in p['items']), ' '.join(l['vi'] for l in p['items'])
    def line_and_model(p,l,zh=None,vi=None,tokens=None):
        """Keep the original retelling model consistent with any amended source sentence only."""
        before_zh,before_vi=copied_models(p)
        assert p['speaking']['model_zh']==before_zh and p['speaking']['model_vi']==before_vi
        if zh is not None:field(l,l['line_id'],'zh',zh)
        if vi is not None:field(l,l['line_id'],'vi',vi)
        if tokens is not None:
            assert ''.join(t['t'] for t in tokens)==l['zh']
            field(l,l['line_id'],'tokens',tokens)
            field(l,l['line_id'],'vocab_ids',list(dict.fromkeys(t['v_id'] for t in tokens if t['v_id'])))
        after_zh,after_vi=copied_models(p)
        field(p['speaking'],p['pack_id']+'/speaking','model_zh',after_zh)
        field(p['speaking'],p['pack_id']+'/speaking','model_vi',after_vi)
    def rewrite(key, ordered, order, *, answer_zh=None,answer_vi=None):
        p=pack(key); rw=p['rewrite']
        if answer_zh is not None:field(rw,p['pack_id']+'/rewrite','answer_zh',answer_zh)
        if answer_vi is not None:field(rw,p['pack_id']+'/rewrite','answer_vi',answer_vi)
        assert ''.join(map(norm,ordered))==norm(rw['answer_zh'])
        assert sorted(order)==list(range(len(ordered))) and list(order)!=list(range(len(ordered)))
        field(rw,p['pack_id']+'/rewrite','chunks_zh',[ordered[i] for i in order])

    # The three audited broken chunks. Keep grammar IDs and answers untouched.
    rewrite('machine_layout',
            ['这里','共有','三十件','要用的东西','所有工人','都必须好好使用'], [4,2,0,5,3,1])
    rewrite('language_club',
            ['我以前','连在同学面前','用汉语说一句','都不敢','现在','能讲两分钟了'], [3,5,1,4,0,2])
    rewrite('online_course',
            ['一方面','我觉得','线上比较方便','另一方面','却希望','有更多机会','练习说话'], [6,1,4,0,5,3,2])

    # Exact two days after: the numbered 两 is HSK1; approximate 两 remains
    # covered in ctx_x_rented_flat_011_l06 (过两天), so full HSK4 ID coverage survives.
    p,l=line('shift_clock','06')
    assert l['zh'].startswith('两天后') and l['tokens'][0]['v_id']=='v_hsk25_1473'
    tok=copy.deepcopy(l['tokens'])
    tok[0]={'t':'两','p':'liǎng','v_id':'v_hsk25_0111'}
    line_and_model(p,l,vi='Hai ngày sau chúng tôi sẽ kiểm tra lại một lần để bảo đảm kết quả đúng.',tokens=tok)
    field(l,l['line_id'],'phonetic_notes',l['phonetic_notes'].replace('两 ở đây đọc liǎng.',
          '两 ở đây đọc liǎng, là số hai xác định trong 两天后.'))

    p,l=line('business_trip','06')
    assert '第二天' in l['zh'] and 'ngày thứ hai' in l['vi']
    line_and_model(p,l,vi=l['vi'].replace('ngày thứ hai','ngày hôm sau'))

    # Add the subject of the 不如 comparison explicitly: compare night work
    # and day work, not salary versus day work. All vocabulary IDs retained.
    p,l=line('salary_discussion','04')
    assert l['zh']=='虽然晚上上班的工资高，但是不如白天上班适合我。'
    ts=copy.deepcopy(l['tokens'])
    i=next(i for i,t in enumerate(ts) if t['t']=='不如')
    ts[i:i]=[copy.deepcopy(ts[1]),copy.deepcopy(ts[2])]  # 晚上 / 上班
    salary_zh='虽然晚上上班的工资高，但是晚上上班不如白天上班适合我。'
    salary_vi='Dù làm ca đêm có lương cao, nhưng làm ca đêm không phù hợp với tôi bằng làm ca ngày.'
    line_and_model(p,l,zh=salary_zh,vi=salary_vi,tokens=ts)
    # Same rewrite tied to that sentence must not retain the old comparison.
    rewrite('salary_discussion',
        ['虽然','晚上上班的工资高','但是','晚上上班','不如','白天上班','适合我'], [4,1,6,3,0,5,2],
        answer_zh=salary_zh,answer_vi=salary_vi)

    def q(key,n):
        return pack(key)['reading_questions'][n-1]
    def wrong(key,n,old,zh,vi):
        p=pack(key); z=q(key,n)
        index=z['options_zh'].index(old)
        assert index != z['answer_index'], (key,n,old)
        assert zh not in z['options_zh']
        before=(z['options_zh'][index],z['options_vi'][index])
        z['options_zh'][index]=zh;z['options_vi'][index]=vi
        note(p['pack_id']+f'/Q{n}',f'wrong_option_{index}',list(before),[zh,vi])
    def question_text(key,n,zh,vi):
        p=pack(key); z=q(key,n)
        field(z,p['pack_id']+f'/Q{n}','question_zh',zh)
        field(z,p['pack_id']+f'/Q{n}','question_vi',vi)

    wrong('rented_flat',2,'请房东减工资','请房东降低房租','Nhờ chủ nhà giảm tiền thuê')

    wrong('healthy_habits',1,'注意卫生地吃','适量吃肉','Ăn thịt với lượng vừa phải')
    # Distinct from 吃熟的肉 and the existing 和其他食物一起吃 distractor:
    wrong('healthy_habits',1,'选择不同食物时吃','选择不同种类的肉','Chọn nhiều loại thịt khác nhau')

    question_text('market_trip',1,'他们为什么没在第一家店买东西？','Vì sao họ không mua đồ ở cửa hàng đầu tiên?')
    wrong('market_trip',2,'学校食堂','最先那家店的另一家分店','Chi nhánh khác của cửa hàng đầu tiên')
    wrong('market_trip',2,'家附近的医院','一家只卖茶叶的店','Một cửa hàng chỉ bán trà')
    wrong('market_trip',2,'网上商店','一家价格更贵的店','Một cửa hàng có giá cao hơn')

    wrong('football_fans',2,'为了让父亲生气','为了支持自己喜欢的球队','Để cổ vũ đội bóng mình yêu thích')
    wrong('football_fans',2,'为了找一份工作','为了了解比赛结果','Để biết kết quả trận đấu')
    wrong('football_fans',2,'为了参加比赛','为了学习球员的踢球方法','Để học cách chơi bóng của cầu thủ')
    wrong('football_fans',2,'为了讨论工资','为了比较两支球队的表现','Để so sánh phong độ hai đội')

    wrong('table_tennis',1,'看电视剧','一起跑步','Cùng chạy bộ')
    wrong('table_tennis',1,'一起加班','打羽毛球','Chơi cầu lông')
    wrong('table_tennis',1,'去买手机','踢足球','Đá bóng')
    wrong('table_tennis',1,'上普通话课','一起去游泳','Cùng đi bơi')

    wrong('fire_notice',1,'桌上的水倒了','门口的纸箱着火了','Thùng giấy ở cửa bắt lửa')
    wrong('fire_notice',1,'门口的灯坏了','仓库角落的电线冒烟了','Dây điện ở góc kho bốc khói')
    wrong('fire_notice',1,'客户正在等货','桌子底下有烟','Dưới bàn có khói')
    wrong('fire_notice',1,'设备发出了音乐','烟从窗外飘进来了','Khói bay từ ngoài cửa sổ vào')

    question_text('lost_wallet',1,'店里的人告诉了说话人什么？','Người ở cửa hàng nói với người kể điều gì?')
    wrong('lost_wallet',1,'钱包在店门底下','钱包在店门口的地上','Ví ở trên mặt đất trước cửa hàng')
    wrong('lost_wallet',1,'他没有见过任何顾客','他把钱包留在了店里','Anh ấy giữ ví lại trong cửa hàng')
    wrong('lost_wallet',1,'顾客拿走后不愿意还','顾客带着钱包离开了','Khách mang ví rời đi')
    wrong('lost_wallet',1,'银行已经找到了钱包','有顾客看到钱包掉在路上','Một vị khách thấy ví rơi trên đường')

    # Snapshot content before the shuffle. A pseudo-random ordering generated by
    # SHA256 on individual question + option index is stable and independent of
    # input list order, pack index, question number arithmetic or build order.
    pre=copy.deepcopy(packs)
    perms=[]
    for p in packs[33:]:
        for j,qd in enumerate(p['reading_questions'],1):
            old_zh=qd['options_zh'][:];old_vi=qd['options_vi'][:];old_idx=qd['answer_index']
            permutation=sorted(range(len(old_zh)), key=lambda i:hashlib.sha256(
                f'{SEED}|{p["pack_id"]}|Q{j}|{i}'.encode()).digest())
            assert permutation!=list(range(5))
            qd['options_zh']=[old_zh[i] for i in permutation]
            qd['options_vi']=[old_vi[i] for i in permutation]
            qd['answer_index']=permutation.index(old_idx)
            perms.append({'pack_id':p['pack_id'],'question':j,'permutation_old_indices':permutation,
                          'old_answer_index':old_idx,'new_answer_index':qd['answer_index'],
                          'answer_zh':old_zh[old_idx],'answer_vi':old_vi[old_idx]})
        # Existing runtime accepts reading alias. Sync exactly to Q1.
        p['reading']=copy.deepcopy(p['reading_questions'][0])
    return packs, pre, change, perms

def validate_all(base,packs,pre,changes,perms,words):
    schema=load(R/'v03/schemas/context_pack.schema.json')
    byid={w['id']:w for w in words}
    assert len(byid)==2000
    all_hsk4={i for i,w in byid.items() if w['hsk30_level']==4}
    assert len(all_hsk4)==1000
    assert len(packs)==77 and len({p['pack_id'] for p in packs})==77
    assert [p['pack_id'] for p in packs]==[p['pack_id'] for p in base]
    assert packs[:33]==base[:33]
    hsk4=set(); details=[]
    for p in packs:
        validate({k:p[k] for k in schema['properties']},schema)
        assert not p['audit']['native_reviewed'] and not p['audio']['native_audio']
        assert len(p['reading_questions'])==2 and p['reading']==p['reading_questions'][0]
        ids=set(); matched=0;total=0
        for line in p['items']:
            assert ''.join(t['t'] for t in line['tokens'])==line['zh']
            assert line['vocab_ids']==list(dict.fromkeys(t['v_id'] for t in line['tokens'] if t['v_id']))
            for t in line['tokens']:
                if t['t'] in PUNCT:continue
                total+=1
                if t['v_id']:
                    matched+=1;w=byid[t['v_id']]
                    assert t['t']==w['hanzi']
                    # Old 33 packs are byte-for-byte unchanged baseline; they
                    # contain historical citation variants (e.g. fèiyòng/fèiyong).
                    if p['pack_id'].startswith('ctx_x_'):
                        assert t['p'] in w['pinyin'].split('/'),(line['line_id'],t,w['pinyin'])
                    if t['v_id'] in all_hsk4:ids.add(t['v_id'])
        assert matched/total>=.95,(p['pack_id'],matched/total)
        hsk4|=ids
        details.append({'pack_id':p['pack_id'],'coverage':matched/total,'matched_tokens':matched,'lexical_tokens':total,'hsk4_ids':sorted(ids)})
    assert hsk4==all_hsk4
    # Verify resolved ambiguity exactly and ensure 过两天 still gives coverage.
    idx={p['pack_id']:p for p in packs}
    assert idx['ctx_x_shift_clock_011']['items'][5]['tokens'][0]['v_id']=='v_hsk25_0111'
    assert 'Hai ngày sau' in idx['ctx_x_shift_clock_011']['items'][5]['vi']
    assert 'v_hsk25_1473' in idx['ctx_x_rented_flat_011']['items'][5]['vocab_ids']
    assert 'ngày hôm sau' in idx['ctx_x_business_trip_011']['items'][5]['vi']
    # New questions retain precisely the intended answer and full Chinese/Vietnamese
    # option pairings at shuffle time. Wrong option patches already applied in pre.
    assert len(perms)==88
    before_keys=[]; after_keys=[]; unchanged_keys=0
    for p0,p1,p2 in zip(base[33:],pre[33:],packs[33:]):
        pair=[]
        for q0,q1,q2 in zip(p0['reading_questions'],p1['reading_questions'],p2['reading_questions']):
            assert len(q2['options_zh'])==len(q2['options_vi'])==5
            assert len(set(q2['options_zh']))==5
            assert 0<=q2['answer_index']<5
            assert q2['question_zh']==q1['question_zh'] and q2['question_vi']==q1['question_vi']
            assert q2['explanation_vi']==q1['explanation_vi']
            assert set(zip(q2['options_zh'],q2['options_vi']))==set(zip(q1['options_zh'],q1['options_vi']))
            a0=(q0['options_zh'][q0['answer_index']],q0['options_vi'][q0['answer_index']])
            a2=(q2['options_zh'][q2['answer_index']],q2['options_vi'][q2['answer_index']])
            assert a0==a2,(p2['pack_id'],a0,a2)
            assert q2['options_zh']!=q1['options_zh']
            before_keys.append(q0['answer_index']);after_keys.append(q2['answer_index'])
            unchanged_keys+=q0['answer_index']==q2['answer_index']
            pair.append(q2['answer_index'])
        assert p2['reading']==p2['reading_questions'][0]
    assert before_keys==[k for i in range(44) for k in ((i+1)%5,(i+3)%5)]
    def periods(seq):
        return [lag for lag in range(1,len(seq)//2+1) if seq[lag:]==seq[:-lag]]
    for seq in [after_keys, after_keys[::2], after_keys[1::2], list(zip(after_keys[::2],after_keys[1::2]))]:
        assert not periods(seq),seq
    # Every index occurs, and every new key sequence differs substantially from
    # the old formula. Random occasional repeated positions are legitimate.
    assert 5==len(set(after_keys[::2]))==len(set(after_keys[1::2]))
    assert unchanged_keys<35
    assert len(set((b-a)%5 for a,b in zip(after_keys[::2],after_keys[1::2])))==5
    # Reproducible seed and new content must be invariant across repeated calls.
    p2,_,c2,k2=patch(base,words)
    assert p2==packs and c2==changes and k2==perms
    # Three audited rewrites preserve the expected solution and use whole semantic
    # pieces; salary is an extra synchronization because its source line changed.
    expected={'machine_layout':['这里','共有','三十件','要用的东西','所有工人','都必须好好使用'],
              'language_club':['我以前','连在同学面前','用汉语说一句','都不敢','现在','能讲两分钟了'],
              'online_course':['一方面','我觉得','线上比较方便','另一方面','却希望','有更多机会','练习说话']}
    for key,chunks in expected.items():
        p=idx['ctx_x_'+key+'_011'];orig=next(x for x in base if x['pack_id']==p['pack_id'])
        assert Counter(chunks)==Counter(p['rewrite']['chunks_zh'])
        assert ''.join(chunks)==norm(p['rewrite']['answer_zh'])
        assert p['rewrite']['answer_zh']==orig['rewrite']['answer_zh']
        assert p['rewrite']['grammar_id']==orig['rewrite']['grammar_id']
    return {
      'version':'1.2','total_packs':77,'unchanged_old_packs':33,'new_packs_shuffled':44,
      'new_questions_shuffled':88,'all_options_remapped':True,'original_answers_preserved':True,
      'stable_independent_seed':SEED,'old_period_5_removed':True,'no_exact_repeating_periods':True,
      'old_key_matches':unchanged_keys,'position_counts':[dict(sorted(Counter(after_keys[j::2]).items())) for j in (0,1)],
      'new_key_pairs':[list(x) for x in zip(after_keys[::2],after_keys[1::2])],
      'option_permutations':perms,
      'total_lines':sum(len(p['items']) for p in packs),
      'total_questions':sum(len(p['reading_questions']) for p in packs),
      'hsk4_unique_context':len(hsk4),'remaining_hsk4_ids':sorted(all_hsk4-hsk4),
      'hsk1_4_token_coverage':sum(x['matched_tokens'] for x in details)/sum(x['lexical_tokens'] for x in details),
      'context_min_coverage':min(x['coverage'] for x in details),
      'context_coverage':details,
      'rewrites_fixed':list(expected),'rewrites_synchronized_with_source':['salary_discussion'],
      'content_changes':changes,
      'native_reviewed_count':0,'verification':'Schema, contextual ID/body token coverage, stable pairing and key positions, three rewrite boundaries + salary synchronization. No native or acoustic review.'
    }

def main():
    base=baseline(); words=load(R/'dist/hsk/v11_vocab_master.json')
    packs,pre,changes,perms=patch(base,words)
    audit=validate_all(base,packs,pre,changes,perms,words)
    dump(P/'contexts.json',packs);dump(P/'context_audit.json',audit)
    print('PASS:',audit['total_packs'],'packs;',audit['new_questions_shuffled'],'shuffled questions;',audit['hsk4_unique_context'],'HSK4 IDs; min',round(audit['context_min_coverage']*100,2),'%; global',round(audit['hsk1_4_token_coverage']*100,2),'%')
    print('Answer positions Q1/Q2:',audit['position_counts'],'; old key matches:',audit['old_key_matches'])

if __name__=='__main__':
    main()
