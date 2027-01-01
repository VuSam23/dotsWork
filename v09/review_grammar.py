import json,pathlib,re,unicodedata,copy
from jsonschema import Draft202012Validator
root=pathlib.Path(__file__).resolve().parent.parent
out=pathlib.Path(__file__).resolve().parent
rows=json.loads((out/'grammar_v05_baseline.json').read_text())
ex=json.loads((root/'v05/grammar_ex.json').read_text())
old_ex=copy.deepcopy(ex)
changes={
'392_02':{'formula':'各 + N / 各 + lượng từ + N / 各位 + （người được xưng gọi） / 各种 + N / 任何 + N / 此 + N','when_to_use':'各 phân phối về từng thành viên; 各位 xưng gọi nhiều người một cách lịch sự; 各种 chỉ nhiều loại; 任何 bao quát bất kỳ thành viên nào; 此 chỉ đối tượng này, thiên văn viết. Ví dụ: 各部门都准备好了; 各位请坐; 各种办法; 任何人都可以参加; 此事.'},
'392_06':{'formula':'十分/更加/稍/稍微 + mức độ hoặc vị ngữ; 尤其 + phần được nhấn; 多么 + tính từ/vị ngữ cảm thán','when_to_use':'十分 nhấn độ cao; 更加 so sánh mức độ; 稍 và 稍微 làm nhẹ; 尤其 chọn một trường hợp đặc biệt; 多么 nhấn cảm thán. Ví dụ: 十分重要；更加方便；稍等；稍微小一点儿；尤其喜欢游泳；多么漂亮啊！'},
'392_08':{'contrast_pair':{'wrong_zh':'会议昨天将要结束了。','right_zh':'会议昨天已经结束了。','why_vi':'Trong ngữ cảnh xác nhận cuộc họp thực tế đã kết thúc hôm qua, dùng 已经. Câu với 将要 có thể xuất hiện khi kể từ góc nhìn quá khứ rằng sắp kết thúc, nhưng không khẳng định đã kết thúc.'}},
'392_11':{'contrast_pair':{'wrong_zh':'他很忙，却他来帮我了。','right_zh':'他很忙，他却来帮我了。','why_vi':'Khi dùng 却 làm phó từ với chủ ngữ hiện rõ ở vế sau, đặt 却 sau chủ ngữ; nếu cùng chủ ngữ có thể viết 却来帮我了.'}},
'392_13':{'formula':'才/就/并/还/竟然/正好/千万/确实/只好/差点儿 + vị ngữ; 究竟/到底 + phần nghi vấn; 难道 + mệnh đề nghi vấn','vn_trap':'Đây là nhóm nhiều phó từ, không đồng nghĩa và không thay thế tự do. 只好 = đành phải, không phải 最好; 千万 đặt trước điều nhắc nhở (千万别…); 究竟、到底 thường nhấn truy hỏi. Các nghĩa có số thứ tự 才4、就5、并1、还4 trong bảng cần đối chiếu từ loại/nghĩa riêng.'},
'392_14':{'formula':'自/由 + mốc/địa điểm; 当 + sự việc/thời gian + （时）; 随着 + diễn biến; 等 + sự việc + （再/就）+ kết quả','vn_trap':'随着 thường mở đầu một diễn biến có tác động sang vế chính. Đừng dùng để thay 以后 trước một mốc giờ; 等 ở mẫu chờ một sự kiện còn có cách phân tích là động từ/liên kết thời gian tùy ngữ cảnh.'},
'392_19':{'contrast_pair':{'wrong_zh':'这个房间与宽敞与明亮。','right_zh':'这个房间宽敞而明亮。','why_vi':'而 nối hai tính chất trong mẫu này. 与 có thể nối danh từ/cụm đồng chức năng, nhưng không dùng lặp 与…与… như cặp vừa…vừa… ở trước hai tính từ.'}},
'392_20':{'vn_trap':'Mỗi liên từ dẫn một quan hệ khác nhau: 因此 nêu kết quả, 由于 giới thiệu nguyên nhân; 既然 nêu tiền đề được thừa nhận; 要是 nêu giả định; 不仅/不光 thường cần vế bổ sung như 还. Không hoán đổi các nhóm.'},
'392_21':{'when_to_use':'等 đứng sau mục liệt kê như 米、面等食品; 者 tạo danh từ chỉ người như 参赛者; 之 nối thành phần định ngữ trong lối viết như 成功之路; 就是 dùng để nhấn/giải thích như 就是他. Cần lưu ý 就是 có nhiều phân tích từ loại theo ngữ cảnh, không đồng nhất chức năng trợ từ với hệ từ/lời giải thích.'},
'392_23':{'contrast_pair':{'wrong_zh':'我搬了一箱大书。','right_zh':'我搬了一大箱书。','why_vi':'Cả hai đều có thể đúng nhưng khác phạm vi bổ nghĩa: 一箱大书 là một thùng sách khổ lớn; 一大箱书 là một thùng lớn đầy sách. Mục đích ở đây là nói quy mô thùng, nên dùng câu sau.'}},
'392_24':{'contrast_pair':{'wrong_zh':'他一意一心地学中文。','right_zh':'他一心一意地学中文。','why_vi':'一心一意 là trật tự thành ngữ thông dụng. Dạng đảo không phải cách học chuẩn của cụm này, dù có thể gặp biến thể văn chương.'}},
'392_25':{'contrast_pair':{'wrong_zh':'孩子过着无虑无忧的生活。','right_zh':'孩子过着无忧无虑的生活。','why_vi':'无忧无虑 là trật tự dùng phổ biến; câu đầu là biến thể ít điển hình chứ không phải lỗi logic bắt buộc. Học cụm cố định chuẩn thông dụng.'}},
'392_26':{'contrast_pair':{'wrong_zh':'他们一路有笑有说。','right_zh':'他们一路有说有笑。','why_vi':'有说有笑 là cụm quen dùng để diễn tả vừa nói vừa cười. Dạng đảo có thể hiểu được nhưng không phải thứ tự chuẩn cần ghi nhớ.'}},
'392_29':{'when_to_use':'Nêu khả năng chưa chắc, giống biết đâu/có khi. Khác 说不清、说不上来 nói không thể giải thích rõ hoặc không biết diễn đạt thế nào.'},
'392_31':{'contrast_pair':{'wrong_zh':'明天休息，是就说明天不用上班。','right_zh':'明天休息，就是说我们不用上班。','why_vi':'就是说/这就是说 là cụm nối lời giải thích. Không đảo 就是 thành 是就 khi muốn dùng đúng mẫu này.'}},
'393_03':{'formula':'S + （可）+ 够 + tính từ/cụm biểu thị mức độ + 的','vn_trap':'够 + Adj có thể tự đứng với nghĩa đủ; 够…的 là lời đánh giá mức độ mạnh trong khẩu ngữ. Không phải kiểu nào cũng bắt buộc có 的 nếu cấu trúc/ý nghĩa đổi.'},
'393_07':{'formula':'（S +）为了 + mục tiêu + 而 + hành động','vn_trap':'Phân biệt mục đích (为了) với nguyên nhân (因为/由于). Mẫu dùng 而 thường gắn động từ vào một chủ thể đã rõ; có thể dùng 为了…，S… không cần 而 khi cấu trúc là hai vế.'},
'393_10':{'contrast_pair':{'wrong_zh':'工作是生活，生活是工作。','right_zh':'工作是工作，生活是生活。','why_vi':'Câu đầu không nhất thiết sai ngữ pháp nhưng khẳng định đồng nhất hai phạm trù. Khi muốn nói hai phạm trù tách biệt, lặp chính X và Y như câu sau.'}},
'393_14':{'vn_trap':'你的 ở mẫu này chỉ việc của bạn, không nhất thiết có danh từ sở hữu đứng sau. Cách nói có thể khá trực tiếp; dùng với người thân hoặc ngữ cảnh phù hợp.'},
'393_15':{'contrast_pair':{'wrong_zh':'叫你等，你等就，别着急。','right_zh':'叫你等，你就等，别着急。','why_vi':'Trong vế đáp ứng yêu cầu, 就 đứng trước động từ lặp để chỉ thực hiện theo lời bảo.'}},
'393_16':{'contrast_pair':{'wrong_zh':'我说什么也得不完成任务。','right_zh':'我说什么也得完成任务。','why_vi':'Nếu ý định là quyết tâm hoàn thành, không phủ định động từ sau 得. Câu có 不 đổi nghĩa sang không hoàn thành, mâu thuẫn với mục tiêu.'}},
'393_17':{'vn_trap':'Trong mẫu nhượng bộ khẩu ngữ, lặp cùng một X; 点儿 giảm mức độ. Dùng 吧 làm lời chấp nhận nhẹ, không dùng để áp đặt sự việc nguy hiểm.'},
'393_18':{'when_to_use':'Thừa nhận một đặc điểm bằng X是X, thường mở đầu nhận xét nhượng bộ, theo sau có lời bổ sung hoặc sự đối lập; trong hội thoại có thể thừa nhận rồi ngừng nếu đã rõ phần sau.'},
'393_19':{'formula':'Adj/V tâm lý + 死了; Adj/V + 得 + 厉害','vn_trap':'死了 thường là cường điệu trong khẩu ngữ; có trường hợp chết thật tùy ngữ cảnh. Dùng 得厉害 khi 厉害 làm bổ ngữ mức độ. Không ghép cả hai cách vô cớ.'},
'393_23':{'formula':'S + 把 + O xác định + VV / V一V / V了V','when_to_use':'Nêu xử lý/tiến hành đối với đối tượng cụ thể, thường qua động tác ngắn hoặc thử. Các dạng lặp tùy động từ; không áp dụng V一V máy móc cho mọi động từ nhiều âm tiết.'},
'393_24':{'vn_trap':'把 dẫn đối tượng thường xác định hoặc đã biết. Dạng chỉ V了 không hợp mọi động từ; phải đủ thông tin xử lý/hoàn thành như 扔了、卖了. 不/没 thường đứng trước 把.'},
'393_25':{'formula':'S + 把 + O + V + （了） + bổ ngữ số lần/thời lượng','vn_trap':'Đặt lượng bổ ngữ sau V. Khi dùng số lần, phân biệt 遍 (trọn lượt có đầu cuối) và 次 (lần) theo ngữ cảnh; thời lượng không phải lượng từ đếm vật.'},
'393_27':{'vn_trap':'叫/让 cũng có nghĩa sai khiến, cho phép; phải xem chủ ngữ chịu tác động hay chủ động gây tác động. Câu bị động khẩu ngữ thường có tác nhân sau 叫/让 và thông tin kết quả.'},
'393_28':{'when_to_use':'Tân ngữ chỉ người cũng là chủ thể của VP nói nguyên nhân khen/chê; có thể dùng cấu trúc rõ hơn với 因为 nếu cần. Trong nhiều ngữ cảnh phân tích VP là nội dung đánh giá, không cần buộc người học một nhãn phân tích cú pháp duy nhất.'},
'394_03':{'vn_trap':'Phủ định kép có thể khẳng định, nhấn bất đắc dĩ hoặc sắc thái uyển chuyển. 不得不 = buộc phải; 不能不 = không thể không; 不是不… thường là thừa nhận giảm nhẹ. Không ấn định hai 不 ở mọi cấu trúc đều khử nhau.'},
'394_06':{'contrast_pair':{'wrong_zh':'一方面价格低，第二方面质量也好。','right_zh':'一方面价格低，另一方面质量也好。','why_vi':'Câu đầu có thể hiểu nhưng không giữ cặp hai phương diện cố định. Dùng 一方面…另一方面… để hai vế cân xứng.'}},
'394_07':{'when_to_use':'Sắp xếp luận điểm, yếu tố ưu tiên hoặc trình tự trình bày. 其次 cũng có thể chỉ bước kế tiếp trong một số trình tự trình bày; 然后 thường tự nhiên hơn khi kể sự kiện xảy ra theo thời gian.'},
'394_09':{'contrast_pair':{'wrong_zh':'外面下雨了，于是因为我们改了计划。','right_zh':'外面下雨了，于是我们改了计划。','why_vi':'于是 nêu sự việc tiếp theo có quan hệ kết quả; không đặt 因为 sau 于是 khi vế sau là hệ quả chứ không phải nguyên nhân.'}},
'394_10':{'contrast_pair':{'wrong_zh':'他会用中文写报告，甚至只会认几个汉字。','right_zh':'他会用中文聊天，甚至会用中文写报告。','why_vi':'Trong ngữ cảnh tăng tiến về năng lực, vế sau phải mạnh hoặc ngoài dự kiến; chỉ biết vài chữ không hợp nếu đã viết báo cáo. Câu sau nêu mức độ cao hơn.'}},
'394_12':{'contrast_pair':{'wrong_zh':'天气很好，并且我们并不想出门。','right_zh':'天气很好，并且空气也很清新。','why_vi':'并且 thường bổ sung thông tin cùng hướng; câu đầu có thể đúng ngữ pháp trong ngữ cảnh khác, nhưng khi muốn nói trái kỳ vọng như trời đẹp mà không đi, 可是/却 tự nhiên hơn.'}},
'394_14':{'contrast_pair':{'wrong_zh':'他上班不是坐地铁，而且骑车。','right_zh':'他上班不是坐地铁，就是骑车。','why_vi':'Nếu muốn nêu hai khả năng thay thế nhau, dùng 就是 ở vế sau; 而且 chỉ bổ sung/tăng tiến chứ không biểu thị lựa chọn.'}},
'394_16':{'contrast_pair':{'wrong_zh':'价格降低了，因此顾客并没有增加。','right_zh':'价格降低了，然而顾客并没有增加。','why_vi':'Khi ý định là giảm giá nhưng khách không tăng trái dự kiến, 然而 hợp ngữ nghĩa; 因此 lại khẳng định nguyên nhân-kết quả, có thể dùng trong ngữ cảnh giải thích khác.'}},
'394_19':{'contrast_pair':{'wrong_zh':'快一点儿，否则不然就迟到了。','right_zh':'快一点儿，否则我们就要迟到了。','why_vi':'否则 và 不然 đều mang nghĩa nếu không; không cần lặp hai từ có cùng chức năng. Câu sau rõ và tự nhiên hơn.'}},
'394_21':{'contrast_pair':{'wrong_zh':'要是下雨，就坐车，否则也坐车。','right_zh':'要是下雨，我们就坐车，否则就走路。','why_vi':'Câu đầu không sai cấu trúc nhưng mất tác dụng phân nhánh vì hai kết quả giống nhau. Nếu mục đích là chọn cách đi khác nhau theo thời tiết, dùng hai kết quả khác nhau.'}},
'394_24':{'contrast_pair':{'wrong_zh':'要是你决定了，就努力去做吧。','right_zh':'既然你已经决定了，就努力去做吧。','why_vi':'Cả hai đúng về ngữ pháp nhưng khác tiền đề: 要是 giả định việc quyết định còn chưa chắc; 既然 dùng nếu đã biết và chấp nhận rằng người đó quyết định rồi.'}},
'394_25':{'formula':'（由于）+ nguyên nhân，S + 因此 + kết quả; 因此 + mệnh đề nếu chủ ngữ đặt sau phù hợp','vn_trap':'由于 giới thiệu nguyên nhân; 因此 dẫn kết quả, thường đứng trước vị ngữ hoặc đầu vế. Có thể lược một từ nối nếu quan hệ vẫn rõ.'},
'394_28':{'formula':'（điều kiện/hoàn cảnh rút gọn）VP + （đáp ứng/hệ quả）VP, không có từ nối-hiệu dấu quan hệ','when_to_use':'Câu ghép rút gọn không dùng liên từ, quan hệ tương ứng, điều kiện hay thời gian suy ra từ ngữ cảnh. Ví dụ: 有事找我 (có việc thì tìm tôi), 想家打电话 (nhớ nhà thì gọi điện).','vn_trap':'Không lược tùy tiện chủ ngữ hoặc thành phần thiết yếu khi quan hệ không rõ; đôi khi dùng dạng đầy đủ 有事就找我 để tránh mơ hồ. 無标记 không nghĩa là cấm dấu phẩy trong mọi ngữ cảnh.','contrast_pair':{'wrong_zh':'有事找。','right_zh':'有事找我。','why_vi':'Trong ngữ cảnh muốn mời người kia liên hệ chính mình khi có việc, phải giữ 我 là đối tượng của 找. Có thể lược 就 vì điều kiện và hành động đã rõ.'}},
'394_30':{'formula':'số tròn thích hợp + 来 + lượng từ + N; một số đơn vị đo còn có số + lượng từ + 来 + tính chất','vn_trap':'来 báo xấp xỉ, thường sau hàng chục/hàng trăm tròn như 十来个、三十来块, hoặc sau đơn vị đo trong một số biểu thức như 三米来长. Không ấn định các số lẻ khác đều sai tuyệt đối; sắc thái vùng/ngữ cảnh có thể khác.'},
'394_32':{'contrast_pair':{'wrong_zh':'一分之三的员工通过了考试。','right_zh':'三分之一的员工通过了考试。','why_vi':'Nếu ý là một phần ba nhân viên thì mẫu số phải trước tử số: 三分之一 = 1/3. 一分之三 = 3/1, không khớp ý và không hợp nếu nói tỷ lệ người đỗ trong một nhóm.'}},
}
def lesson_key(g):
    return g['id'].replace('g_hsk4_2025_p','')
def by_id(k):
    return k if k.startswith('g_') else 'g_hsk4_2025_p'+k
flags={
'392_02':'Nhóm danh từ chỉ định có nhiều cách dùng cụ thể; độ phủ từng nghĩa phụ thuộc bài mở rộng.',
'392_08':'HSK liệt kê cả phó từ riêng và dạng có nhiều phân tích; 将要 ở góc nhìn quá khứ có thể đúng ngữ cảnh; cần người duyệt phân biệt tất cả nghĩa thời.',
'392_13':'Nhóm 13 mục có số hiệu homograph trong nguồn, chưa tách theo mục từ chính thức; cần giảng riêng nghĩa 才4、就5、并1、还4.',
'392_14':'等1/由1 có thể phân tích khác theo ngữ cảnh; cần đối chiếu phân loại chi tiết.',
'392_15':'将、由2、叫、让 phân loại đa chức năng; cần đối chiếu cách phân loại giới từ/cấu trúc bị động.',
'392_19':'而/与 có nhiều cách nối khác nhau; cần duyệt cụ thể theo ngữ cảnh.',
'392_20':'Nhóm 13 liên từ bao quát nhưng chưa đủ bài tập tách từng liên từ và số hiệu đa nghĩa.',
'392_21':'就是 có nhiều chức năng cú pháp, ví dụ hiện chỉ minh họa một số cách dùng; cần đối chiếu đúng số hiệu trong nguồn.',
'392_23':'Cặp đối chiếu đều có thể đúng, khác phạm vi bổ nghĩa; label ngữ cảnh cần hiển thị rõ.',
'392_24':'Thành ngữ biến thể có thể gặp; dùng cụm chuẩn thông dụng, không phủ định mọi biến thể.',
'392_25':'Thành ngữ biến thể có thể gặp; dùng cụm chuẩn thông dụng.',
'392_26':'Thành ngữ biến thể có thể gặp; dùng cụm chuẩn thông dụng.',
'393_03':'够…的 có sắc thái khẩu ngữ; điều kiện dùng với VP cần thêm ngữ cảnh.',
'393_10':'Cặp đối chiếu đều đúng ngữ pháp, khác nghĩa theo ngữ cảnh.',
'393_28':'Cấu trúc 表扬/批评 + NP + VP có thể phân tích theo nhiều trường phái ngữ pháp; ví dụ dùng ngữ cảnh rõ.',
'394_06':'Câu đầu có thể chấp nhận, khác tính quy ước đối xứng của mẫu.',
'394_12':'并且 có thể nối các thông tin không đối lập trực tiếp; lỗi phụ thuộc ý định truyền đạt.',
'394_16':'Hai từ nối khác quan hệ; câu đầu có thể hợp nếu nguyên nhân thực sự dẫn đến hệ quả.',
'394_21':'Câu đầu đúng ngữ pháp, không thực hiện chức năng hai nhánh khác nhau.',
'394_24':'Cả hai câu đúng ngữ pháp; khác tiền đề giả định hay sự thật.',
'394_28':'Phân loại câu rút gọn và ranh giới ngữ dụng cần đối chiếu bản ngữ/giáo viên.',
'394_30':'Độ tự nhiên của số + 来 phụ thuộc loại số và khu vực; không bác bỏ tuyệt đối.',
'394_32':'Đối chiếu sai nghĩa tỷ lệ, không phải phân số 3/1 sai cú pháp.',
}
for page,n in [(392,31),(393,30),(394,32)]:
    lines=(out/f'listen_{page}.txt').read_text().splitlines()
    assert len(lines)==n
    for i,l in enumerate(lines,1):
        zh,vi=l.split('|')
        ex[f'g_hsk4_2025_p{page}_{i:02}']['listening']={'text_zh':zh,'reference_vi':vi}
ex['g_jishi_ye_01']['listening']={'text_zh':'即使客户改变要求，我们也会认真处理。','reference_vi':'Cho dù khách hàng thay đổi yêu cầu, chúng tôi vẫn sẽ xử lý nghiêm túc.'}
def listen(k,zh,vi):ex[by_id(k)]['listening']={'text_zh':zh,'reference_vi':vi}
def production(k,zh,vi):ex[by_id(k)]['production']={'reference_zh':zh,'prompt_vi':vi}
listen('392_21','桌上有苹果、香蕉等水果。','Trên bàn có các loại trái cây như táo, chuối.')
listen('392_22','啊，原来你也会说中文！','A, thì ra bạn cũng biết nói tiếng Trung!')
listen('394_01','我觉得坐公交车不如骑车快。','Tôi thấy đi xe buýt không nhanh bằng đi xe đạp.')
listen('394_08','首先把杯子洗干净，然后再倒茶。','Trước hết rửa cốc cho sạch, sau đó mới rót trà.')
listen('394_32','这瓶饮料一点五升，够我们四个人喝了。','Chai đồ uống này có một lít rưỡi, đủ để bốn người chúng ta uống.')
production('392_04','他们准备了一桌子菜。','Họ chuẩn bị một bàn đầy món ăn.')
production('392_19','她的解释简短而清楚。','Lời giải thích của cô ấy ngắn gọn mà rõ ràng.')
production('392_26','他说话有条有理。','Anh ấy nói chuyện rất mạch lạc.')
production('393_04','拿我学中文的经历来说，坚持每天练习很重要。','Lấy kinh nghiệm học tiếng Trung của tôi mà nói, kiên trì luyện tập mỗi ngày rất quan trọng.')
production('393_20','这个行李箱太重了，我提不了。','Cái vali này quá nặng, tôi không nhấc nổi.')
production('393_23','请把这些文件看一看。','Xin hãy xem qua những tài liệu này.')
production('394_10','他非常忙，甚至忘了吃午饭。','Anh ấy rất bận, thậm chí quên cả ăn trưa.')
production('394_25','由于材料不足，我们不得不推迟生产。','Do thiếu nguyên liệu, chúng tôi buộc phải hoãn sản xuất.')
production('394_28','有问题问老师。','Có thắc mắc thì hỏi giáo viên.')
g0=next(g for g in rows if g['id']=='g_jishi_ye_01')
g0['tier2']['vn_trap']='即使…也… chủ yếu biểu thị nhượng bộ giả định, vẫn có thể dùng với hoàn cảnh được thừa nhận tùy ngữ cảnh. Khác 虽然…但是 ở trọng tâm; không ghép 但是 thay 也 một cách máy móc.'
g0['tier2']['contrast_pair']['why_vi']='Mẫu ở đây là 即使…也…; 也 trước 会 thể hiện kết quả vẫn không thay đổi. Câu ghép 但是 không phải cặp chuẩn đang luyện.'
def canon(s):return re.sub(r'[\W_]','',unicodedata.normalize('NFKC',s),flags=re.UNICODE)
audit=[]
for g in rows:
    if g['hsk30_level']!=4:continue
    k=lesson_key(g)
    for field,val in changes.get(k,{}).items():g['tier2'][field]=val
    assert all(isinstance(g['tier2'][x],str) and g['tier2'][x].strip() for x in ['formula','when_to_use','vn_trap'])
    ids=g['id']
    pair=g['tier2']['contrast_pair']
    assert set(pair)=={'wrong_zh','right_zh','why_vi'}
    assert canon(pair['wrong_zh'])!=canon(pair['right_zh'])
    use=ex[ids]
    fields=[pair['right_zh'],pair['wrong_zh'],use['listening']['text_zh'],use['production']['reference_zh']]
    assert len(set(map(canon,fields)))==4,(ids,fields)
    assert all(canon(s) for s in fields)
    g['audit']['verified']=False
    g['audit']['review_note']='AI rà soát v0.7/v0.9: công thức, điều kiện, bẫy dịch, câu đối chiếu và hai bài tập riêng đã được kiểm tra ngôn ngữ. Không thay thế giáo viên/bản ngữ.'+(' Lưu ý: '+flags[k] if k in flags else '')
    g['audit']['source']=list(dict.fromkeys(g['audit']['source']+['ai-linguistic-review-v0.7']))
    # audit grammar field denotes human/source verification, leave false
    g['audit']['fields']['grammar']['verified']=False
    g['audit']['fields']['grammar']['source']=list(dict.fromkeys(g['audit']['fields']['grammar']['source']+['ai-linguistic-review-v0.7']))
    g['audit']['fields']['native_review']['verified']=False
    audit.append({'id':ids,'checked_fields':['formula','when_to_use','vn_trap','contrast_pair','listening','production'],'review_status':'AI_reviewed_needs_targeted_review' if k in flags else 'AI_reviewed_provisional','native_verified':False,'corrected_fields':list(changes.get(k,{}))+(['vn_trap','contrast_pair.why_vi'] if ids=='g_jishi_ye_01' else []),'listening_replaced':True,'production_corrected':old_ex[ids]['production']!=use['production'],'four_distinct_zh':True,'needs_review':flags.get(k,None)})
assert len(audit)==94
assert len(set(r['id'] for r in rows))==97
assert set(ex)=={g['id'] for g in rows}
Draft202012Validator(json.loads((root/'v03/schemas/grammar_master.schema.json').read_text())).validate(rows)
for name,v in [('grammar_master.json',rows),('grammar_ex.json',ex),('grammar_audit.json',{'scope':'94 HSK4 records independently re-reviewed by AI, no native verification; 3 original HSK3 preserved. Four distinct Chinese sentences (wrong/right/listening/production) checked mechanically per HSK4 item. Direct linguistic review is AI only.', 'total':94,'targeted_review_count':sum(bool(x['needs_review']) for x in audit),'lesson_audit':audit}),('grammar_needs_review.json',[{'id':x['id'],'reason':x['needs_review']} for x in audit if x['needs_review']])]:
    (out/name).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
print('PASS:',len(audit),'targeted flags',sum(bool(x['needs_review']) for x in audit),'lesson-field fixes',sum(bool(x['corrected_fields']) for x in audit),'production fixes',sum(x['production_corrected'] for x in audit))
