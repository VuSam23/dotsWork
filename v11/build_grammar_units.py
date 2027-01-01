"""Author focused micro drills; preserve official mother IDs and source data v10."""
import json
from pathlib import Path
from copy import deepcopy

ROOT=Path(__file__).resolve().parent
old=json.loads((ROOT.parent/'v10/grammar_units.json').read_text())
TIME='g_hsk4_2025_p392_08'; ATT='g_hsk4_2025_p392_13'; CON='g_hsk4_2025_p392_20'
def drill(fid,focus,prompt,ref,hint,listen,meaning):
 return dict(focus_id=fid,focus=focus,prompt_vi=prompt,reference_zh=ref,hint_vi=hint,listening={'text_zh':listen,'reference_vi':meaning},production={'prompt_vi':prompt,'reference_zh':ref},native_reviewed=False,review_status='ai_reviewed')
def group(uid,title,name,formula,note,*drills):
 return dict(unit_id=uid,title=title,name_vi=name,formula=formula,note_vi=note,drills=list(drills),native_reviewed=False,review_status='ai_reviewed')
G={}
u=deepcopy(old[TIME])
# Retain original production for existing focuses; explicitly correct the two 从 functions and scope of 已.
newlistening={
 '按时':('他们每天按时交班。','Họ bàn giao ca đúng giờ hằng ngày.'),
 '从来':('我从来没见过这种材料。','Tôi chưa từng thấy loại vật liệu này.'),
 '从':('从下周一开始，我们换到白班。','Từ thứ Hai tuần sau trở đi, chúng tôi chuyển sang ca ngày.'),
 '赶紧':('机器有异响，赶紧停下来检查。','Máy có tiếng động lạ, mau dừng lại kiểm tra.'),
 '赶快':('赶快告诉他，车已经到了。','Mau báo cho anh ấy, xe đã đến rồi.'),
 '已':('订单已收到，正在安排发货。','Đơn hàng đã nhận được, đang sắp xếp giao hàng.'),
 '将':('仓库将增加两个新货架。','Kho sẽ bổ sung hai kệ hàng mới.'),
 '将要':('演出将要开始了，请大家入场。','Buổi biểu diễn sắp bắt đầu rồi, mời mọi người vào.'),
 '忽然':('她正在说话，忽然听见有人敲门。','Cô ấy đang nói chuyện thì đột nhiên nghe thấy có người gõ cửa.'),
 '本来':('我本来很担心，后来发现没什么问题。','Ban đầu tôi rất lo, sau đó phát hiện không có vấn đề gì.'),
}
ids={'按时':'anshi','从来':'conglai','从':'cong_start','赶紧':'ganjin','赶快':'gankuai','已':'yi','将':'jiang','将要':'jiangyao','忽然':'huran','本来':'benlai'}
for j,x in enumerate(u,1):
 x['unit_id']='time_'+str(j)
 x['drills']=[drill(ids[d['focus']],d['focus'],d['prompt_vi'],d['reference_zh'],d['hint_vi'],*newlistening[d['focus']]) for d in x['drills']]
from_start=u[0]['drills'].pop()
from_start['focus']='从…起'
from_start['hint_vi']='从 + mốc thời gian + 起 là giới từ chỉ điểm bắt đầu; khác 从不/从没 là phó từ phủ định.'
u[0]['drills'].append(drill('congbu','从不','Cô ấy không bao giờ bỏ qua bước kiểm tra này.','她从不省略这一步检查。','从不 + V: thói quen chưa bao giờ; gần 从来不, không phải 从 + mốc.','他从不在工作时间玩手机。','Anh ấy không bao giờ dùng điện thoại để giải trí trong giờ làm.'))
u[0]['title']='按时 / 从来 / 从不'
u[0]['name_vi']='Đúng hạn và phủ định từ trước đến nay'
u[0]['formula']='按时 + V; 从来 + 没(有) + V + 过 / 不 + V; 从不 + V'
u[0]['note_vi']='按时 = theo thời hạn; 从来 thường nói thói quen/kinh nghiệm suốt thời gian (从来不、从来没有…过). 从 không luôn mang nghĩa “từ”: trong 从不/从没, nó là phó từ chỉ trước nay, không dẫn mốc thời gian.'
u[2]['name_vi']='Đã thành hiện thực và hướng tới tương lai'
u[2]['formula']='已 + V/vị ngữ (văn viết); 将 + V (tương lai, văn viết); 将要 + V (điều sắp xảy ra)'
u[2]['note_vi']='已/已经 nêu việc đã xảy ra hoặc trạng thái đã đạt/tồn tại tính đến mốc nói (已发出/已经三点了), không luôn đòi hành động chấm dứt. 将/将要 hướng tới tương lai hoặc tương lai tính từ mốc kể. 将要 có thể đi với 了 cuối câu chỉ tình thế sắp đổi.'
u.append(group('time_5','从…起 / 从…到…','Giới từ dẫn mốc (bổ sung phân biệt 从)','从 + mốc + 起; 从 + A + 到 + B','Đây là cách dùng giới từ bổ sung để tránh nhầm với phó từ 从不 trong bài mẹ. Chỉ mốc bắt đầu hoặc khoảng thời gian/địa điểm.',
 from_start,
 drill('cong_to','从…到…','Tôi làm việc từ tám giờ sáng đến năm giờ chiều.','我从早上八点工作到下午五点。','从 A…到 B nêu khoảng từ A tới B, không dùng 从来.','从学校到车站要走十分钟。','Từ trường đến nhà ga phải đi bộ mười phút.')
))
G[TIME]=u
G[ATT]=[
 group('att_1','才 / 就 / 正好','Thời điểm, đối chiếu kỳ vọng','才/就 + V; 正好 + V/vị ngữ','才 thường nhấn muộn/ít hoặc điều kiện mới đủ; 就 thường nhấn sớm/dễ hoặc lập trường; 正好 vừa khớp, đúng lúc. Đây là các nghĩa luyện trong nhóm, không phải mọi cách dùng.',
 drill('cai','才','Chín giờ tối anh ấy mới về đến nhà.','他晚上九点才到家。','才 trước động từ; thường nhấn muộn hơn mong đợi.','我等了半个小时，公交车才来。','Tôi đợi nửa tiếng xe buýt mới đến.'),
 drill('jiu','就','Cô ấy sáu giờ sáng đã dậy rồi.','她早上六点就起床了。','就 trước động từ, nhấn sớm hơn mốc thường lệ.','我们八点开会，他七点半就到了。','Chúng tôi họp lúc tám giờ, anh ấy bảy rưỡi đã đến.'),
 drill('zhenghao','正好','Tôi vừa hay có một vé thừa.','我正好有一张多余的票。','正好 đứng trước 有, nói tình cờ vừa đúng nhu cầu.','你来得正好，我们刚准备吃饭。','Bạn đến thật đúng lúc, chúng tôi vừa chuẩn bị ăn.')
 ),
 group('att_2','并 / 还 / 确实','Phủ định kỳ vọng, mức độ, xác nhận','并不/并没有 + V; 还 + tính từ/vị ngữ; 确实 + vị ngữ','并不/并没有 phản bác một giả định; 还 có nghĩa khá/cũng ở ngữ cảnh này; 确实 là quả thật. Chỉ luyện những nghĩa nêu rõ, không suy rằng đã bao phủ mọi số hiệu đồng hình.',
 drill('bing','并','Thực ra việc này không hề phức tạp.','这件事并不复杂。','并 không phải phủ định độc lập; dùng 并不 để nhấn trái suy đoán.','他们并没有改变交货时间。','Thực ra họ không thay đổi thời gian giao hàng.'),
 drill('hai','还','Căn phòng này cũng khá sạch sẽ.','这个房间还挺干净的。','还挺 + tính từ: đánh giá khá tốt; khác 还是 chọn hoặc 还有.','第一次做就能这样，成绩还不错。','Lần đầu làm mà được như vậy, kết quả khá tốt.'),
 drill('queshi','确实','Sau khi thử, tôi thấy cách này quả thật hữu ích.','试过以后，我发现这个办法确实有用。','确实 xác nhận điều đã quan sát/nhận thấy.','核对以后，他确实没有填错号码。','Sau khi đối chiếu, quả thật anh ấy không điền sai số.')
 ),
 group('att_3','竟然 / 差点儿','Bất ngờ và sự việc suýt xảy ra','竟然 + vị ngữ; 差点儿 + V','竟然 sự thật bất ngờ; 差点儿 + V nói sự việc suýt xảy ra. Dạng 差点儿没… có sắc thái tùy điều mong muốn, cần ngữ cảnh, chưa gộp vào bài này.',
 drill('jingran','竟然','Không ngờ một người mới lại giải được bài khó nhất.','一个新人竟然解出了最难的那道题。','竟然 trước sự thật trái kỳ vọng.','我以为没有人记得，大家竟然都记住了。','Tôi tưởng không ai nhớ, không ngờ mọi người đều nhớ.'),
 drill('chadianr','差点儿','Tôi suýt làm rơi điện thoại.','我的手机差点儿掉到地上。','差点儿 + điều suýt xảy ra; ở đây sự việc chưa xảy ra. Cũng có thể nói 我差点儿把手机弄掉了。','刚才地上很滑，我差点儿摔倒。','Vừa nãy sàn rất trơn, tôi suýt ngã.')
 ),
 group('att_4','究竟 / 到底 / 难道','Truy hỏi và phản vấn','究竟/到底 + phần nghi vấn; 难道 + mệnh đề (+ 吗)','究竟 và 到底 nhấn truy hỏi, thường thay nhau nhưng khác sắc thái văn nói/văn viết; 难道 thường phản vấn chứ không đơn thuần tìm thông tin.',
 drill('jiujing','究竟','Rốt cuộc vấn đề nằm ở đâu?','问题究竟出在哪儿？','究竟 nhấn cần tìm nguyên nhân thực, 到底 cũng có thể phù hợp.','研究人员正在调查事故究竟是怎么发生的。','Các nhà nghiên cứu đang điều tra rốt cuộc tai nạn đã xảy ra thế nào.'),
 drill('daodi','到底','Rốt cuộc ngày mai bạn có đến không?','你明天到底来不来？','到底 thường dùng truy hỏi khẩu ngữ; 究竟 cũng có thể được.','说了这么久，你到底同不同意？','Nói lâu thế rồi, rốt cuộc bạn có đồng ý không?'),
 drill('nandao','难道','Chẳng lẽ chúng ta không thể thử lại một lần sao?','难道我们不能再试一次吗？','难道 + nghi vấn thường hàm ý điều ngược lại; người nói tin có thể thử.','难道你没看见门口的通知吗？','Chẳng lẽ bạn không thấy thông báo ở cửa sao?')
 ),
 group('att_5','千万 / 只好','Nhắc nhở mạnh và bất đắc dĩ','千万 + 要/别/不要 + V; 只好 + V','千万 trong nhóm này là phó từ nhấn lời nhắc, không phải số mười triệu; 只好 là đành phải khi khó có lựa chọn khác.',
 drill('qianwan','千万','Nhất định đừng tháo đồ bảo hộ trước khi xong việc.','工作结束前千万别脱掉防护用品。','千万别 + V là nhắc mạnh, không dùng để diễn đạt số lượng ở đây.','出门时千万要带上身份证。','Khi ra ngoài nhất định phải mang theo căn cước.'),
 drill('zhihao','只好','Hết chỗ rồi, tôi đành đợi chuyến xe sau.','没座位了，我只好等下一班车。','只好 là lựa chọn bất đắc dĩ, khác 最好/只要.','雨太大了，我们只好取消今天的活动。','Mưa to quá, chúng tôi đành hủy hoạt động hôm nay.')
 )
]
G[CON]=[
 group('con_1','此外 / 另外 / 并且','Bổ sung thông tin','A。此外/另外，B; A，并且 + B','此外/另外 thêm ý khác, có thể mở câu. 并且 nối thông tin/hành động bổ sung; không cấm mọi vế phủ định.',
 drill('ciwai','此外','Ngoài ra, người đăng ký cần mang theo căn cước.','此外，报名的人还需要带上身份证。','此外 mở thông tin bổ sung, 另外 cũng có thể phù hợp.','报名时间是下周一。此外，大家还需要提交一张照片。','Thời gian đăng ký là thứ Hai tuần sau. Ngoài ra mọi người còn cần nộp một bức ảnh.'),
 drill('lingwai','另外','Ngoài ra, xin chuẩn bị thêm hai bản tài liệu.','另外，请再准备两份材料。','另外 thêm việc khác; 此外 thường trang trọng hơn ở một số ngữ cảnh.','会议推迟到下午三点。另外，地点也改了。','Cuộc họp hoãn tới ba giờ chiều. Ngoài ra địa điểm cũng thay đổi.'),
 drill('bingqie','并且','Cô ấy đã xác nhận đơn hàng và ghi lại mã sản phẩm.','她确认了订单，并且记录了产品编号。','并且 nối hai hành động bổ sung; 也/还/而且 có thể phù hợp nếu đổi cấu trúc.','他检查了设备，并且把结果发给了经理。','Anh ấy kiểm tra thiết bị và gửi kết quả cho quản lý.')
 ),
 group('con_2','而 / 不过','Đối chiếu và lưu ý trái kỳ vọng','A，而 + B; A，不过 + B','而 đặt hai vế đối chiếu hoặc nối quan hệ tùy ngữ cảnh; 不过 bổ sung lưu ý/giới hạn (thường khẩu ngữ).',
 drill('er','而','Anh ấy phụ trách kho, còn tôi phụ trách giao hàng.','他负责仓库，而我负责送货。','而 trong câu này đối chiếu hai người và hai nhiệm vụ.','白班负责生产，而夜班负责检查设备。','Ca ngày phụ trách sản xuất, còn ca đêm phụ trách kiểm tra thiết bị.'),
 drill('buguo','不过','Kế hoạch đã chuẩn bị xong, có điều chúng ta còn thiếu người.','计划准备好了，不过我们还缺人。','不过 đưa lưu ý trái kỳ vọng/giới hạn của ý trước.','这家店东西不错，不过价格有点儿高。','Đồ ở cửa hàng này khá tốt, có điều giá hơi cao.')
 ),
 group('con_3','既然 / 要是','Tiền đề đã thừa nhận và giả định','既然 + A，就 + B; 要是 + A，就 + B','既然 nêu tiền đề đã thừa nhận rồi khuyên/lập luận; 要是 đưa điều kiện còn giả định, không gộp là một.',
 drill('jiran','既然','Đã biết đường này đang sửa thì ta đổi đường nhé.','既然知道这条路正在维修，我们就换条路吧。','既然: sự kiện đang sửa đường được biết là thật; 就 nêu kết luận.','既然客人已经到了，我们就开始吧。','Khách đã đến rồi thì chúng ta bắt đầu thôi.'),
 drill('yaoshi','要是','Nếu ngày mai máy vẫn không chạy được, hãy báo cho tôi.','要是明天机器还是开不了，就告诉我。','要是 giả định việc ngày mai có thể xảy ra.','要是明天雨停了，我们就去爬山。','Nếu ngày mai mưa tạnh, chúng tôi sẽ đi leo núi.')
 ),
 group('con_4','由于 / 因此 / 加上','Nguyên nhân, kết quả và lý do bổ sung','由于 + nguyên nhân，kết quả; A，因此 + kết quả; A，加上 + lý do bổ sung，B','由于 đưa nguyên nhân, 因此 đưa kết quả; 加上 đưa căn cứ bổ sung (có thể dùng 再加上) chứ không chỉ sắp thứ tự.',
 drill('youyu','由于','Do thiết bị đang được sửa chữa, hôm nay không thể sản xuất.','由于设备正在维修，今天无法生产。','由于 dẫn nguyên nhân, vế sau là kết quả.','由于道路结冰，学校今天停课。','Do đường đóng băng, hôm nay trường nghỉ học.'),
 drill('yinci','因此','Số lượng chưa được xác nhận, vì vậy chúng tôi chưa gửi hàng.','数量还没有确认，因此我们还没有发货。','因此 nêu hệ quả, không thay bằng 由于 trước hệ quả đó.','路上出了事故，因此公交车晚到了十分钟。','Trên đường xảy ra tai nạn, vì vậy xe buýt đến muộn mười phút.'),
 drill('jiashang','加上','Thời gian gấp, thêm vào đó lại thiếu người, nên phải thay đổi kế hoạch.','时间很紧，加上人手不足，所以得改变计划。','加上 cộng dồn lý do; có thể nói 再加上, kết quả được nêu sau đó.','天气不好，加上风很大，船只好停在港口。','Thời tiết xấu, thêm vào đó gió rất mạnh nên tàu đành dừng ở cảng.')
 ),
 group('con_5','甚至 / 不光 / 不仅','Tăng tiến và bổ sung cấp độ','A，甚至 + B; 不光/不仅 + A，还/而且 + B','甚至 nêu mức tăng tiến mạnh đến bất ngờ; 不光 khẩu ngữ hơn 不仅 ở nhiều ngữ cảnh, cả hai thường cần vế bổ sung.',
 drill('shenzhi','甚至','Anh ấy bận đến mức thậm chí không có thời gian ăn trưa.','他忙得甚至没有时间吃午饭。','甚至 giới thiệu mức độ cao hơn cả dự kiến; cũng có thể nói 他太忙了，甚至没时间吃午饭。','她喜欢读书，甚至在公交车上也看书。','Cô ấy thích đọc sách, thậm chí trên xe buýt cũng đọc.'),
 drill('buguang','不光','Học tiếng Trung không chỉ phải nghe, còn phải nói.','学中文不光要听，还要说。','不光…还…; cũng có thể dùng 不仅 nếu không bắt buộc khẩu ngữ.','这个软件不光能查词，还能听发音。','Phần mềm này không chỉ tra từ mà còn nghe phát âm được.'),
 drill('bujin','不仅','Món này không chỉ ngon mà còn rẻ.','这道菜不仅好吃，而且便宜。','不仅…而且/还… bổ sung vế sau; 不光 cũng có thể phù hợp.','新设备不仅速度快，而且操作起来更方便。','Thiết bị mới không chỉ chạy nhanh mà thao tác còn tiện hơn.')
 )
]
# Semantic correction only; retain source ID & original source provenance as separate overlay.
patch={'g_hsk4_2025_p392_27':{'formula':'来得及/来不及 (+ V)','when_to_use':'Nêu còn/không còn đủ thời gian thực hiện hành động; có thể đứng riêng khi hành động đã rõ trong ngữ cảnh, như 我们来得及。','vn_trap':'Dạng phủ định là 来不及 (không dùng 得); V có thể có hoặc không khi hành động đã rõ.','original_formula':'来得及/来不及 + V','review_status':'ai_reviewed','native_reviewed':False}}
for name,data in [('grammar_units.json',G),('grammar_master_patch.json',patch)]:
 (ROOT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
