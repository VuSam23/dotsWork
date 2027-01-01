import json
from pathlib import Path
p=Path(__file__).resolve().parent
vocab={r['id']:r for r in json.loads((Path(__file__).resolve().parent.parent/'dist/hsk/vocab_master.json').read_text())}
meta=json.loads((p/'word_metadata_initial.json').read_text())
rows=json.loads((p/'blind_vi_only.json').read_text())
# The following are individual AI linguistic judgments, not dictionary or corpus checks.
reg={
7:('neutral','按照 phổ biến trong chỉ dẫn và hội thoại, không riêng nơi làm việc.'),
10:('workplace','办理 thường đi với giấy tờ, thủ tục hành chính.'),
30:('written','便于 là lối diễn đạt trang trọng, thường gặp trong văn bản/hướng dẫn.'),
31:('neutral','标准 dùng rộng trong học tập, sinh hoạt và công việc; ví dụ nói về tiếng Trung chuẩn.'),
39:('written','并且 thiên cách liên kết mệnh đề trong lối trình bày trang trọng.'),
42:('written','不必 trang trọng hơn 不用, thường gặp trong văn bản.'),
43:('written','不便 trang trọng/uyển chuyển hơn 不方便; thường gặp trong thông báo.'),
47:('written','不论 thiên về lối trình bày trang trọng, đối chiếu với 不管 ở khẩu ngữ.'),
53:('spoken','不光 thường dùng khẩu ngữ với nghĩa “không chỉ”.'),
60:('neutral','材料 còn dùng cho nguyên liệu nấu ăn, vật liệu; không riêng công việc.'),
77:('written','乘 khi chỉ đi phương tiện thiên về lối trang trọng, biển báo/thông báo.'),
82:('written','乘坐 thường dùng trong hướng dẫn, thông báo vận tải; khẩu ngữ thường dùng 坐.'),
90:('written','出行 thường gặp trong thông báo, văn bản giao thông.'),
98:('written','此 là đại từ chỉ định thiên văn viết, không riêng trong công việc.'),
99:('written','此次 thiên lối văn bản/thông báo; khẩu ngữ thường dùng 这次.'),
100:('written','此外 là từ nối thiên văn viết, không phải thuật ngữ công việc.'),
101:('written','从此 thường gặp trong văn kể/chuyển đoạn.'),
103:('written','从中 thường gặp trong diễn đạt trang trọng hoặc thuyết minh.'),
122:('spoken','大巴 là cách gọi thông dụng, rút gọn của 大型巴士.'),
123:('written','大大 + động từ thường gặp trong văn bản thuyết minh.'),
124:('spoken','大夫 cách gọi bác sĩ mang sắc thái nói thường ngày.'),
125:('written','大量 thường dùng trong văn bản thay cho 很多.'),
133:('workplace','单位 với nghĩa cơ quan/nơi làm việc thuộc bối cảnh tổ chức, công việc.'),
140:('spoken','到底 trong câu hỏi truy vấn thường gặp ở khẩu ngữ.'),
141:('written','到来 thiên lối văn kể/Thông báo trang trọng hơn 来.'),
151:('written','低于 là cách mô tả so sánh chính thức/trong số liệu.'),
175:('written','对于 thường dùng trong trình bày quan điểm trang trọng; không riêng công việc.'),
179:('neutral','多么 dùng cả cảm thán và văn kể; không có căn cứ ưu tiên một ngữ vực.'),
182:('written','而 là liên từ trang trọng hơn 可是/但是 trong nhiều cấu trúc; cấu trúc 而是 vẫn dùng trong nói.'),
183:('written','儿童 thường gặp trong văn bản/phân loại chính thức, khẩu ngữ thường dùng 孩子.'),
192:('neutral','方面 dùng rộng cho học tập, đời sống và công việc.'),
201:('written','分为 thiên lối phân loại trong văn bản/thuyết minh, khẩu ngữ thường dùng 分成.'),
205:('written','否则 thiên lối trình bày trang trọng, khẩu ngữ thường dùng 要不然.'),
211:('written','父亲 trang trọng hơn cách gọi 爸爸.'),
215:('workplace','负责人 thường chỉ người phụ trách ở tổ chức/công việc.'),
239:('written','高于 thiên lối báo cáo/so sánh số liệu.'),
257:('written','共 dùng với tổng số theo lối trình bày gọn, trang trọng; khẩu ngữ hay dùng 一共.'),
260:('written','购买 trang trọng hơn 买; thường thấy trong văn bản thương mại/hướng dẫn.'),
269:('written','观看 trang trọng hơn 看, hay dùng để giới thiệu hoạt động, sự kiện.'),
271:('neutral','管 có nhiều nghĩa thường ngày, gồm quản lý; không nên gán riêng công việc.'),
285:('written','寒冷 thiên lối văn viết và mô tả khí hậu; khẩu ngữ thường dùng 冷.'),
290:('spoken','好好 thường dùng trong nhắc nhở, lời khuyên trực tiếp.'),
305:('written','换乘 thường gặp trong thông báo/chỉ dẫn giao thông, không riêng công việc.'),
315:('written','获得 thiên cách diễn đạt trang trọng, báo cáo thành tích; khẩu ngữ thường dùng 得到.'),
317:('written','获取 thường gặp trong mô tả chính thức, nhất là thu thập thông tin.'),
328:('neutral','计划 được dùng cả cho việc thường ngày như du lịch; không chuyên ngữ vực công việc.'),
329:('neutral','既然 là liên từ thường dùng trong hội thoại cũng như văn viết.'),
341:('spoken','加油 với nghĩa cổ vũ là khẩu ngữ; nghĩa đổ xăng là trung tính.'),
346:('spoken','价钱 thường dùng trong hỏi giá hằng ngày, đối chiếu 价格 trang trọng hơn.'),
355:('written','将 khi là phó từ chỉ tương lai thiên văn viết/trang trọng, không riêng công việc.'),
357:('written','将要 thiên thông báo/trình bày trang trọng, khẩu ngữ hay dùng 快要/要.'),
373:('written','教师 là cách gọi nghề trang trọng hơn 老师.'),
382:('written','节假日 là cách gộp ngày lễ và ngày nghỉ thường thấy trong văn bản/thông báo.'),
384:('spoken','Trong nghĩa thanh toán tại quán, 结账 thường dùng khi nói; nghĩa quyết toán vẫn thuộc công việc.'),
386:('written','今后 thiên cách trình bày trang trọng hơn 以后.'),
387:('written','仅 là phó từ thiên văn viết, không riêng công việc.'),
389:('written','仅仅 thiên cách diễn đạt trang trọng hơn 只是/就.'),
391:('written','进入 thường gặp trong chỉ dẫn/thông báo; khẩu ngữ thường dùng 进.'),
392:('written','进行 thường dùng trong văn thuyết minh, báo cáo hoạt động.'),
393:('written','禁止 thường gặp trên biển báo/văn bản quy định, không riêng công việc.'),
406:('written','究竟 trong văn trình bày thiên trang trọng hơn 到底; nói vẫn dùng.'),
409:('written','举办 thiên thông báo tổ chức hoạt động/sự kiện.'),
411:('written','举行 thiên thông báo và văn bản sự kiện chính thức.'),
418:('spoken','开玩笑 thường dùng trong giao tiếp thường ngày.'),
437:('neutral','恐怕 cũng thường dùng trong văn viết trang trọng, không ưu tiên riêng khẩu ngữ.'),
443:('written','快速 thường gặp trong mô tả kỹ thuật/kết quả, khẩu ngữ hay dùng 很快.'),
455:('spoken','老家 thiên cách nói đời thường về quê quán, so với 故乡.'),
457:('spoken','老是 là phó từ chỉ tần suất mang sắc thái nói thường ngày.'),
463:('spoken','厉害 dùng khen khả năng/thán phục thường gặp trong lời nói; nghĩa nghiêm trọng trung tính.'),
465:('written','例如 là cách dẫn ví dụ thiên văn viết, khẩu ngữ hay dùng 比如.'),
467:('spoken','俩 là dạng khẩu ngữ của 两个.'),
479:('written','另 chỉ sự lựa chọn khác theo lối gọn, trang trọng hơn 另外.'),
493:('spoken','麻烦 trong cách nhờ vả trực tiếp là khẩu ngữ, các nghĩa khác vẫn trung tính.'),
}
sep={
3:(False,'安检 là dạng rút gọn 安全检查; không tự nhiên tách thành 安了检/安一次检.'),
9:(None,'办公 có cấu tạo động–tân nhưng những dạng tách kiểu 办了公 không đủ phổ biến để xác nhận; cần đối chiếu thêm.'),
27:(False,'笔试 chỉ phương thức thi viết; 笔 là yếu tố chỉ phương thức, không chèn thể/lượng giữa 笔 và 试.'),
62:(True,'参赛 có thể tách theo mẫu 参过赛 (từng dự thi), nhưng thường dùng liền.'),
78:(False,'成功 trong nghĩa thành công thông dụng không tách thành 成了功; dùng 成功了.'),
88:(None,'出口 nhiều nghĩa danh từ/động từ; chưa đủ căn cứ để khẳng định toàn mục có thể tách.'),
137:(None,'导游 chủ yếu là danh từ trong ví dụ; động từ dẫn khách đi tham quan ít dạng tách rõ, cần kiểm tra thêm.'),
145:(True,'登机 có thể tách như 登了机, 登不了机; hình thức tách ít gặp hơn dùng nguyên từ.'),
168:(True,'堵车 có thể tách trong ngữ cảnh 堵了半天车, 堵了一路车.'),
220:(True,'干杯 có dạng 干一杯/干了这杯 khi nâng cốc; động–tân có thể tách.'),
261:(None,'购物 là cấu tạo động–tân nhưng cách tách 购过物/购个物 không đồng đều về độ tự nhiên; chưa đủ căn cứ.'),
283:(None,'害羞 là tính từ theo HSK nhưng có kiểu khẩu ngữ 害什么羞; chưa xác nhận năng suất của các kiểu tách khác hoặc phạm vi mục từ.'),
307:(True,'回信 ở nghĩa động từ tách được như 回了信/回了一封信; nghĩa danh từ “thư hồi âm” không tách.'),
316:(True,'获奖 ở nghĩa đoạt giải tách được như 获过奖/获了奖.'),
341:(True,'加油 nghĩa đổ xăng: 加了油; nghĩa cổ vũ: 加把油.'),
351:(None,'健身 có cách nói khẩu ngữ 健个身, nhưng chưa xác nhận khả năng tách ổn định của từ.'),
363:(True,'降价 có thể tách như 降过价/降了一次价.'),
365:(True,'降温 có thể tách như 降一下温/降不了温.'),
413:(True,'聚餐 có thể tách như 聚了个餐/聚过餐.'),
414:(True,'聚会 động từ có dạng 聚个会; danh từ “buổi gặp mặt” không tách.'),
}
out={}
for i,r in enumerate(rows[:500]):
 k=r['id']; v=vocab[k]; m=meta[k]
 a={'review_status':'ai_reviewed','native_reviewed':False,'external_dictionary_verified':False}
 changes={}
 if i in reg:
  new,note=reg[i]
  changes.update(register=new, register_status='ai_reviewed', register_note=note)
 elif m['register_status']=='auto_checked':
  # Explicitly describe review without implying corpus-backed certainty.
  changes.update(register_status='ai_reviewed',register_note='AI đã đối chiếu mục từ và ví dụ; giữ nhãn trung tính vì chưa thấy căn cứ đủ rõ để ưu tiên khẩu ngữ, văn viết hoặc công việc.')
 if i in sep:
  val,note=sep[i]
  changes.update(is_separable=val,separable_status=('needs_review' if val is None else 'ai_reviewed'),separable_note=note)
 elif m['separable_status']=='auto_checked':
  changes.update(separable_status='ai_reviewed')
 if i in reg and reg[i][0]==m['register'] and m['register_status']=='ai_reviewed':
  pass
 needs=list(m.get('needs_review',[]))
 if i in sep:
  needs=[x for x in needs if x!='is_separable']
  if sep[i][0] is None:needs.append('is_separable')
 changes['needs_review']=needs
 a.update(changes)
 out[k]=a
assert len(out)==500
(p/'metadata_review_first.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(out),'register values changed',sum(r.get('register',meta[k]['register'])!=meta[k]['register'] for k,r in out.items()),'sep values changed',sum(r.get('is_separable',meta[k]['is_separable'])!=meta[k]['is_separable'] for k,r in out.items()))
print('unresolved',[vocab[k]['entry'] for k,r in out.items() if 'is_separable' in r['needs_review']])
