import json,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
vocab=json.load(open('../dist/hsk/vocab_master.json'))
byid={x['source_id']:x for x in vocab if x['hsk30_level']==4}
out={}
flagged=[]
backchecks={
 1159: ('他骑电动车上班。','Khớp nội dung, loại xe điện chưa xác định rõ.'),
 1320: ('总的来说，他的汉语很好。','Khớp nghĩa chung; bản dịch không cố giữ kết hợp từ thiếu tự nhiên.'),
 1551: ('她的皮肤很干净。','Khớp nghĩa đen, giữ lại cờ tự nhiên ngôn ngữ.'),
 1569: ('锻炼有助于增强健康。','Khớp ý định về sức khỏe; cấu trúc nguồn cần rà lại.'),
 1667: ('大使馆的工作很忙。','Khớp nếu 使馆 chỉ đại sứ quán; chưa có ngữ cảnh làm rõ.'),
 1702: ('她正在攻读硕士学位。','Khớp ý định; câu gốc hơi gượng.'),
 1904: ('院长正在办公室开会。','Khớp nhưng chưa xác định loại cơ sở.'),
 1951: ('他指着地图给别人指路。','Khớp ý đoán chỉ đường; câu gốc thiếu đối tượng hoặc cách diễn đạt chuẩn.'),
 1990: ('他八点左右到家。','Khớp ý khoảng tám giờ; loại bỏ trạng từ chỉ ước lượng trùng lặp.')
}
for f in sorted(glob.glob('translation_*.txt')):
 for l in open(f,encoding='utf-8'):
  i,sep,translation=l.strip().partition(' ')
  if not sep:continue
  w=byid[int(i)]; assert w['id'] not in out
  translation,flagsep,flag=translation.partition(' || ')
  out[w['id']]={'vi':translation,'review_status':'ai_draft','flags':([flag] if flagsep else [])}
  if flagsep:
   f={'id':w['id'],'zh':w['example']['zh'],'vi':translation,'reason':flag,'back_translation_status':'needs_independent_review','independent_back_translation_required':True}
   if int(i) in backchecks:
    bt,assessment=backchecks[int(i)]
    f.update({'back_translation_zh':bt,'back_translation_assessment':assessment,'back_translation_status':'self_checked_not_blind'})
   flagged.append(f)
json.dump(out,open('example_vi.json','w'),ensure_ascii=False,indent=2)
json.dump(flagged,open('example_vi_flags.json','w'),ensure_ascii=False,indent=2)
print(f'{len(out)}/{len(byid)}, flagged={len(flagged)}')
