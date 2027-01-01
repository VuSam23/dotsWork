import json
from pathlib import Path
x=json.load(open(str(Path(__file__).resolve().parent/'word_metadata_initial.json')))
keys=[d['id'] for d in json.load(open(str(Path(__file__).resolve().parent/'blind_vi_only.json')))[500:]]
a={d['id']:d for d in json.load(open(str(Path(__file__).resolve().parent.parent/'dist/hsk/vocab_master.json')))}
reg={
 'spoken':['暖和','牌子','难受','日子','师傅','实在','晚安','小伙子','要是','再说','星星','主意'],
 'written':['能否','其次','仍','稍','是否','无','无人','无法','相互','许多','已','以内','阅读','再次','之中','自','最终','愉快','正式','前方','有着','于是','往往','外出','男士','男性','女性','少量','十分','实际上','收听'],
 'workplace':['人员','时间表','填写','试题','收入','时间表','专业','资料','总结','项目','任务','招聘','应聘','面试'],
 'neutral':['确实','所有','同时','尤其','至少','剩','收费','质量']
}
# Avoid register guesses for broadly used terms; these are context, not a register preference.
for term in ['难受','日子','星星','主意']:reg['spoken'].remove(term)
for term in ['前方','外出','男士','男性','女性','少量','十分','实际上','收听','正式','往往','愉快','于是']:reg['written'].remove(term)
for term in ['填写','试题','收入','专业','资料','总结','时间表']:reg['workplace'].remove(term)
# repeated time table no need to assign workplace by default.
reg['workplace']=[t for t in reg['workplace'] if t!='时间表']
r={t:k for k,terms in reg.items() for t in terms}
sep_true={'扫码':'扫了个码（扫 + 宾语 码），可 chèn lượng từ/thể.','上门':'上过门（上 + 宾语 门）， dùng với nghĩa đến tận nơi/thăm.','收费':'收过费、收多少费（收 + 宾语 费）.','约会':'约过会、约了个会（động từ 约 + 宾语 会）；danh từ không xét tách.','转机1':'转过机、转两次机（转 + 宾语 机）, với nghĩa nối chuyến.'}
sep_unc={'签证':'Nghĩa danh từ visa không tách; nghĩa động từ ký/cấp thị thực có thể xuất hiện 签了证 nhưng chưa đủ chắc về tư cách ly hợp cho toàn mục.','入学':'入了学 có thể thấy nhưng mức độ thông dụng và phân loại ly hợp chưa xác định chắc; giữ null.','体检':'Có dạng khẩu ngữ 体个检 nhưng mức chấp nhận trong chuẩn dạy HSK không chắc; giữ null.','作文':'Nghĩa danh từ bài văn không tách; động từ 作文 có cấu trúc cổ/ít dùng, chưa đủ chắc để gán ly hợp toàn mục.'}
note_cat={'spoken':'AI: thiên khẩu ngữ hoặc giao tiếp trực tiếp; vẫn có thể dùng khi viết.','written':'AI: thiên văn viết/trình bày trang trọng hơn cách diễn đạt đời thường; không loại trừ khẩu ngữ.','workplace':'AI: từ hữu ích trong bối cảnh công việc, tổ chức hoặc tuyển dụng; không chỉ giới hạn nơi làm việc.','neutral':'AI: dùng rộng rãi trong nói và viết hoặc sinh hoạt thường ngày, không có căn cứ gán riêng môi trường công việc.'}
out={}; nreg=nsep=0
for k in keys:
 d=dict(x[k]); t=a[k]['entry']; change=[]
 d['needs_review']=list(d['needs_review'])
 if t in r and d['register']!=r[t]:
  d['register']=r[t];d['register_note']=note_cat[r[t]];nreg+=1;change.append('register')
 elif d['register_status']=='auto_checked':
  d['register_note']='AI: chưa thấy ưu thế ngữ vực đủ rõ từ nghĩa và ngữ cảnh hiện có; giữ trung tính, không phải kết luận tần suất ngữ liệu.'
 d['register_status']='ai_reviewed'
 if t in sep_true:
  if d['is_separable']!=True: nsep+=1;change.append('is_separable')
  d['is_separable']=True;d['separable_status']='ai_reviewed';d['separable_note']=sep_true[t].replace('可 chèn','có thể chèn')
  d['needs_review']=[z for z in d['needs_review'] if z!='is_separable']
 elif t in sep_unc:
  d['is_separable']=None;d['separable_status']='needs_review';d['separable_note']=sep_unc[t]
  if 'is_separable' not in d['needs_review']:d['needs_review'].append('is_separable')
 else:
  d['separable_status']='ai_reviewed'
  if d['separable_status']=='ai_reviewed' and d['is_separable'] is False and d['separable_note'].startswith('Theo từ loại'):
   d['separable_note']='AI: đối chiếu từ loại và nghĩa nguồn; mục không được xác định là động từ ly hợp theo cách dùng đang xét.'
 d['native_reviewed']=False
 d['review_status']='needs_review' if d['needs_review'] else 'ai_reviewed'
 d['review_notes']='AI đối chiếu từ loại/nghĩa/ngữ cảnh nguồn; không xác nhận bằng ngữ liệu hay người bản ngữ.'+(' Điều chỉnh: '+', '.join(change)+'.' if change else '')
 out[k]=d
assert len(out)==500
Path(str(Path(__file__).resolve().parent/'metadata_review_second.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('500, changed register',nreg,'changed separability',nsep,'null:',[(a[k]['entry'],k) for k,d in out.items() if d['is_separable'] is None])
