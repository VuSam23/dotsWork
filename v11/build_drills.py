import json
from pathlib import Path
P=Path('v11')
def read(p):return json.loads(Path(p).read_text())
def dump(p,d):Path(p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
legacy=read('v10/contrast_drills.json')
for d in legacy:
 d['accepted_zh']=[d['answer_zh']]
 d['feedback_by_answer']={}
by={d['id']:d for d in legacy}
def variant(id,values,note):
 d=by[id]
 d['accepted_zh']+=values
 for a in values:d['feedback_by_answer'][a]={'status':'variant','message':note}
variant('v10_pair_5',['降低'],'降低开支 có thể dùng với mức chi tiêu; ở đây 减少不必要的开支 tự nhiên hơn khi nhấn bớt khoản không cần thiết.')
variant('v10_pair_26',['仍旧','依然','仍'],'Các từ này đều có nghĩa vẫn tiếp diễn dù mưa.')
by['v10_pair_30']['feedback_by_answer']['信心']={'status':'review','message':'有信心 có thể tạo ý hợp ngữ pháp là có lòng tin, nhưng đề này nhấn 慢慢教 nên 耐心 phù hợp hơn. Không gọi câu tự thân sai.'}
# Corrections and alternatives curated against the original 46 audit prompts, not open-ended AI grading.
rows=read(P/'audit_probes_source.json')
bad={2,4,6,9,25,32,36,39,43}
review={13,35,42}
variants={16,17,22,38,40,44,46}
# These reference expansions retain meaning and target where applicable.
extra={
1:['班长安排我检查这一批货。'],3:['我负责核对数量。'],5:['末班公交车已经开走了，我不得不走回家。'],
6:['chong2'],7:['zhong4'],8:['她不仅会开车，而且会修车。'],9:['我已经报名参加那个课程了。'],
10:['她去年从大学毕业。'],11:['我经常下班后健身。'],12:['医生给小孩子打了一针。'],
14:['出国之前我必须申请签证。'],15:['shu2, chín'],
16:['减少'],18:['我受不了机器整夜的噪音。'],19:[],20:['天气越冷，我们往往到得越早。'],21:['请查看今天上午的订单状态。'],
22:['这次会议是由人事部安排的。'],23:['他很忙，却仍然来帮我。'],24:['将','即将'],
25:['shu3'],26:['tan2'],27:['我们快迟到了，来不及吃早餐。'],28:['请扫码支付。'],29:['因为商店关门了，我只好回家。'],
31:['shēng, chưa chín','shēng, sống','sheng1, sống/chưa chín'],32:['jia3'],33:['sheng3, tỉnh'],
34:['打印机老是出故障。'],36:['我想减少使用手机的时间。'],37:['连新员工都知道怎么做。'],
39:['即使设备坏了，我们也会按时交货。'],40:['我开会从来没有迟到过。','开会我从来没迟到过。'],41:['请稍微把温度调高一点儿。'],
43:['材料还不齐全，所以我还没发。'],45:['我已经把那些旧标签全部扔掉了。'],
46:['要是机器运转正常，我们就开始生产，否则就继续检查。']}
# Additional review status for semantic but off-target responses; explicitly not flagged as wrong.
feedback_notes={
3:'负责 có thể trực tiếp đi với cụm động từ + tân ngữ: 负责检查数量 (phụ trách việc kiểm tra số lượng).',
9:'报名 là động từ ly hợp. Dùng 报名参加 + khóa học, hoặc đưa khóa học lên đầu câu: 那门课我已经报过名了。 Không kéo khóa học làm tân ngữ trực tiếp sau 报名了.',
14:'申请签证 = xin thị thực. Đặt 出国前 ở đầu câu để chỉ thời hạn, 得 (děi) nghĩa là cần/phải.',
15:'熟 shú là chín trong ngữ cảnh nấu ăn, khác 熟悉 (quen thuộc). Trả lời cả âm và nghĩa.',
27:'来不及 + động từ chỉ không còn đủ thời gian làm việc đó; 吃早饭 là ăn sáng.',
28:'扫码付款 = quét mã để trả tiền, có thể thay 付款 bằng 支付 nếu vẫn chỉ thanh toán.'
}
probes=[]
for i,r0 in enumerate(rows,1):
 r={**r0,'note':feedback_notes.get(i,r0['note'])}
 refs=r['reference'].split(' / ')
 acc=list(dict.fromkeys(refs+extra.get(i,[])))
 d={'id':f'v11_probe_{i:02d}','kind':'audit_probe','source_day':int(r['day']),'source_id':r['id'],'focus':r['target'],'prompt_zh':r['prompt'],'answer_zh':refs[0],'accepted_zh':acc,'feedback_by_answer':{},'reason_vi':r['note'],'options':[],'native_reviewed':False,'review_status':'ai_reviewed'}
 attempt=r['attempt']
 if i in bad:
  status='incorrect'
 elif i in review:
  status='review'
 elif i in variants:
  status='variant'
  if attempt not in acc:acc.append(attempt)
 else:
  status='correct' if attempt==refs[0] else 'variant'
  if attempt not in acc:acc.append(attempt)
 d['feedback_by_answer'][attempt]={'status':status,'message':r['note']}
 if i in review:assert attempt not in acc,(i,attempt)
 if i in bad:assert attempt not in acc,(i,attempt)
 d['audit_attempt']=attempt;d['expected_status']=status
 probes.append(d)
assert len(probes)==46 and len({d['id'] for d in probes})==46
dump(P/'drills.json',legacy+probes)
print('PASS: 27 historical drills + 46 new context probes, accepted and review/error feedback separately.')
