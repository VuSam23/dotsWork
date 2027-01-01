"""Create the v1.1 vocabulary/pronunciation overlays on the immutable v1.0 snapshot.

No network source, no certification of real device speech, no user-learning data.
Reading choices are manually checked in the phrase and matched to the HSK source
reading. The original dataset and earlier review flags are retained.
"""
from pathlib import Path
import json, re, unicodedata

ROOT=Path(__file__).resolve().parent.parent
D=ROOT/'dist'/'hsk'
P=ROOT/'v11'
V={x['id']:x for x in json.loads((D/'v10_vocab_master.json').read_text())}
NEEDS=json.loads((D/'v10_needs_review.json').read_text())
TIER=json.loads((D/'v10_tier2.json').read_text())
BLIND={r['id']:r for r in NEEDS['blind_examples']}

# Each phrase is deliberately disambiguating, with spaces per Chinese syllable
# (machine-checked against the focused Han character). The chosen pinyin is
# the intended source reading, not a report about what TTS emitted.
audio_rows=[
 ('v_hsk25_1001','啊，原来如此','ā yuán lái rú cǐ','ā','Thán từ nhận ra điều gì; ngữ điệu thực vẫn có thể thay đổi.'),
 ('v_hsk25_1534','嗯，可以','ǹg kě yǐ','ǹg','Tiếng đáp đồng ý; cách ghi âm và ngữ điệu có thể khác. Giọng thiết bị chưa được kiểm chứng.'),
 ('v_hsk25_1020','背书包','bēi shū bāo','bēi','Mang trên lưng; không phải bèi như 背课文.'),
 ('v_hsk25_1073','一场比赛','yì chǎng bǐ sài','chǎng','Lượng từ cho trận đấu; không phải cháng như 一场雨.'),
 ('v_hsk25_1078','乘飞机','chéng fēi jī','chéng','Đi bằng máy bay; không phải shèng trong 大乘.'),
 ('v_hsk25_1086','重写作业','chóng xiě zuò yè','chóng','Làm lại/viết lại; khác 重 zhòng nặng.'),
 ('v_hsk25_1960','箱子很重','xiāng zi hěn zhòng','zhòng','Nặng; khác 重 chóng làm lại.'),
 ('v_hsk25_1139','倒水','dào shuǐ','dào','Rót nước; không phải dǎo trong 树倒了.'),
 ('v_hsk25_1112','答对问题','dá duì wèn tí','dá','Trả lời; dā trong 答应 là nghĩa khác.'),
 ('v_hsk25_1688','煮熟的鸡蛋','zhǔ shú de jī dàn','shú','Nghĩa chín. HSK có shú/shóu; cụm luyện ưu tiên shú, không phủ nhận biến thể shóu.'),
 ('v_hsk25_1818','一滴血','yì dī xiě','xiě','Một giọt máu (cách đọc nguồn HSK); 血液 xuèyè là cụm khác, xiě/xuè còn cần đối chiếu âm thực.'),
 ('v_hsk25_1794','鲜鱼','xiān yú','xiān','Cá tươi; không phải xiǎn trong 鲜为人知.'),
 ('v_hsk25_1579','能力很强','néng lì hěn qiáng','qiáng','Có năng lực mạnh; qiǎng trong 勉强, jiàng trong 倔强.'),
 ('v_hsk25_1538','弄明白','nòng míng bai','nòng','Làm cho hiểu rõ; không phải lòng nghĩa ngõ trong 弄堂.'),
 ('v_hsk25_1356','会议将结束','huì yì jiāng jié shù','jiāng','Chỉ tương lai; không phải jiàng trong 将领.'),
 ('v_hsk25_1220','衣服干了','yī fu gān le','gān','Quần áo khô; không phải gàn trong 干活儿.'),
 ('v_hsk25_1691','人数','rén shù','shù','Số người; không phải shǔ trong 数一数.'),
 ('v_hsk25_1718','弹钢琴','tán gāng qín','tán','Chơi đàn; không phải dàn trong 子弹.'),
 ('v_hsk25_1472','量体温','liáng tǐ wēn','liáng','Đo thân nhiệt; không phải liàng trong 数量.'),
 ('v_hsk25_1345','假货','jiǎ huò','jiǎ','Hàng giả; không phải jià trong 假期.'),
 ('v_hsk25_1650','一个省','yí ge shěng','shěng','Một tỉnh theo nghĩa danh từ của mục HSK; không phải xǐng trong 反省.'),
 ('v_hsk25_1924','着凉','zháo liáng','zháo','Bị lạnh; không phải zhe trong 站着 hay zhuó trong 着手.'),
]
audio={}
for id,zh,pinyin,reading,note in audio_rows:
 w=V[id]; focus=w['hanzi']; chars=re.findall(r'[\u3400-\u9fff]',zh); syllables=pinyin.split()
 assert len(focus)==1 and chars.count(focus)==1,(id,zh)
 assert len(chars)==len(syllables) and syllables[chars.index(focus)]==reading,(id,pinyin)
 assert unicodedata.normalize('NFC',reading) in w['pinyin'].split('/'),(id,reading,w['pinyin'])
 audio[id]={'zh':zh,'pinyin':pinyin,'focus':focus,'reading':reading,'focus_index':chars.index(focus),'note_vi':note,'source':'v1.1 AI disambiguating context checked against HSK source and tier2','native_reviewed':False,'verified_audio':False}
assert len(audio)==22 and audio['v_hsk25_1086']['zh']!=audio['v_hsk25_1960']['zh']

# All 32 source-pattern/lexical-unresolved IDs established by the audit.
# Other words remain governed by generic lexical/HSK labels.
tone={}
fee_note='Đề cương HSK dùng fèiyong (yong thanh nhẹ). Dạng từ điển CC-CEDICT tham chiếu là fèiyòng (yòng thanh 4). Giữ cách ghi nguồn, chưa chốt chuẩn đọc hoặc âm thiết bị; không coi 4/5 là thanh gốc đã xác nhận.'
def specific_note(w,r):
 id=w['id']; char=w['hanzi']; py=w['pinyin']; s=r.get('sandhi',{})
 if id=='v_hsk25_1200':return fee_note
 if id=='v_hsk25_1534':return '嗯 là thán từ; nguồn HSK ghi ǹg. Không có ứng viên thanh gốc khớp trong dữ liệu ghép, và ngữ điệu phụ thuộc ý đáp. Không suy ra thanh của mọi tiếng 嗯.'
 if id=='v_hsk25_1818':return 'Nguồn HSK ghi xiě. 血 trong hợp từ như 血液 thường đọc xuè; dữ liệu ghép chưa xác nhận thanh gốc của mục này. Cụm phát âm chỉ phục vụ ngữ cảnh.'
 if id=='v_hsk25_1290':return 'HSK ghi hǎochù. Từ điển tham chiếu có ứng viên 3/3 và 3/5; dữ liệu chưa chốt thanh gốc theo mục HSK, không tùy ý chọn.'
 if id=='v_hsk25_1684':return 'HSK ghi shòubuliǎo, bu nhẹ; nguồn từ điển có bù thanh 4 trong dạng ghi tham chiếu. Trong bổ ngữ khả năng, bu thường đọc nhẹ; câu ví dụ có phiên âm khác, chưa xác minh âm thực.'
 if id=='v_hsk25_1450':return 'HSK ghi láibují với bu nhẹ, từ điển tham chiếu cũng có 2/5/2; 不 trong bổ ngữ khả năng thường nhẹ. Câu ví dụ có bù, không quy kết các biến thể là một âm đã được xác minh.'
 if id=='v_hsk25_1051':return 'HSK ghi bùdébù khi đọc riêng; 不 thứ hai có thể đổi bú trước thanh 4 của từ theo sau, ví dụ 不得不放弃. Thanh thực phụ thuộc cụm; không coi mẫu đọc riêng là bất biến.'
 if char.startswith('不'):
  rules={x.get('rule') for x in s.get('rule_checks',[])}
  if 'bu_before_tone_4' in rules: return '不 có thanh gốc bù (4); trước âm thanh 4 trong cùng cụm thường đổi bú (2). Mẫu nguồn HSK đã ghi dạng sau biến điệu, khác thanh gốc tham chiếu.'
  return '不 có thanh gốc bù (4); thông thường giữ bù trước thanh 1/2/3, đổi bú trước thanh 4 khi cùng cụm. Không chốt âm thực từ cách ghi pinyin đơn lẻ.'
 if char.startswith('一'):
  return '一 có thanh gốc yī (1). Khi đứng trong cụm thường đọc yí trước thanh 4, yì trước thanh 1/2/3; số thứ tự, nhấn mạnh hoặc ngữ cảnh khác có thể giữ yī. Dạng nguồn ở đây đã ghi biến điệu.'
 return f'Đề cương ghi {py}; dữ liệu từ điển còn ứng viên hoặc cách ghi thanh khác. Không đổi dạng nguồn hoặc gắn nhãn thanh gốc đã xác nhận khi chưa có đối chiếu độc lập.'
for w in V.values():
 t=w.get('tone_data')
 if not t or t.get('lexical_tone_pattern') is not None or t.get('tone_pattern') is None:continue
 r=t['readings'][0];s=r.get('sandhi',{})
 tone[w['id']]={'source_pattern':t['tone_pattern'],'source_pinyin':t['source_pinyin'],'dictionary_pattern':r.get('dictionary_tone_pattern'),'dictionary_candidates':r.get('dictionary_tone_candidates',[]),'lexical_pattern':None,'lexical_status':'unresolved','sandhi_pattern':s.get('conditional_candidate_tone_pattern'),'sandhi_verified':False,'note_vi':specific_note(w,r),'source':r.get('basis'),'native_reviewed':False}
assert len(tone)==32,len(tone)

# Exact v1.1 requested examples: one English metadata sync and twelve VN
# nuance fixes. Chinese/pinyin are retained except where the previous v1.0
# correction already had an updated Chinese sentence.
changes={
'v_hsk25_1363':{'en':'We need to reduce how often we use our phones.','note_vi':'Đồng bộ nghĩa tiếng Anh của ví dụ v1.0 về giảm tần suất 使用频率, không còn nói giảm thời lượng 使用时间.'},
'v_hsk25_1643':{'vi':'Đi tàu hỏa cần mang theo thẻ căn cước.','note_vi':'身份证 là thẻ/giấy chứng minh danh tính cụ thể, không phải mọi giấy tờ tùy thân.'},
'v_hsk25_1899':{'vi':'Trước giờ học, hãy học trước bài khóa.','note_vi':'预习 là đọc/học trước nội dung, không chỉ chuẩn bị tài liệu.'},
'v_hsk25_1910':{'vi':'Đây là tháng tốt nhất trong năm.','note_vi':'最好 là tốt nhất, không mặc nhiên là đẹp nhất (最美).'},
'v_hsk25_1794':{'vi':'Món canh cá này có vị tươi ngon, đậm đà tự nhiên.','note_vi':'鲜 trong món ăn chỉ vị tươi ngon/umami, không nhất thiết ngọt như đường (甜).'},
'v_hsk25_1541':{'vi':'Thỉnh thoảng anh ấy đến rạp xem phim.','note_vi':'Giữ nghĩa 看电影 (xem phim), không chỉ đến rạp.'},
'v_hsk25_1827':{'vi':'Mới sáu giờ sáng anh ấy đã tỉnh giấc.','note_vi':'就 thể hiện sắc thái sớm/đã ngay từ sáu giờ.'},
'v_hsk25_1469':{'vi':'Anh ấy bận đến mức ngay cả cơm cũng không ăn.','note_vi':'Giữ nhấn mạnh 连…都… và trạng thái/khái quát 不吃, không tự chuyển thành 没吃.'},
'v_hsk25_1383':{'vi':'Vào những ngày lễ và ngày nghỉ, mọi người thích đi chơi.','note_vi':'节假日 gồm ngày lễ và ngày nghỉ; 出游 không nhất thiết đi xa.'},
'v_hsk25_1047':{'vi':'Món đồ này rất tốt, chỉ có điều quá đắt.','note_vi':'件衣服 chỉ một món quần áo, không mặc nhiên là một bộ (套衣服).'},
'v_hsk25_1121':{'vi':'Món đồ này đã được giảm giá.','note_vi':'件衣服 không đồng nghĩa bộ quần áo; 了 đánh dấu việc giảm giá đã diễn ra.'},
'v_hsk25_1254':{'vi':'Nơi này cách nhà ga hoặc bến xe năm ki-lô-mét.','note_vi':'车站 chỉ ga/bến nói chung, không khẳng định là bến xe ô tô.'},
'v_hsk25_1283':{'vi':'Trong đại dương có rất nhiều động vật.','note_vi':'很多动物 là nhiều động vật, không khẳng định nhiều loài (很多种动物).'},
}
examples={}
for id,c in changes.items():
 w=V[id];d=w['example']
 old={key:d.get(key) for key in ('zh','pinyin','en','vi','source')}
 examples[id]={**c,'expected_zh':d['zh'],'expected_pinyin':d['pinyin'],'previous':old,'source':'v1.1 AI correction, v1.0 example retained as provenance','review_status':'ai_corrected_v11','auto_checked':True,'native_reviewed':False}
translation_ids=sorted(id for id,x in examples.items() if 'vi' in x)
assert len(translation_ids)==12 and all(id in BLIND for id in translation_ids)
fee=V['v_hsk25_1200']['tier2']
tier2_corrections={
'v_hsk25_1200':{'pronunciation_vi':fee_note,'vn_trap':fee['vn_trap']+' '+fee_note,'previous':{'vn_trap':fee['vn_trap']},'source':'HSK 3.0 source pinyin and CC-CEDICT reference in v09 tone_data','review_status':'ai_corrected_v11','native_reviewed':False}
}
patch={'schema':1,'audio_by_id':audio,'tone_by_id':tone,'example_corrections':examples,'resolved_translation_ids':translation_ids,'tier2_corrections':tier2_corrections,'source_note':'AI-authored contexts/translation corrections; original v1.0 datasets, IDs and review records retained. No native verification or measured TTS audio.'}
(P/'vocab_patch.json').write_text(json.dumps(patch,ensure_ascii=False,indent=2)+'\n')
print(f"v1.1 vocabulary overlay: {len(audio)} reading contexts, {len(tone)} tone labels, {len(examples)} examples ({len(translation_ids)} Vietnamese, 1 English), {len(tier2_corrections)} pronunciation note.")
