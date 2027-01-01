"""v1.2: add micro drills to the seven audited HSK4 mother IDs only.

Preserve the entire v1.1 JSON baseline, including every existing progress key.
Read-only linguistic data inputs; no FSRS or learner-profile operations.
Run from any directory: python v12/build_grammar.py.
"""
import json
from pathlib import Path
from copy import deepcopy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = json.loads((ROOT / 'v11/grammar_units.json').read_text(encoding='utf-8'))
# Source master includes the original mother pattern and is not edited.
master = {g['id']: g for g in json.loads((ROOT / 'dist/hsk/grammar_master.json').read_text(encoding='utf-8'))}

def drill(fid, focus, prompt, ref, hint, listen, meaning):
    return dict(focus_id=fid, focus=focus, prompt_vi=prompt, reference_zh=ref,
                hint_vi=hint, listening=dict(text_zh=listen, reference_vi=meaning),
                production=dict(prompt_vi=prompt, reference_zh=ref),
                native_reviewed=False, review_status='ai_reviewed')

def group(uid, title, name, formula, note, *drills):
    return dict(unit_id=uid, title=title, name_vi=name, formula=formula, note_vi=note,
                drills=list(drills), native_reviewed=False, review_status='ai_reviewed')

G = {}
G['g_hsk4_2025_p392_02'] = [
    group('p392_02_1','各 / 各位 / 各种','Chỉ từng đối tượng, quý vị và nhiều loại',
          '各 + N / 各 + lượng từ + N; 各位(＋ người được gọi); 各种 + N',
          '各 phân phối đến từng đối tượng; 各位 là cách gọi lịch sự dành cho nhiều người; 各种 nói nhiều chủng loại, không dùng để gọi người nghe.',
          drill('ge','各','Mỗi nhóm cần nộp một bản báo cáo.','各小组需要交一份报告。',
                '各 + danh từ tập thể: từng nhóm, không cần thêm 个; 各个小组 cũng có thể phù hợp.',
                '各部门都已经准备好了。','Các bộ phận đều đã chuẩn bị xong.'),
          drill('gewei','各位','Thưa các vị khách, mời ngồi.','各位客人，请坐。',
                '各位 dùng khi gọi/xưng hô với người, không dùng cho hàng hóa như 各位产品.',
                '各位老师，大家好！','Xin chào quý thầy cô!'),
          drill('gezhong','各种','Cửa hàng này bán đủ loại trái cây.','这家商店卖各种水果。',
                '各种 + danh từ, nhấn mạnh nhiều chủng loại khác nhau; không thay 種 bằng 位.',
                '我们试过各种办法，终于解决了问题。','Chúng tôi đã thử nhiều cách khác nhau, cuối cùng giải quyết được vấn đề.')),
    group('p392_02_2','任何 / 此','Bất kỳ đối tượng nào và đối tượng này',
          '任何 + N (+ 都/也); 此 + N',
          '任何 bao quát bất kỳ đối tượng nào, có thể đi với phủ định hoặc 都/也; 此 = này, thiên văn viết, trang trọng.',
          drill('renhe','任何','Bất kỳ ai cũng có thể tham gia hoạt động này.','任何人都可以参加这个活动。',
                '任何人 nói bất kỳ ai; khi khái quát mọi người thường có 都, không thêm 们.',
                '有任何问题，请及时联系我。','Nếu có bất kỳ vấn đề gì, xin liên hệ với tôi kịp thời.'),
          drill('ci','此','Việc này cần được xử lý ngay.','此事需要立即处理。',
                '此事 = việc này, phù hợp văn viết/trang trọng; khẩu ngữ thường dùng 这件事. Bài yêu cầu 此.',
                '此方法可以节省不少时间。','Phương pháp này có thể tiết kiệm khá nhiều thời gian.')),
]
G['g_hsk4_2025_p392_03'] = [
    group('p392_03_1','打 / 袋','Đếm theo tá và túi',
          'Số + 打/袋 + N',
          '打 (dá) là đơn vị một tá = 12; 袋 đếm số túi/bao chứa vật, không nhất thiết cùng khối lượng.',
          drill('da','打','Tôi mua một tá bút chì.','我买了一打铅笔。',
                '打 ở vai trò lượng từ đọc dá, chỉ đúng 12; không dịch thành hành động đánh.',
                '她订了两打鸡蛋。','Cô ấy đặt mua hai tá trứng.'),
          drill('dai','袋','Mẹ mua hai túi gạo.','妈妈买了两袋米。',
                '袋 đếm túi hoặc bao; 两袋米 không xác định khối lượng từng bao.',
                '他搬了一袋土豆回家。','Anh ấy mang một bao khoai tây về nhà.')),
    group('p392_03_2','棵 / 台 / 幅','Đếm cây, thiết bị và tranh',
          'Số + 棵/台/幅 + N',
          '棵 thường dùng với cây/cây thân thảo có gốc; 台 đếm thiết bị, máy; 幅 đếm tranh, tác phẩm thư pháp và một số vật phẳng.',
          drill('ke','棵','Chúng tôi đã trồng ba cây ở sân trường.','我们在校园里种了三棵树。',
                '棵 đếm cây, không nhầm chữ 颗 dùng cho hạt/vật nhỏ.',
                '窗外有两棵高大的树。','Bên ngoài cửa sổ có hai cây cao lớn.'),
          drill('tai','台','Nhà máy vừa mua một máy in mới.','工厂刚买了一台新打印机。',
                '台 dùng để đếm máy móc; 打印机 là máy in, không dùng 棵.',
                '办公室有三台电脑。','Văn phòng có ba máy tính.'),
          drill('fu','幅','Tôi muốn treo một bức tranh trong phòng khách.','我想在客厅里挂一幅画。',
                '幅 là lượng từ cho tranh; không đồng nhất với 张 dùng cho tờ giấy, ảnh hoặc tranh dạng tờ trong ngữ cảnh khác.',
                '墙上挂着两幅画。','Trên tường có treo hai bức tranh.')),
]
G['g_hsk4_2025_p392_04'] = [
    group('p392_04_1','脸 / 手','Mặt và tay phủ đầy một chất',
          '一 + 脸/手 + N; 满脸/满手 + N',
          'Danh từ bộ phận cơ thể được dùng để biểu đạt lượng phủ đầy tại vị trí đó. 一脸汗 không phải một giọt hay một khuôn mặt; 一手油 không mặc định đúng một bàn tay.',
          drill('lian','脸','Sau khi chạy xong, anh ấy mồ hôi đầy mặt.','跑完步以后，他一脸汗。',
                '一脸汗 là mồ hôi đầy mặt, cũng có thể nói 满脸是汗; bài yêu cầu cụm 一脸.',
                '孩子从外面跑回来，弄得一脸灰。','Đứa trẻ chạy từ ngoài về, mặt lấm đầy bụi.'),
          drill('shou','手','Sau khi sửa máy xong, tay tôi dính đầy dầu.','机器修完以后，我弄了一手油。',
                '一手油 diễn tả tay dính đầy dầu, không phải một chai/túi dầu; Cũng có thể nói 满手都是油 nếu không yêu cầu mẫu.',
                '他摸完零件，弄了一手灰。','Sau khi sờ vào linh kiện, tay anh ấy dính đầy bụi.')),
    group('p392_04_2','盒 / 屋子 / 桌子','Hộp chứa, phòng và bàn đầy',
          'Số + 盒 + N; 一 + 屋子/桌子 + N',
          '盒 là đơn vị hộp; 一屋子 và 一桌子 nhấn mạnh lượng chiếm đầy căn phòng hoặc bày đầy một bàn, không phải đang đếm người hay món ăn bằng đồ nội thất.',
          drill('he','盒','Em gái mua hai hộp bánh quy.','妹妹买了两盒饼干。',
                '盒 dùng để đếm hộp đựng, không có nghĩa chính xác bao nhiêu chiếc bánh.',
                '他打开了一盒巧克力。','Anh ấy mở một hộp sô-cô-la.'),
          drill('wuzi','屋子','Vừa mở cửa, tôi đã thấy cả phòng đầy người.','一开门，我就看到一屋子人。',
                '一屋子人 là người đông kín một căn phòng, không dùng 一间人; 一间屋子 mới chỉ một căn phòng.',
                '客人来了，一屋子人都在聊天。','Khách đến rồi, người đầy phòng, ai nấy đều trò chuyện.'),
          drill('zhuozi','桌子','Bà ngoại chuẩn bị cả một bàn đầy món ăn.','外婆准备了一桌子菜。',
                '一桌子菜 nhấn lượng món bày đầy bàn; 一张桌子 là đếm một cái bàn.',
                '她一大早就做了一桌子菜。','Cô ấy làm đầy một bàn món ăn ngay từ sáng sớm.')),
]
G['g_hsk4_2025_p392_05'] = [
    group('p392_05_1','场 / 顿 / 趟','Đếm sự kiện, bữa và chuyến đi',
          'V + (了) + số + 场/顿/趟 + N',
          '场 (chǎng) dùng cho sự kiện như trận đấu/buổi biểu diễn; 顿 đếm bữa ăn hoặc lượt trách mắng; 趟 đếm lượt đi tới một địa điểm, không nhầm 遍 (một lượt làm từ đầu đến cuối).',
          drill('chang','场','Tối qua chúng tôi xem một trận bóng đá.','昨晚我们看了一场足球比赛。',
                '场 đếm cả trận đấu; không dùng 趟 cho một trận. Có thể nói 一场球赛 nếu giữ nghĩa.',
                '这个周末我要看两场电影。','Cuối tuần này tôi sẽ xem hai buổi chiếu phim.'),
          drill('dun','顿','Chúng ta cùng ăn một bữa cơm nhé.','我们一起吃一顿饭吧。',
                '顿 đếm bữa ăn, không phải lượng cơm trong một bát; 一碗饭 nói về lượng cơm.',
                '他每天在学校吃两顿饭。','Mỗi ngày anh ấy ăn hai bữa tại trường.'),
          drill('tang','趟','Tôi cần đến bưu điện một chuyến.','我得去一趟邮局。',
                '趟 đếm lượt đi, 去一趟邮局 là đi bưu điện một chuyến, không dùng 顿.',
                '下午我去了一趟银行。','Buổi chiều tôi đã đi ngân hàng một chuyến.')),
]
G['g_hsk4_2025_p392_06'] = [
    group('p392_06_1','十分 / 更加','Mức độ cao và mức độ tăng hơn',
          '十分 + Adj/động từ tâm lý; 更加 + Adj/động từ tâm lý',
          '十分 nhấn mức độ cao; 更加 biểu thị mức độ tăng so với trước hoặc so với một chuẩn đã nêu, không đồng nghĩa đơn thuần với 十分.',
          drill('shifen','十分','Tôi rất hài lòng với kết quả lần này.','我对这次的结果十分满意。',
                '十分 nhấn mạnh mức độ, đứng trước 满意; không thêm 很 ngay sau 十分.',
                '这件事十分重要，请认真对待。','Việc này rất quan trọng, xin nghiêm túc xử lý.'),
          drill('gengjia','更加','Sau khi đổi máy mới, công việc thuận tiện hơn nữa.','换了新机器以后，工作更加方便了。',
                '更加 cho biết sự tăng lên về mức độ so với trước; cũng có thể dùng 更方便 nếu không bắt buộc mục tiêu 更加.',
                '经过练习，他的发音更加准确了。','Sau khi luyện tập, phát âm của anh ấy chính xác hơn nữa.')),
    group('p392_06_2','稍 / 稍微','Điều chỉnh một chút',
          '稍 + V/Adj (+ 一点儿); 稍微 + V/Adj (+ 一点儿)',
          '稍 gọn hơn và thường thấy trong văn viết/chỉ dẫn (稍等、稍高); 稍微 thông dụng hơn trong khẩu ngữ, diễn tả mức thay đổi nhỏ, có thể đi với 一点儿.',
          drill('shao','稍','Xin đợi một chút, nhân viên sẽ đến ngay.','请稍等，工作人员马上就到。',
                '稍等 là cách nói lịch sự, nghĩa đợi một chút; 稍微等一下 cũng phù hợp nếu không yêu cầu mẫu 稍.',
                '这批货的价格稍高。','Giá lô hàng này hơi cao.'),
          drill('shaowei','稍微','Xin hãy nói chậm hơn một chút.','请稍微说慢一点儿。',
                '稍微 + yêu cầu mức độ nhỏ; 一点儿 đi với bổ ngữ mức độ 慢, không nói 稍微很慢一点儿.',
                '请把灯稍微调亮一点儿。','Xin điều chỉnh đèn sáng hơn một chút.')),
    group('p392_06_3','尤其 / 多么','Đặc biệt và câu cảm thán',
          '尤其 (+ 是) + phần nhấn; 多么 + Adj/VP (+ 啊)',
          '尤其 làm nổi bật một trường hợp trong nhóm; 多么 nhấn cảm thán về mức độ, thường dùng cùng 啊 chứ không thay cho câu hỏi số lượng 多少.',
          drill('youqi','尤其','Tôi thích trái cây, đặc biệt thích xoài.','我喜欢水果，尤其喜欢芒果。',
                '尤其 chọn một trường hợp nổi bật trong nhóm; cũng có thể nói 尤其是芒果.',
                '冬天这里很冷，尤其是晚上。','Mùa đông ở đây rất lạnh, nhất là buổi tối.'),
          drill('duome','多么','Phong cảnh ở đây đẹp biết bao!','这里的风景多么美啊！',
                '多么 + tính từ + 啊 là cảm thán; không hỏi số lượng như 多少.',
                '这是一件多么幸福的事啊！','Đây là một việc hạnh phúc biết bao!')),
]
G['g_hsk4_2025_p392_07'] = [
    group('p392_07_1','共 / 全 / 至少','Tổng số, toàn bộ và cận dưới',
          '共 + số/lượng; 全 + V/Adj; 至少 + số/lượng hoặc mức tối thiểu',
          '共 nói tổng cộng; 全 bao quát cả nhóm hoặc toàn bộ; 至少 chỉ cận dưới, có thể nhiều hơn, không phải 正好.',
          drill('gong','共','Hôm nay chúng tôi đã kiểm tra tổng cộng ba mươi hộp.','今天我们一共检查了三十盒。',
                '共 và 一共 đều nói tổng số; 一共 khẩu ngữ tự nhiên, bài vẫn chứa đúng 共.',
                '两组共完成了五十件产品。','Hai nhóm hoàn thành tổng cộng năm mươi sản phẩm.'),
          drill('quan','全','Những tài liệu này đều đã được in xong.','这些资料全都打印好了。',
                '全都 bao quát toàn bộ đối tượng; cũng có thể nói 全打印好了, không chỉ một phần.',
                '客人全到齐了。','Khách đều đã đến đông đủ.'),
          drill('zhishao','至少','Chúng ta cần ít nhất ba người để hoàn thành công việc này.','我们至少需要三个人才能完成这项工作。',
                '至少三个人 cho phép ba hoặc nhiều hơn; không đồng nghĩa 正好三个人.',
                '修这台机器至少需要两个小时。','Sửa chiếc máy này cần ít nhất hai giờ.')),
    group('p392_07_2','光 / 仅 / 仅仅','Giới hạn phạm vi và số lượng',
          '光 + V/N; 仅/仅仅 + số/lượng hoặc phạm vi',
          '光 mang nghĩa chỉ, thông dụng trong khẩu ngữ; 仅 gọn và thường gặp trong thông báo/văn viết; 仅仅 nhấn mức nhỏ hoặc phạm vi rất hạn chế. Có thể gần nghĩa nhưng bài cố định một trọng điểm.',
          drill('guang','光','Chỉ nghe mà không nói thì không đủ.','光听不说是不够的。',
                '光 ở đây là chỉ, không phải ánh sáng; 光…不… làm nổi bật giới hạn.',
                '他光看书，不做练习。','Anh ấy chỉ đọc sách, không làm bài tập.'),
          drill('jin','仅','Hoạt động này chỉ mở cửa cho nhân viên công ty.','本次活动仅对公司员工开放。',
                '仅 phù hợp thông báo, giới hạn đối tượng; 只/仅仅 cũng hợp nghĩa nếu không yêu cầu đúng từ mục tiêu.',
                '本店仅接受现金付款。','Cửa hàng này chỉ chấp nhận thanh toán bằng tiền mặt.'),
          drill('jinjin','仅仅','Cuộc họp chỉ kéo dài vỏn vẹn mười phút.','会议仅仅开了十分钟。',
                '仅仅 nhấn mức rất nhỏ, không phải ít nhất mười phút.',
                '他仅仅用了半个小时就完成了任务。','Anh ấy chỉ mất vỏn vẹn nửa giờ là hoàn thành nhiệm vụ.')),
]
G['g_hsk4_2025_p392_09'] = [
    group('p392_09_1','重新 / 再次','Làm lại từ đầu và làm/lặp lần nữa',
          '重新 + V; 再次 + V',
          '重新 thường nói làm lại, lập lại hoặc bắt đầu lại; 再次 nói xảy ra/làm thêm lần nữa, không nhất thiết từ đầu. Có thể gần nghĩa trong một số ngữ cảnh như kiểm tra lại.',
          drill('chongxin','重新','Báo cáo này có quá nhiều lỗi, tôi phải viết lại từ đầu.','这份报告错误太多，我得重新写。',
                '重新写 diễn tả viết lại; 重 ở đây đọc chóng, không phải zhòng (nặng).',
                '信息不准确，请重新填写这张表。','Thông tin không chính xác, xin điền lại biểu mẫu này.'),
          drill('zaici','再次','Một lần nữa, xin cảm ơn sự giúp đỡ của bạn.','再次感谢你的帮助。',
                '再次感谢 nhấn hành động cảm ơn được lặp lại; không dùng 重新感谢 cho ý này.',
                '这支球队再次获得了冠军。','Đội bóng này một lần nữa giành chức vô địch.')),
    group('p392_09_2','往往 / 偶尔 / 老','Thường theo xu hướng, thỉnh thoảng và cứ hay',
          '往往/偶尔/老 + V/VP',
          '往往 thường diễn tả xu hướng/quy luật trong điều kiện tương tự; 偶尔 chỉ tần suất thấp; 老 mang nghĩa cứ hay, thường có sắc thái khẩu ngữ và đôi khi phàn nàn.',
          drill('wangwang','往往','Khi trời mưa, xe buýt thường đến muộn.','下雨的时候，公交车往往会晚到。',
                '往往 chỉ xu hướng lặp trong điều kiện trời mưa, không dự đoán một lần duy nhất ngày mai.',
                '这种错误往往发生在最后一步。','Loại lỗi này thường xảy ra ở bước cuối.'),
          drill('ouer','偶尔','Cuối tuần tôi thỉnh thoảng đi xem phim.','周末我偶尔去看电影。',
                '偶尔 chỉ không thường xuyên, đặt trước động từ; không đồng nghĩa 经常.',
                '他平时在家吃饭，偶尔也去饭馆。','Bình thường anh ấy ăn ở nhà, thỉnh thoảng cũng đến quán ăn.'),
          drill('lao','老','Dạo này anh ấy cứ hay quên mang chìa khóa.','他最近老忘带钥匙。',
                '老 + V là cứ hay, dễ mang sắc thái phàn nàn; không hiểu là tuổi già.',
                '这台机器最近老出问题。','Chiếc máy này dạo gần đây cứ hay gặp trục trặc.')),
]

# Audit complete coverage of each mother's exact source focus inventory.
assert len(G) == 7 and not set(G) & set(BASE)
merged = deepcopy(BASE)
merged.update(G)
assert all(merged[k] == v for k,v in BASE.items())
keys = set(); lis = set(); prod = set(); prompts = set()
for mid, units in merged.items():
    assert mid in master, mid
    if mid in G:
        assert all(2 <= len(u['drills']) <= 3 for u in units), mid
        expected = master[mid]['pattern'].split('、')
        actual = [d['focus'] for u in units for d in u['drills']]
        assert len(actual) == len(set(actual)) and set(expected) == set(actual), (mid,expected,actual)
    for u in units:
        assert u['native_reviewed'] is False
        for d in u['drills']:
            key = (mid,u['unit_id'],d['focus_id']); assert key not in keys; keys.add(key)
            assert d['native_reviewed'] is False
            if mid in G:
                p = d['production']; l = d['listening']
                assert d['focus'] in l['text_zh'] and d['focus'] in p['reference_zh'], (mid,d['focus'])
                assert p['prompt_vi'] == d['prompt_vi'] and p['reference_zh'] == d['reference_zh']
                assert p['reference_zh'] != l['text_zh'] and p['prompt_vi'] != l['reference_vi']
                assert l['text_zh'] not in lis and p['reference_zh'] not in prod and p['prompt_vi'] not in prompts
                lis.add(l['text_zh']); prod.add(p['reference_zh']); prompts.add(p['prompt_vi'])
                assert all(isinstance(a,str) and len(a) > 2 for a in [l['reference_vi'],p['prompt_vi'],d['hint_vi']])

def counts(d):
    return dict(mothers=len(d), groups=sum(len(v) for v in d.values()), focuses=sum(len(u['drills']) for v in d.values() for u in v))
old_count = counts(BASE); added_count = counts(G); total_count = counts(merged)
assert old_count == dict(mothers=3,groups=15,focuses=38)
assert added_count == dict(mothers=7,groups=14,focuses=35)
assert total_count == dict(mothers=10,groups=29,focuses=73)
report=dict(previous=old_count, added=added_count, merged=total_count,
            prior_units_unchanged=True, prior_progress_keys_unchanged=True,
            new_distinct_listening=35,new_distinct_production=35,
            review_status='ai_reviewed_only', native_reviewed=False,
            source_exact_focus_inventory=True,
            mother_details=[dict(mother_id=k,source_pattern=master[k]['pattern'],group_count=len(us),
                                 focus_count=sum(len(u['drills']) for u in us),
                                 keys=[k+':'+u['unit_id']+':'+d['focus_id'] for u in us for d in u['drills']])
                            for k,us in G.items()])
for name,data in [('grammar_units.json',merged),('grammar_audit.json',report)]:
    (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS exact seven mother patterns, independent drill sentences, stable IDs; previous',old_count,'added',added_count,'merged',total_count)
