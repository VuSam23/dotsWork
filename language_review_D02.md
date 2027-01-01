# Kiểm duyệt D-02 · Hanzi Lab v1.4.7

Nguồn chính là main 56aeb9d cho 150 mục đầu và snapshot 9e03aa0 cho 507 mục tiếp theo. Mỗi dòng được đọc đối chiếu với bài gốc, câu đáp, cách dùng, pinyin và nghĩa tiếng Việt. Giữ nguyên nguồn, áp dụng sửa đổi bằng lớp dữ liệu riêng.
Pinyin câu thể hiện biến điệu thông dụng của 一 và 不, âm nhẹ và 儿化 theo ngữ cảnh. Thanh ba giữ cách ghi từ điển. Âm của đầu mục lấy nguyên từ nguồn, không ép âm đó vào mọi câu.
Câu hỏi mở để tự đối chiếu. Các đáp án mẫu chỉ minh họa một cách đáp. Không dùng đánh giá tự động, lựa chọn nhiễu hoặc chấm theo độ dài. Chưa được người bản ngữ duyệt.

## Lô 01 · 50 mục

### D02-B01-001 · v_hsk25_1001 · 啊 · PASS

Bài 57 · Quà bất ngờ ở nhà

这是什么？ Zhè shì shénme? — Đây là gì?

啊，是你给我的礼物！ Ā, shì nǐ gěi wǒ de lǐwù! — Ồ, là quà bạn tặng mình!


啊 đọc ā để tỏ ý bất ngờ khi nhận ra món quà.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-002 · v_hsk25_1534 · 嗯 · HOLD

Bài 74 · Hẹn giờ ăn trưa

十二点见，可以吗？ Shí'èr diǎn jiàn, kěyǐ ma? — Mười hai giờ gặp nhé, được không?

嗯，可以。 Ǹg, kěyǐ. — Ừ, được.


Câu hẹn giờ hợp ý, nhưng cách ghi ǹg khác en4/en5 trong nguồn đối chiếu. Cần xác nhận âm và nghĩa trước khi dùng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Giữ ngoài ứng dụng.

### D02-B01-003 · v_hsk25_1408 · 就是 · FIXED

Bài 24 · Chọn áo

你想买哪件衣服？ Nǐ xiǎng mǎi nǎ jiàn yīfu? — Bạn muốn mua chiếc áo nào?

就是这件蓝色的。 Jiùshì zhè jiàn lánsè de. — Chính là cái màu xanh lam này.

- `question_vi` · Bạn muốn mua bộ đồ nào? → Bạn muốn mua chiếc áo nào?

件 chỉ từng chiếc, hỏi chọn áo để khớp cái màu xanh lam ở lời đáp đã chốt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-004 · v_hsk25_1865 · 一切 · PASS

Bài 67 · Chuẩn bị chuyến đi

东西都准备好了吗？ Dōngxi dōu zhǔnbèi hǎo le ma? — Đồ đạc đã chuẩn bị xong hết chưa?

一切都准备好了。 Yíqiè dōu zhǔnbèi hǎo le. — Mọi thứ đã chuẩn bị xong rồi.


一切 đi với 都 để xác nhận đã chuẩn bị đủ đồ, 一 đọc yí trước qiè.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-005 · v_hsk25_1013 · 棒 · PASS

Bài 53 · Bạn nấu bữa tối

我今天做的菜怎么样？ Wǒ jīntiān zuò de cài zěnmeyàng? — Món tôi làm hôm nay thế nào?

味道真棒！ Wèidào zhēn bàng! — Vị thật tuyệt!


真棒 là lời khen trực tiếp hương vị món người kia nấu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-006 · v_hsk25_1538 · 弄 · FIXED

Bài 37 · Gửi ảnh cho người khác

照片怎么发给别人？ Zhàopiàn zěnme fā gěi biérén? — Gửi ảnh cho người khác thế nào?

我不会弄，你教我吧。 Wǒ bú huì nòng, nǐ jiāo wǒ ba. — Tôi không biết làm, bạn chỉ tôi nhé.

- `new_context_vi` · Tải ảnh cá nhân → Gửi ảnh cho người khác

Đáp gián tiếp bằng lời nhờ chỉ cách làm, tình huống hỏi gửi ảnh chứ không phải tải ảnh.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-007 · v_hsk25_1708 · 算 · PASS

Bài 73 · Chia tiền bữa ăn

每个人要付多少钱？ Měi ge rén yào fù duōshao qián? — Mỗi người phải trả bao nhiêu?

等一下，我先算一算。 Děng yíxià, wǒ xiān suàn yi suàn. — Đợi chút, để tôi tính trước.


算一算 diễn tả tính thử, 一 ở giữa động từ lặp đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-008 · v_hsk25_1762 · 完全 · PASS

Bài 48 · Nghe nhầm thông tin

你说的是这个地址吗？ Nǐ shuō de shì zhège dìzhǐ ma? — Bạn nói địa chỉ này à?

不是，地址完全不一样。 Bú shì, dìzhǐ wánquán bù yíyàng. — Không, địa chỉ hoàn toàn khác.


完全 bổ nghĩa cho 不一样, lời bác bỏ Bú shì và nghĩa phủ định đều rõ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-009 · v_hsk25_1141 · 到底 · FIXED

Bài 62 · Đợi tại ga

你怎么这么着急？ Nǐ zěnme zhème zháojí? — Sao bạn sốt ruột vậy?

我想知道车到底什么时候来。 Wǒ xiǎng zhīdào chē dàodǐ shénme shíhou lái. — Tôi muốn biết rốt cuộc khi nào xe mới đến.

- `model_vi` · Tôi muốn biết rốt cuộc xe lúc nào đến. → Tôi muốn biết rốt cuộc khi nào xe mới đến.

到底 thể hiện sốt ruột. Đặt trạng từ nghi vấn trước động từ trong câu tiếng Việt cho thuận tai.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-010 · v_hsk25_1878 · 永远 · PASS

Bài 24 · Nhắc chuyến đi với gia đình

那次旅行让你最难忘的是什么？ Nà cì lǚxíng ràng nǐ zuì nánwàng de shì shénme? — Điều gì làm bạn nhớ nhất trong chuyến đi đó?

我永远记得那片海。 Wǒ yǒngyuǎn jìde nà piàn hǎi. — Tôi sẽ mãi nhớ vùng biển đó.


永远 đi với 记得, câu hỏi gợi một kỷ niệm cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-011 · v_hsk25_1103 · 从来 · PASS

Bài 53 · Món ăn mới

你以前吃过这个吗？ Nǐ yǐqián chīguo zhège ma? — Bạn từng ăn món này chưa?

我从来没吃过。 Wǒ cónglái méi chīguo. — Tôi chưa từng ăn.


从来没…过 xác nhận chưa từng ăn món này, 过 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-012 · v_hsk25_1811 · 消息 · PASS

Bài 6 · Tin chuyến đi

他什么时候回来？ Tā shénme shíhou huílai? — Khi nào anh ấy về?

我还没收到他的消息。 Wǒ hái méi shōudào tā de xiāoxi. — Tôi vẫn chưa nhận được tin của anh ấy.


Chưa nhận được tin là cách nói gián tiếp chưa biết giờ về. Không suy ra thời điểm cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-013 · v_hsk25_1607 · 确实 · PASS

Bài 54 · Kiểm tra đường đi

走这条路会快一点儿吗？ Zǒu zhè tiáo lù huì kuài yìdiǎnr ma? — Đi đường này có nhanh hơn chút không?

这条路确实快一些。 Zhè tiáo lù quèshí kuài yìxiē. — Đường này quả thật nhanh hơn một chút.


确实 xác nhận so sánh hai đường, 一点儿 đọc yìdiǎnr.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-014 · v_hsk25_1380 · 接受 · PASS

Bài 39 · Góp ý khi chơi nhạc

你觉得我说得对吗？ Nǐ juéde wǒ shuō de duì ma? — Bạn thấy tôi nói đúng không?

我能接受你的意见。 Wǒ néng jiēshòu nǐ de yìjiàn. — Tôi có thể chấp nhận ý kiến của bạn.


接受 nói lên sự tiếp nhận ý kiến, chưa khẳng định ý kiến hoàn toàn đúng. Giữ bản dịch đã chốt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-015 · v_hsk25_1136 · 当时 · FIXED

Bài 24 · Kể lại lần lỡ xe

你昨天怎么没坐上车？ Nǐ zuótiān zěnme méi zuòshang chē? — Sao hôm qua bạn không lên kịp xe?

我当时还在买票。 Wǒ dāngshí hái zài mǎi piào. — Lúc đó tôi vẫn đang mua vé.

- `new_context_vi` · Kể chuyến xe nhỡ → Kể lại lần lỡ xe

当时 xác định việc đang làm khi lỡ xe. Dùng tên tình huống tự nhiên hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-016 · v_hsk25_1956 · 至少 · PASS

Bài 73 · Chuẩn bị bữa ăn nhóm

我们需要买几个鸡蛋？ Wǒmen xūyào mǎi jǐ ge jīdàn? — Chúng ta cần mua mấy quả trứng?

至少买六个吧。 Zhìshǎo mǎi liù ge ba. — Mua ít nhất sáu quả nhé.


至少 đặt cận dưới sáu quả, chấp nhận số lượng lớn hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-017 · v_hsk25_1060 · 猜 · PASS

Bài 51 · Tặng quà sinh nhật

盒子里是什么？ Hézi lǐ shì shénme? — Trong hộp là gì?

你先猜一猜。 Nǐ xiān cāi yi cāi. — Bạn đoán thử trước đi.


猜一猜 mời đoán trước khi bật mí, âm yi nhẹ giữa hai động từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-018 · v_hsk25_1907 · 约会 · PASS

Bài 58 · Từ chối đi chơi tối

今晚一起去看电影吗？ Jīnwǎn yìqǐ qù kàn diànyǐng ma? — Tối nay đi xem phim cùng không?

不行，我今晚有个约会。 Bù xíng, wǒ jīnwǎn yǒu ge yuēhuì. — Không được, tối nay tôi có một cuộc hẹn hò.


约会 nêu lý do từ chối đi xem phim, khác vai kể về cuộc hẹn của bạn trong bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-019 · v_hsk25_1131 · 待 · FIXED

Bài 21 · Cuối tuần ở nhà

周末你打算去哪儿？ Zhōumò nǐ dǎsuàn qù nǎr? — Cuối tuần bạn định đi đâu?

我想在家待两天。 Wǒ xiǎng zài jiā dāi liǎng tiān. — Tôi muốn ở nhà hai ngày.

- `new_context_vi` · Nghỉ lễ tại nhà → Cuối tuần ở nhà

待 đọc dāi chỉ ở lại. Câu hỏi nói về cuối tuần, không nhắc dịp lễ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-020 · v_hsk25_1386 · 解释 · PASS

Bài 12 · Hóa đơn nhà hàng

这笔钱我算好了，你还有什么问题吗？ Zhè bǐ qián wǒ suàn hǎo le, nǐ hái yǒu shénme wèntí ma? — Tôi tính khoản tiền này xong rồi, bạn còn thắc mắc gì không?

能给我解释一下吗？ Néng gěi wǒ jiěshì yíxià ma? — Có thể giải thích cho tôi một chút không?


解释一下 là lời nhờ giải thích lịch sự về khoản tính trên hóa đơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-021 · v_hsk25_1770 · 危险 · PASS

Bài 18 · Trẻ chơi gần hồ

孩子能在这儿玩吗？ Háizi néng zài zhèr wán ma? — Trẻ có thể chơi ở đây không?

别让他靠近水边，很危险。 Bié ràng tā kàojìn shuǐbiān, hěn wēixiǎn. — Đừng để bé đến gần mép nước, rất nguy hiểm.


危险 đi cùng lời nhắc tránh mép nước, không suy diễn rằng mọi chỗ đều cấm chơi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-022 · v_hsk25_1724 · 讨厌 · PASS

Bài 72 · Chọn đồ ăn

你不喜欢吃什么？ Nǐ bù xǐhuan chī shénme? — Bạn không thích ăn gì?

我最讨厌吃太甜的东西。 Wǒ zuì tǎoyàn chī tài tián de dōngxi. — Tôi ghét nhất là ăn đồ quá ngọt.


最讨厌 thể hiện mức độ ghét mạnh và trả lời rõ món không thích.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-023 · v_hsk25_1827 · 醒 · PASS

Bài 42 · Buổi sáng ngày nghỉ

你今天睡到几点？ Nǐ jīntiān shuì dào jǐ diǎn? — Hôm nay bạn ngủ tới mấy giờ?

我七点就醒了。 Wǒ qī diǎn jiù xǐng le. — Tôi tỉnh giấc từ bảy giờ rồi.


就 nhấn việc tỉnh sớm từ bảy giờ, không hàm ý đã ra khỏi giường.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-024 · v_hsk25_1891 · 有趣 · PASS

Bài 57 · Xem phim tối

这部电影怎么样？ Zhè bù diànyǐng zěnmeyàng? — Bộ phim này thế nào?

我觉得故事很有趣。 Wǒ juéde gùshi hěn yǒuqù. — Tôi thấy câu chuyện rất thú vị.


故事很有趣 đánh giá nội dung phim, chú ý âm nhẹ trong gùshi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-025 · v_hsk25_1210 · 父母 · FIXED

Bài 19 · Về thăm gia đình

周末你想去看谁？ Zhōumò nǐ xiǎng qù kàn shéi? — Cuối tuần bạn muốn đi thăm ai?

我想回去看看父母。 Wǒ xiǎng huíqù kànkan fùmǔ. — Tôi muốn về thăm bố mẹ.

- `new_context_vi` · Gọi điện về nhà → Về thăm gia đình

周末 hỏi đi thăm ai, không phải gọi điện.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-026 · v_hsk25_1164 · 定 · PASS

Bài 50 · Chọn lịch kiểm tra

我们哪天检查这台机器？ Wǒmen nǎ tiān jiǎnchá zhè tái jīqì? — Chúng ta kiểm tra máy này ngày nào?

就定在星期三吧。 Jiù dìng zài xīngqīsān ba. — Chốt vào thứ Tư nhé.


定在 cộng mốc ngày dùng để chốt lịch kiểm máy.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-027 · v_hsk25_1272 · 管 · PASS

Bài 75 · Phân công hỗ trợ nhân viên mới

新来的工人找谁？ Xīn lái de gōngrén zhǎo shéi? — Công nhân mới tìm ai?

今天我管他们的培训。 Jīntiān wǒ guǎn tāmen de péixùn. — Hôm nay tôi phụ trách đào tạo họ.


管 nêu người phụ trách để người hỏi suy ra nên gặp ai, không bắt buộc đáp đúng một mẫu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-028 · v_hsk25_1090 · 出现 · PASS

Bài 36 · Báo vấn đề chất lượng

今天检查得怎么样？ Jīntiān jiǎnchá de zěnmeyàng? — Hôm nay kiểm tra thế nào?

出现了两个问题。 Chūxiàn le liǎng ge wèntí. — Đã phát sinh hai vấn đề.


出现了 giới thiệu hai vấn đề phát sinh sau khi kiểm tra.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-029 · v_hsk25_1929 · 整个 · PASS

Bài 39 · Chuẩn bị họp báo cáo

你要介绍哪些内容？ Nǐ yào jièshào nǎxiē nèiróng? — Bạn sẽ giới thiệu những nội dung nào?

我要介绍整个计划。 Wǒ yào jièshào zhěnggè jìhuà. — Tôi sẽ giới thiệu toàn bộ kế hoạch.


整个 dùng trước 计划 để chỉ trọn kế hoạch, không chỉ một phần.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-030 · v_hsk25_1942 · 之间 · FIXED

Bài 66 · Trao đổi thông tin khi bàn giao ca

为什么两个班收到的消息不一样？ Wèishénme liǎng ge bān shōudào de xiāoxi bù yíyàng? — Vì sao hai ca nhận được thông tin khác nhau?

两班之间的交流不够。 Liǎng bān zhījiān de jiāoliú bú gòu. — Hai ca chưa trao đổi đủ với nhau.

- `question_zh` · 为什么两班的消息不一样？ → 为什么两个班收到的消息不一样？
- `question_pinyin` · Wèishénme liǎng bān de xiāoxi bù yíyàng? → Wèishénme liǎng ge bān shōudào de xiāoxi bù yíyàng?
- `question_vi` · Vì sao thông tin hai ca không giống nhau? → Vì sao hai ca nhận được thông tin khác nhau?
- `model_vi` · Giao tiếp giữa hai ca chưa đủ. → Hai ca chưa trao đổi đủ với nhau.
- `new_context_vi` · Phân tích lịch bàn giao → Trao đổi thông tin khi bàn giao ca

Dùng cách hỏi tự nhiên về việc hai ca nhận thông tin khác nhau, đáp nêu thiếu trao đổi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-031 · v_hsk25_1996 · 作为 · PASS

Bài 34 · Trách nhiệm người kiểm hàng

你为什么要再检查一次？ Nǐ wèishénme yào zài jiǎnchá yí cì? — Sao bạn phải kiểm lại một lần?

作为检验员，我要保证结果准确。 Zuòwéi jiǎnyànyuán, wǒ yào bǎozhèng jiéguǒ zhǔnquè. — Với tư cách nhân viên kiểm nghiệm, tôi phải bảo đảm kết quả chính xác.


作为 mở đầu tư cách của người kiểm hàng và dẫn lý do phải kiểm lại.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-032 · v_hsk25_1726 · 提 · FIXED

Bài 62 · Đề xuất sửa mẫu báo cáo

你对这个表有什么意见？ Nǐ duì zhège biǎo yǒu shénme yìjiàn? — Bạn có ý kiến gì về bảng này?

我想提个建议，在表上加个日期吧。 Wǒ xiǎng tí ge jiànyì, zài biǎo shang jiā ge rìqī ba. — Tôi xin góp ý là nên thêm ngày tháng vào bảng.

- `model_zh` · 我想提个建议。 → 我想提个建议，在表上加个日期吧。
- `model_pinyin` · Wǒ xiǎng tí ge jiànyì. → Wǒ xiǎng tí ge jiànyì, zài biǎo shang jiā ge rìqī ba.
- `model_vi` · Tôi muốn nêu một đề xuất. → Tôi xin góp ý là nên thêm ngày tháng vào bảng.

Bổ sung đề xuất ghi ngày để trả lời được câu hỏi xin ý kiến, giữ kết hợp 提个建议.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-033 · v_hsk25_1517 · 目标 · PASS

Bài 29 · Buổi họp chất lượng

这个月质量方面要做什么？ Zhège yuè zhìliàng fāngmiàn yào zuò shénme? — Tháng này về chất lượng cần làm gì?

我们的目标是减少错误。 Wǒmen de mùbiāo shì jiǎnshǎo cuòwù. — Mục tiêu của chúng ta là giảm sai sót.


目标是 nối mục tiêu với hành động giảm sai sót cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-034 · v_hsk25_1599 · 全部 · PASS

Bài 34 · Đối chiếu hồ sơ

这些记录都看过了吗？ Zhèxiē jìlù dōu kànguo le ma? — Đã xem hết các ghi chép này chưa?

我已经全部看过了。 Wǒ yǐjīng quánbù kànguo le. — Tôi đã xem toàn bộ rồi.


全部 đứng trước 看过 để xác nhận đã xem hết các bản ghi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-035 · v_hsk25_1074 · 超过 · FIXED

Bài 35 · Báo sản lượng khi bàn giao ca

今天已经做了多少件？ Jīntiān yǐjīng zuò le duōshao jiàn? — Hôm nay đã làm được bao nhiêu sản phẩm rồi?

今天已经超过一百件了。 Jīntiān yǐjīng chāoguò yì bǎi jiàn le. — Hôm nay đã vượt một trăm sản phẩm rồi.

- `new_context_vi` · Bàn giao thời gian → Báo sản lượng khi bàn giao ca

Đổi tên tình huống cho khớp số sản phẩm vượt một trăm, không phải thời gian.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-036 · v_hsk25_1282 · 过程 · PASS

Bài 29 · Báo cáo sai lệch

你怎么找到原因的？ Nǐ zěnme zhǎodào yuányīn de? — Bạn tìm ra nguyên nhân thế nào?

我重新检查了生产过程。 Wǒ chóngxīn jiǎnchá le shēngchǎn guòchéng. — Tôi kiểm tra lại quá trình sản xuất.


生产过程 là đối tượng được kiểm tra lại để tìm nguyên nhân.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-037 · v_hsk25_1507 · 密码 · FIXED

Bài 22 · Bảo mật màn hình chấm công

为什么登录不了？ Wèishénme dēnglù bu liǎo? — Sao không đăng nhập được?

可能是密码输错了。 Kěnéng shì mìmǎ shū cuò le. — Có thể đã nhập sai mật khẩu.

- `question_pinyin` · Wèishénme dēnglù bù liǎo? → Wèishénme dēnglù bu liǎo?

不 trong bổ ngữ khả năng 登录不了 đọc nhẹ, 了 đọc liǎo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-038 · v_hsk25_1315 · 货 · PASS

Bài 34 · Nhận hàng từ nhà cung cấp

昨天买的材料到了吗？ Zuótiān mǎi de cáiliào dào le ma? — Vật liệu mua hôm qua đã đến chưa?

货已经送到仓库了。 Huò yǐjīng sòngdào cāngkù le. — Hàng đã được giao đến kho rồi.


货 thay cho vật liệu đã nhắc, 送到 nêu rõ điểm giao.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-039 · v_hsk25_1694 · 数字 · FIXED

Bài 35 · Đối chiếu bảng ca

这份报告哪里不对？ Zhè fèn bàogào nǎlǐ bú duì? — Báo cáo này sai chỗ nào?

第二行的数字写错了。 Dì èr háng de shùzì xiě cuò le. — Con số ở hàng thứ hai bị ghi sai.

- `question_pinyin` · Zhè fèn bàogào nǎli bú duì? → Zhè fèn bàogào nǎlǐ bú duì?

行 đọc háng khi chỉ dòng trong báo cáo. 数字 là số bị ghi sai. Dùng nǎlǐ cho 哪里 để nhất quán với mục từ, cách ghi của CVDICT và các câu hỏi cùng từ. Giữ thanh từ vựng của hai âm tiết thanh ba.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-040 · v_guiding_01 · 规定 · PASS

Bài 6 · Nội quy giờ nghỉ

中午几点可以休息？ Zhōngwǔ jǐ diǎn kěyǐ xiūxi? — Buổi trưa mấy giờ được nghỉ?

公司规定十二点休息。 Gōngsī guīdìng shí'èr diǎn xiūxi. — Công ty quy định nghỉ lúc mười hai giờ.


规定 dùng như động từ nêu giờ nghỉ, 十二 có dấu tách âm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-041 · v_hsk25_1935 · 证明 · FIXED

Bài 14 · Bằng chứng trong tranh luận

怎么知道他说的是真的？ Zěnme zhīdào tā shuō de shì zhēn de? — Làm sao biết điều anh ấy nói là thật?

这张照片可以证明。 Zhè zhāng zhàopiàn kěyǐ zhèngmíng. — Bức ảnh này có thể chứng minh.

- `usage_note_vi` · Chứng minh, chuyển nghĩa động từ cùng ID → Sau 可以, 证明 là động từ “chứng minh”. Điều cần chứng minh đã có trong câu hỏi.

证明 làm động từ khi nêu ảnh chứng minh lời nói. Bỏ chú thích kỹ thuật dành cho biên tập viên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-042 · v_hsk25_1846 · 研究 · PASS

Bài 14 · Tìm hiểu thói quen học

为什么要问这么多学生？ Wèishénme yào wèn zhème duō xuésheng? — Vì sao cần hỏi nhiều học sinh như vậy?

我们想研究他们的学习习惯。 Wǒmen xiǎng yánjiū tāmen de xuéxí xíguàn. — Chúng tôi muốn nghiên cứu thói quen học của họ.


研究 nhận cụm 学习习惯 làm tân ngữ, giải thích mục đích hỏi nhiều người.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-043 · v_hsk25_1113 · 答案 · PASS

Bài 51 · Đọc hiểu đoạn thông báo

这道题该怎么做？ Zhè dào tí gāi zěnme zuò? — Câu này nên làm thế nào?

先读通知，再找答案。 Xiān dú tōngzhī, zài zhǎo dá'àn. — Đọc thông báo trước, rồi tìm đáp án.


先…再… sắp xếp các bước tìm đáp án, dấu tách âm trong dá'àn phù hợp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-044 · v_hsk25_1269 · 关键 · FIXED

Bài 30 · Trao đổi cách luyện nói

怎样才能说好汉语？ Zěnyàng cái néng shuō hǎo Hànyǔ? — Làm thế nào mới nói tốt tiếng Trung được?

多练习是关键。 Duō liànxí shì guānjiàn. — Luyện tập nhiều là mấu chốt.

- `new_context_vi` · Quan điểm học nghề → Trao đổi cách luyện nói
- `question_zh` · 怎样学会一项新技术？ → 怎样才能说好汉语？
- `question_pinyin` · Zěnyàng xuéhuì yí xiàng xīn jìshù? → Zěnyàng cái néng shuō hǎo Hànyǔ?
- `question_vi` · Làm sao học được một kỹ thuật mới? → Làm thế nào mới nói tốt tiếng Trung được?

Chuyển khỏi chủ đề học kỹ thuật vốn đã có ở bài gốc để luyện 关键 với kỹ năng nói.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-045 · v_hsk25_1214 · 复杂 · PASS

Bài 20 · Tình huống hư cấu: nghe hướng dẫn viên tại di tích

导游刚才讲的内容好懂吗？ Dǎoyóu gāngcái jiǎng de nèiróng hǎo dǒng ma? — Nội dung hướng dẫn viên vừa nói có dễ hiểu không?

内容有点儿复杂。 Nèiróng yǒudiǎnr fùzá. — Nội dung hơi phức tạp.


有点儿复杂 đánh giá mức độ khó hiểu khi nghe hướng dẫn viên, có âm uốn lưỡi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-046 · v_hsk25_1639 · 社会 · FIXED

Bài 30 · Thảo luận lợi ích của việc theo dõi tin tức

年轻人为什么要关心新闻？ Niánqīngrén wèishénme yào guānxīn xīnwén? — Vì sao người trẻ cần quan tâm tin tức?

这样可以更了解社会。 Zhèyàng kěyǐ gèng liǎojiě shèhuì. — Như vậy có thể hiểu xã hội hơn.

- `new_context_vi` · Quan điểm về mạng → Thảo luận lợi ích của việc theo dõi tin tức

Thay tên chủ đề vì hội thoại hỏi về tin tức, không nêu phương tiện tiếp cận.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-047 · v_hsk25_1333 · 记者 · PASS

Bài 30 · Phỏng vấn sự kiện trường

谁来采访这次活动？ Shéi lái cǎifǎng zhè cì huódòng? — Ai đến đưa tin về hoạt động này?

一位记者明天来。 Yí wèi jìzhě míngtiān lái. — Một phóng viên sẽ đến ngày mai.


一位记者 trả lời rõ người tới đưa tin, 一 đọc yí trước wèi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-048 · v_hsk25_1736 · 条件 · PASS

Bài 14 · Điều kiện chọn việc

你选工作的标准是什么？ Nǐ xuǎn gōngzuò de biāozhǔn shì shénme? — Tiêu chuẩn chọn việc của bạn là gì?

工作条件比工资更重要。 Gōngzuò tiáojiàn bǐ gōngzī gèng zhòngyào. — Điều kiện làm việc quan trọng hơn lương.


比…更 cho biết người nói ưu tiên điều kiện làm việc hơn mức lương.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-049 · v_hsk25_1071 · 产生 · PASS

Bài 30 · Thảo luận quảng cáo trên mạng

假的广告有什么影响？ Jiǎ de guǎnggào yǒu shénme yǐngxiǎng? — Quảng cáo giả có ảnh hưởng gì?

可能让人对商品产生错误的印象。 Kěnéng ràng rén duì shāngpǐn chǎnshēng cuòwù de yìnxiàng. — Có thể khiến người ta có ấn tượng sai về sản phẩm.


产生…印象 phù hợp với hậu quả có thể xảy ra, giữ sắc thái khả năng của 可能.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B01-050 · v_hsk25_1426 · 科学 · PASS

Bài 30 · Đọc sách kiến thức

这种书主要讲什么？ Zhè zhǒng shū zhǔyào jiǎng shénme? — Loại sách này chủ yếu nói về gì?

主要介绍简单的科学知识。 Zhǔyào jièshào jiǎndān de kēxué zhīshi. — Chủ yếu giới thiệu kiến thức khoa học đơn giản.


科学知识 là cụm danh từ chỉ kiến thức khoa học, âm tiết sau của 知识 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 02 · 50 mục

### D02-B02-001 · v_hsk25_1970 · 转 · PASS

Bài 76 · Đổi hướng trong siêu thị

请问收银台在哪儿？ Qǐngwèn shōuyíntái zài nǎr? — Xin hỏi quầy thu ngân ở đâu?

往左转就能看见。 Wǎng zuǒ zhuǎn jiù néng kànjiàn. — Rẽ trái là nhìn thấy.


转 đọc zhuǎn khi chỉ hướng rẽ, mốc cần tìm là quầy thu ngân.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-002 · v_hsk25_1197 · 放弃 · PASS

Bài 29 · Học bơi

游泳太难了，要继续学吗？ Yóuyǒng tài nán le, yào jìxù xué ma? — Bơi khó quá, có học tiếp không?

我不想放弃，再试试吧。 Wǒ bù xiǎng fàngqì, zài shìshi ba. — Tôi không muốn bỏ cuộc, thử thêm nhé.


不想放弃 là lời quyết tâm học tiếp, âm cuối 试试 nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-003 · v_hsk25_1342 · 加油 · PASS

Bài 54 · Trạm xăng khi đi chơi

车里还有多少油？ Chē lǐ hái yǒu duōshao yóu? — Xe còn bao nhiêu xăng?

不多了，我们先去加油。 Bù duō le, wǒmen xiān qù jiāyóu. — Không còn nhiều, mình đi đổ xăng trước.


加油 ở trạm xăng là tiếp nhiên liệu, tạo đối chiếu tốt với nghĩa cổ vũ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-004 · v_hsk25_1660 · 实际上 · PASS

Bài 56 · Nhận hàng tại nhà

你以为今天能收到吗？ Nǐ yǐwéi jīntiān néng shōudào ma? — Bạn tưởng hôm nay nhận được à?

实际上我昨天就收到了。 Shíjìshàng wǒ zuótiān jiù shōudào le. — Thực ra hôm qua tôi nhận được rồi.


实际上 và 昨天就 đính chính dự đoán thời điểm nhận hàng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-005 · v_hsk25_1459 · 冷静 · PASS

Bài 24 · Đợi hành lý thất lạc

我的行李不见了，怎么办？ Wǒ de xíngli bú jiàn le, zěnme bàn? — Hành lý của tôi mất rồi, làm sao đây?

先冷静一下，我们去问工作人员。 Xiān lěngjìng yíxià, wǒmen qù wèn gōngzuò rényuán. — Bình tĩnh chút đã, mình đi hỏi nhân viên.


冷静一下 giúp trấn an người mất hành lý trước khi đề xuất cách xử lý.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-006 · v_hsk25_1615 · 扔 · PASS

Bài 37 · Dọn tủ quần áo

这件旧衣服还要吗？ Zhè jiàn jiù yīfu hái yào ma? — Bạn còn cần cái áo cũ này không?

别扔，我还可以穿。 Bié rēng, wǒ hái kěyǐ chuān. — Đừng vứt, tôi còn mặc được.


别扔 là lời ngăn vứt áo, 还 nêu lý do giữ lại.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-007 · v_hsk25_1965 · 祝 · PASS

Bài 54 · Tiễn người thân đi xa

我明天出发，你会来送我吗？ Wǒ míngtiān chūfā, nǐ huì lái sòng wǒ ma? — Ngày mai tôi đi, bạn sẽ đến tiễn tôi chứ?

会的，祝你一路平安！ Huì de, zhù nǐ yí lù píng'ān! — Có chứ, chúc bạn đi đường bình an!


祝你一路平安 đúng vai người tiễn, 一 trước 路 đọc yí.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-008 · v_hsk25_1505 · 梦 · FIXED

Bài 65 · Kể lại giấc mơ cho bạn vào buổi sáng

你昨晚睡得好吗？ Nǐ zuówǎn shuì de hǎo ma? — Bạn ngủ ngon đêm qua không?

还好，我做了个梦，梦见自己会飞。 Hái hǎo, wǒ zuò le ge mèng, mèngjiàn zìjǐ huì fēi. — Tôi ngủ khá ngon. Tôi mơ thấy mình biết bay.

- `new_context_vi` · Kể buổi sáng → Kể lại giấc mơ cho bạn vào buổi sáng
- `model_zh` · 还好，我做了一个奇怪的梦。 → 还好，我做了个梦，梦见自己会飞。
- `model_pinyin` · Hái hǎo, wǒ zuò le yí ge qíguài de mèng. → Hái hǎo, wǒ zuò le ge mèng, mèngjiàn zìjǐ huì fēi.
- `model_vi` · Khá ổn, tôi có một giấc mơ kỳ lạ. → Tôi ngủ khá ngon. Tôi mơ thấy mình biết bay.

Nêu cụ thể cảnh trong giấc mơ để phân biệt câu hỏi buổi sáng với giấc mơ ngắm sao ở bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-009 · v_hsk25_1247 · 各位 · PASS

Bài 13 · Mở buổi họp lớp

同学们都到了，你能先说几句吗？ Tóngxuémen dōu dào le, nǐ néng xiān shuō jǐ jù ma? — Các bạn đến đủ rồi, bạn nói vài câu trước được không?

各位同学，大家好！ Gèwèi tóngxué, dàjiā hǎo! — Chào tất cả các bạn!


各位同学 là cách mở lời với cả lớp, giữ câu chào tiếng Việt đã duyệt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-010 · v_hsk25_1570 · 气 · PASS

Bài 55 · Gọi điện sau cuộc tranh cãi

你们现在还在吵架吗？ Nǐmen xiànzài hái zài chǎojià ma? — Giờ các bạn còn cãi nhau không?

没有，他的气已经消了。 Méiyǒu, tā de qì yǐjīng xiāo le. — Không, anh ấy hết giận rồi.


气消了 diễn tả nguôi giận sau tranh cãi, khác tình huống đội bóng thua.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-011 · v_hsk25_1264 · 姑娘 · PASS

Bài 25 · Tìm bạn ở quán cà phê

你在等谁呢？ Nǐ zài děng shéi ne? — Bạn đang đợi ai thế?

等那位戴眼镜的姑娘。 Děng nà wèi dài yǎnjìng de gūniang. — Đợi cô gái đeo kính kia.


姑娘 dùng để nhận diện người đang đợi, âm niang đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-012 · v_hsk25_1860 · 钥匙 · PASS

Bài 32 · Ra khỏi nhà

我们可以走了吗？ Wǒmen kěyǐ zǒu le ma? — Chúng mình đi được chưa?

等一下，我还没拿钥匙。 Děng yíxià, wǒ hái méi ná yàoshi. — Chờ chút, tôi chưa lấy chìa khóa.


还没拿钥匙 giải thích vì sao chưa thể đi ngay, 匙 đọc nhẹ trong 钥匙.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-013 · v_hsk25_1326 · 即使 · PASS

Bài 7 · Đi thăm bạn dù trời mưa

下雨的话，你还来吗？ Xiàyǔ de huà, nǐ hái lái ma? — Nếu trời mưa, bạn vẫn đến chứ?

即使下雨，我也会来。 Jíshǐ xiàyǔ, wǒ yě huì lái. — Dù trời mưa, tôi vẫn sẽ đến.


即使…也… nêu giả định trời mưa và ý định không đổi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-014 · v_hsk25_1144 · 道歉 · PASS

Bài 24 · Va phải người ở cửa hàng

你不小心碰到别人了，怎么办？ Nǐ bù xiǎoxīn pèngdào biérén le, zěnme bàn? — Bạn lỡ va phải người khác, làm sao đây?

我应该向他道歉。 Wǒ yīnggāi xiàng tā dàoqiàn. — Tôi nên xin lỗi anh ấy.


向他道歉 xác định người nhận lời xin lỗi sau va chạm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-015 · v_hsk25_1664 · 实在 · FIXED

Bài 39 · Hàng người mua vé quá dài

还想继续排队吗？ Hái xiǎng jìxù páiduì ma? — Còn muốn xếp hàng tiếp không?

人实在太多了，改天再来吧。 Rén shízài tài duō le, gǎitiān zài lái ba. — Đông quá, hôm khác mình quay lại nhé.

- `new_context_vi` · Xếp hàng mua vé dài → Hàng người mua vé quá dài
- `model_vi` · Người thật sự quá đông, hôm khác lại đến nhé. → Đông quá, hôm khác mình quay lại nhé.

Sửa vị trí bổ ngữ tiếng Việt để “dài” chỉ hàng người. Dùng lời rủ tự nhiên hơn khi đổi ngày.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-016 · v_hsk25_1338 · 加入 · PASS

Bài 39 · Tham gia nhóm chạy bộ

你周末想和我们一起跑步吗？ Nǐ zhōumò xiǎng hé wǒmen yìqǐ pǎobù ma? — Cuối tuần bạn muốn chạy cùng chúng tôi không?

我想加入你们的跑步小组。 Wǒ xiǎng jiārù nǐmen de pǎobù xiǎozǔ. — Tôi muốn tham gia nhóm chạy bộ của các bạn.


加入 nhận tên nhóm, câu đáp mở rộng lời mời chạy cùng thành ý định gia nhập.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-017 · v_hsk25_1901 · 原谅 · PASS

Bài 24 · Lỡ quên lời hẹn

你忘了今天的约会？ Nǐ wàng le jīntiān de yuēhuì? — Bạn quên cuộc hẹn hôm nay à?

对不起，希望你能原谅我。 Duìbuqǐ, xīwàng nǐ néng yuánliàng wǒ. — Xin lỗi, mong bạn có thể tha thứ cho tôi.


原谅我 dùng để xin tha thứ khi lỡ hẹn, 不 trong 对不起 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-018 · v_hsk25_1492 · 乱 · PASS

Bài 62 · Sắp xếp phòng ngủ

你的房间怎么了？ Nǐ de fángjiān zěnme le? — Phòng của bạn làm sao thế?

有点儿乱，我马上收拾。 Yǒudiǎnr luàn, wǒ mǎshàng shōushi. — Hơi bừa bộn, tôi dọn ngay.


乱 tả tình trạng phòng, 一点儿 ở dạng khẩu ngữ rút gọn 有点儿.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-019 · v_hsk25_1345 · 假 · PASS

Bài 48 · Kiểm tin nhắn bất thường

这个消息是真的吗？ Zhège xiāoxi shì zhēn de ma? — Tin này có thật không?

我觉得这个消息是假的。 Wǒ juéde zhège xiāoxi shì jiǎ de. — Tôi nghĩ tin này là giả.


假 đọc jiǎ khi bác độ xác thực của tin, không dùng jià chỉ nghỉ phép.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-020 · v_hsk25_1111 · 答应 · PASS

Bài 45 · Nhờ bạn trông mèo

你明天能帮我照顾猫吗？ Nǐ míngtiān néng bāng wǒ zhàogù māo ma? — Ngày mai bạn có thể giúp tôi chăm mèo không?

我已经答应你了，放心吧。 Wǒ yǐjīng dāying nǐ le, fàngxīn ba. — Tôi đã hứa với bạn rồi, yên tâm nhé.


Đã hứa trông mèo nên dùng 答应…了 và lời trấn an 放心吧.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-021 · v_hsk25_1621 · 日子 · PASS

Bài 19 · Cuộc sống sau khi chuyển nhà

你搬家以后过得怎么样？ Nǐ bānjiā yǐhòu guò de zěnmeyàng? — Sau khi chuyển nhà bạn sống thế nào?

现在的日子过得很舒服。 Xiànzài de rìzi guò de hěn shūfu. — Cuộc sống bây giờ rất thoải mái.


日子 là cuộc sống sau chuyển nhà, 过得 dẫn đánh giá về mức độ thoải mái.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-022 · v_hsk25_1848 · 严重 · PASS

Bài 2 · Kể về chiếc điện thoại rơi

手机掉下去以后还能用吗？ Shǒujī diào xiàqu yǐhòu hái néng yòng ma? — Điện thoại rơi xuống rồi còn dùng được không?

问题不严重，还能用。 Wèntí bù yánzhòng, hái néng yòng. — Vấn đề không nghiêm trọng, vẫn dùng được.


不严重 giúp đánh giá tình trạng điện thoại, 还 xác nhận vẫn dùng được.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-023 · v_hsk25_1758 · 脱 · PASS

Bài 65 · Vào nhà bạn

进门以前需要做什么？ Jìnmén yǐqián xūyào zuò shénme? — Trước khi vào nhà cần làm gì?

请先脱鞋。 Qǐng xiān tuō xié. — Xin cởi giày trước.


请先脱鞋 là lời nhắc lịch sự trước khi vào nhà.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-024 · v_hsk25_1180 · 多么 · PASS

Bài 57 · Ngắm hoàng hôn

你觉得今天的天空怎么样？ Nǐ juéde jīntiān de tiānkōng zěnmeyàng? — Bạn thấy bầu trời hôm nay thế nào?

多么漂亮的天空啊！ Duōme piàoliang de tiānkōng a! — Bầu trời đẹp biết bao!


多么…啊 tạo câu cảm thán về bầu trời, không diễn đạt câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-025 · v_hsk25_1617 · 仍然 · PASS

Bài 15 · Mưa kéo dài

雨小一点儿了吗？ Yǔ xiǎo yìdiǎnr le ma? — Mưa đã nhỏ đi chút chưa?

外面仍然在下大雨。 Wàimian réngrán zài xià dàyǔ. — Bên ngoài vẫn đang mưa to.


仍然在下大雨 diễn đạt mưa tiếp diễn và trả lời gián tiếp là chưa ngớt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-026 · v_hsk25_1892 · 有效 · PASS

Bài 40 · Đánh giá thay đổi quy trình

这个方法减少了错误吗？ Zhège fāngfǎ jiǎnshǎo le cuòwù ma? — Cách này đã giảm sai sót chưa?

从记录来看，这个方法很有效。 Cóng jìlù lái kàn, zhège fāngfǎ hěn yǒuxiào. — Theo ghi chép, cách này khá hiệu quả.


从记录来看 nêu căn cứ về hiệu quả, không thêm tỷ lệ giảm sai sót.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-027 · v_hsk25_1961 · 重点 · FIXED

Bài 40 · Tóm tắt báo cáo sáng

报告这么长，怎么才能说得简单一点儿？ Bàogào zhème cháng, zěnme cái néng shuō de jiǎndān yìdiǎnr? — Báo cáo dài thế này thì làm sao trình bày cho ngắn gọn hơn?

先说重点，再说明原因。 Xiān shuō zhòngdiǎn, zài shuōmíng yuányīn. — Nêu ý chính trước, rồi giải thích lý do.

- `question_zh` · 这么长的报告怎么说得简单一点儿？ → 报告这么长，怎么才能说得简单一点儿？
- `question_pinyin` · Zhème cháng de bàogào zěnme shuō de jiǎndān yìdiǎnr? → Bàogào zhème cháng, zěnme cái néng shuō de jiǎndān yìdiǎnr?
- `question_vi` · Báo cáo dài thế này nói ngắn hơn thế nào? → Báo cáo dài thế này thì làm sao trình bày cho ngắn gọn hơn?
- `model_vi` · Nêu trọng điểm trước, rồi giải thích nguyên nhân. → Nêu ý chính trước, rồi giải thích lý do.

Sửa cách hỏi để gợi cách trình bày báo cáo ngắn gọn và tự nhiên trong cuộc họp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-028 · v_hsk25_1510 · 面试 · FIXED

Bài 6 · Tuyển nhân viên kiểm hàng

那个新来的员工是谁选的？ Nàge xīn lái de yuángōng shì shéi xuǎn de? — Ai chọn nhân viên mới đó?

负责人昨天面试了他，最后是谁选的，我不清楚。 Fùzérén zuótiān miànshì le tā, zuìhòu shì shéi xuǎn de, wǒ bù qīngchu. — Hôm qua người phụ trách đã phỏng vấn anh ấy. Tôi không rõ cuối cùng ai là người chọn.

- `model_zh` · 负责人昨天面试了他。 → 负责人昨天面试了他，最后是谁选的，我不清楚。
- `model_pinyin` · Fùzérén zuótiān miànshì le tā. → Fùzérén zuótiān miànshì le tā, zuìhòu shì shéi xuǎn de, wǒ bù qīngchu.
- `model_vi` · Hôm qua người phụ trách đã phỏng vấn anh ấy. → Hôm qua người phụ trách đã phỏng vấn anh ấy. Tôi không rõ cuối cùng ai là người chọn.
- `usage_note_vi` · Phỏng vấn → 面试 là phỏng vấn. Chỉ biết ai phỏng vấn thì chưa thể kết luận ai quyết định tuyển.

Giữ câu đáp gián tiếp và thêm giới hạn suy luận. Người phỏng vấn chưa chắc là người chọn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-029 · v_hsk25_1676 · 适应 · FIXED

Bài 6 · Đổi máy móc sản xuất

新设备用起来顺利吗？ Xīn shèbèi yòng qǐlai shùnlì ma? — Bạn dùng thiết bị mới có thuận lợi không?

我还需要时间适应。 Wǒ hái xūyào shíjiān shìyìng. — Tôi còn cần thời gian thích nghi.

- `question_vi` · Thiết bị mới dùng thuận lợi không? → Bạn dùng thiết bị mới có thuận lợi không?

Điều chỉnh lời Việt để tự nhiên khi hỏi về việc dùng thiết bị, 适应 là quen dần.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-030 · v_hsk25_1548 · 判断 · PASS

Bài 35 · Đánh giá lỗi bằng hồ sơ

这次错误是谁造成的？ Zhè cì cuòwù shì shéi zàochéng de? — Ai gây ra sai sót lần này?

先看记录，现在还不能判断。 Xiān kàn jìlù, xiànzài hái bù néng pànduàn. — Xem ghi chép trước, bây giờ chưa thể kết luận.


还不能判断 giữ đúng ý tạm hoãn kết luận ai gây lỗi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-031 · v_hsk25_1126 · 大量 · PASS

Bài 34 · Chuẩn bị vật liệu đóng gói

下个月要准备多少纸箱？ Xià ge yuè yào zhǔnbèi duōshao zhǐxiāng? — Tháng sau cần chuẩn bị bao nhiêu thùng giấy?

新产品需要大量纸箱。 Xīn chǎnpǐn xūyào dàliàng zhǐxiāng. — Sản phẩm mới cần số lượng lớn thùng giấy.


大量 chỉ số lượng lớn, không ép người đáp đưa ra một con số.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-032 · v_hsk25_1603 · 缺 · PASS

Bài 75 · Chuẩn bị buổi đào tạo

今天哪个小组不能开始学习？ Jīntiān nǎge xiǎozǔ bù néng kāishǐ xuéxí? — Hôm nay nhóm nào chưa thể bắt đầu học?

第二组还缺一位老师。 Dì'èr zǔ hái quē yí wèi lǎoshī. — Nhóm hai còn thiếu một giáo viên.


第二组 nêu nhóm cần đợi, 缺一位老师 cho biết lý do.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-033 · v_hsk25_1807 · 详细 · FIXED

Bài 41 · Gửi kết quả kiểm hàng

顾客对检查报告有什么要求？ Gùkè duì jiǎnchá bàogào yǒu shénme yāoqiú? — Khách hàng có yêu cầu gì về báo cáo kiểm tra?

他希望收到一份详细的报告。 Tā xīwàng shōudào yí fèn xiángxì de bàogào. — Anh ấy mong nhận được một bản báo cáo chi tiết.

- `question_zh` · 顾客想知道什么情况？ → 顾客对检查报告有什么要求？
- `question_pinyin` · Gùkè xiǎng zhīdào shénme qíngkuàng? → Gùkè duì jiǎnchá bàogào yǒu shénme yāoqiú?
- `question_vi` · Khách hàng muốn biết tình hình gì? → Khách hàng có yêu cầu gì về báo cáo kiểm tra?

Hỏi thẳng mong muốn của khách để câu đáp về hình thức báo cáo trả lời đúng yêu cầu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-034 · v_hsk25_1472 · 量 · PASS

Bài 35 · Đo bàn làm việc

这张桌子能放在这里吗？ Zhè zhāng zhuōzi néng fàng zài zhèlǐ ma? — Có đặt được chiếc bàn này ở đây không?

我先量一下它的宽度。 Wǒ xiān liáng yíxià tā de kuāndù. — Để tôi đo chiều rộng của nó trước.


量 đọc liáng khi đo chiều rộng bàn, 一下 đọc yíxià.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-035 · v_hsk25_1771 · 为 · PASS

Bài 35 · Xác định số liệu bàn giao

表上的数和实际的数不同，怎么办？ Biǎo shang de shù hé shíjì de shù bù tóng, zěnme bàn? — Số trên bảng khác số thực tế, làm sao đây?

我们以实际数量为准。 Wǒmen yǐ shíjì shùliàng wéi zhǔn. — Chúng ta lấy số lượng thực tế làm chuẩn.


以…为准 nêu tiêu chí đối chiếu số liệu, 为 đọc wéi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-036 · v_hsk25_1447 · 拉 · PASS

Bài 67 · Di chuyển thùng dụng cụ rỗng

这个空箱子怎么移过去？ Zhège kōng xiāngzi zěnme yí guòqu? — Di chuyển cái thùng rỗng này qua đó thế nào?

我来拉，你帮我看着。 Wǒ lái lā, nǐ bāng wǒ kànzhe. — Để tôi kéo, bạn giúp tôi trông chừng.


拉 là hành động kéo thùng, lời đáp phân công người còn lại quan sát.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-037 · v_hsk25_1598 · 全 · PASS

Bài 36 · Kiểm tra hồ sơ ca

今天的表都填好了吗？ Jīntiān de biǎo dōu tián hǎo le ma? — Các bảng hôm nay điền xong hết chưa?

全填好了，可以交给负责人。 Quán tián hǎo le, kěyǐ jiāo gěi fùzérén. — Điền hết rồi, có thể giao cho người phụ trách.


全 trước 填好 nhấn mạnh toàn bộ biểu mẫu đã xong.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-038 · v_hsk25_1491 · 律师 · FIXED

Bài 62 · Đón khách mời đến đào tạo nhân viên

今天谁来给新员工讲法律知识？ Jīntiān shéi lái gěi xīn yuángōng jiǎng fǎlǜ zhīshi? — Hôm nay ai sẽ đến phổ biến kiến thức pháp luật cho nhân viên mới?

公司请了一位律师。 Gōngsī qǐng le yí wèi lǜshī. — Công ty đã mời một luật sư.

- `new_context_vi` · Cần xem điều khoản thuê xưởng → Đón khách mời đến đào tạo nhân viên
- `question_zh` · 这个合同有一条看不懂，找谁问？ → 今天谁来给新员工讲法律知识？
- `question_pinyin` · Zhège hétóng yǒu yì tiáo kàn bu dǒng, zhǎo shéi wèn? → Jīntiān shéi lái gěi xīn yuángōng jiǎng fǎlǜ zhīshi?
- `question_vi` · Hợp đồng có một điều không hiểu, hỏi ai? → Hôm nay ai sẽ đến phổ biến kiến thức pháp luật cho nhân viên mới?
- `model_zh` · 我们可以请律师看看。 → 公司请了一位律师。
- `model_pinyin` · Wǒmen kěyǐ qǐng lǜshī kànkan. → Gōngsī qǐng le yí wèi lǜshī.
- `model_vi` · Có thể nhờ luật sư xem giúp. → Công ty đã mời một luật sư.
- `usage_note_vi` · Luật sư, bài ngôn ngữ → Dùng 一位律师 để giới thiệu một luật sư một cách lịch sự.

Tránh lặp cảnh đọc hợp đồng với luật sư trong bài gốc. Chuyển sang hỏi nghề của khách mời buổi đào tạo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-039 · v_hsk25_1654 · 失去 · FIXED

Bài 29 · Trao đổi về rủi ro gửi hàng trễ

为什么大家都很重视按时发货？ Wèishénme dàjiā dōu hěn zhòngshì ànshí fāhuò? — Vì sao mọi người đều coi trọng việc gửi hàng đúng hạn?

晚了可能会失去顾客的信任。 Wǎn le kěnéng huì shīqù gùkè de xìnrèn. — Gửi trễ có thể khiến ta mất lòng tin của khách hàng.

- `new_context_vi` · Đánh giá giao hàng trễ → Trao đổi về rủi ro gửi hàng trễ
- `question_vi` · Sao mọi người coi trọng giao hàng đúng hạn? → Vì sao mọi người đều coi trọng việc gửi hàng đúng hạn?
- `model_vi` · Trễ có thể mất lòng tin của khách. → Gửi trễ có thể khiến ta mất lòng tin của khách hàng.

发货 là gửi hàng đi, không khẳng định người mua đã nhận. Giữ sắc thái có thể của 可能.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-040 · v_hsk25_1646 · 生 · PASS

Bài 77 · Đồng nghiệp nghỉ thai sản

她这几个月为什么不上班？ Tā zhè jǐ ge yuè wèishénme bú shàngbān? — Mấy tháng này sao cô ấy không đi làm?

她刚生了孩子，正在休假。 Tā gāng shēng le háizi, zhèngzài xiūjià. — Cô ấy vừa sinh con, đang nghỉ phép.


生了孩子 đi với 休假 giải thích lý do đồng nghiệp vắng mặt. Người nghỉ là người sinh con.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-041 · v_hsk25_1669 · 市场 · FIXED

Bài 30 · Quảng cáo thực phẩm địa phương

这种本地食品为什么还要做广告？ Zhè zhǒng běndì shípǐn wèishénme hái yào zuò guǎnggào? — Sao thực phẩm địa phương này vẫn cần quảng cáo?

商店想打开新的市场。 Shāngdiàn xiǎng dǎkāi xīn de shìchǎng. — Cửa hàng muốn mở thị trường mới.

- `new_context_vi` · Thảo luận hàng truyền thống → Quảng cáo thực phẩm địa phương

Khớp chủ đề với thực phẩm địa phương, chưa có căn cứ gọi là món truyền thống.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-042 · v_hsk25_1405 · 竞争 · FIXED

Bài 30 · Bàn mô hình cửa hàng nhỏ

这条街上又开了几家咖啡店，老板们会担心吗？ Zhè tiáo jiē shang yòu kāi le jǐ jiā kāfēidiàn, lǎobǎnmen huì dānxīn ma? — Phố này vừa có thêm mấy quán cà phê. Các chủ quán có lo không?

店多了，竞争也更激烈了。 Diàn duō le, jìngzhēng yě gèng jīliè le. — Quán nhiều hơn, cạnh tranh cũng gay gắt hơn.

- `question_zh` · 这条街为什么开了这么多咖啡店？ → 这条街上又开了几家咖啡店，老板们会担心吗？
- `question_pinyin` · Zhè tiáo jiē wèishénme kāi le zhème duō kāfēidiàn? → Zhè tiáo jiē shang yòu kāi le jǐ jiā kāfēidiàn, lǎobǎnmen huì dānxīn ma?
- `question_vi` · Sao con phố này có nhiều quán cà phê vậy? → Phố này vừa có thêm mấy quán cà phê. Các chủ quán có lo không?
- `usage_note_vi` · Cạnh tranh, tình huống giả định → 竞争更激烈 là cạnh tranh gay gắt hơn. Câu đáp nêu lý do có thể khiến chủ quán lo.
- `model_vi` · Cửa hàng nhiều hơn, cạnh tranh cũng gay gắt hơn. → Quán nhiều hơn, cạnh tranh cũng gay gắt hơn.

Bản cũ hỏi nguyên nhân mở quán nhưng đáp về hệ quả. Đổi sang hỏi ảnh hưởng với chủ quán, giữ nhãn đáp gián tiếp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-043 · v_hsk25_1396 · 经济 · PASS

Bài 30 · Tác động của du lịch địa phương

游客多了对当地有什么好处？ Yóukè duō le duì dāngdì yǒu shénme hǎochu? — Khách du lịch đông hơn có lợi gì cho địa phương?

旅游可以帮助当地经济发展。 Lǚyóu kěyǐ bāngzhù dāngdì jīngjì fāzhǎn. — Du lịch có thể giúp kinh tế địa phương phát triển.


经济发展 nêu lợi ích có thể có của du lịch, không khẳng định kết quả chắc chắn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-044 · v_hsk25_1710 · 随着 · FIXED

Bài 30 · Nhận xét thay đổi thói quen

为什么现在很多人用手机付款？ Wèishénme xiànzài hěn duō rén yòng shǒujī fùkuǎn? — Sao hiện nay nhiều người dùng điện thoại thanh toán?

随着技术的发展，付款更方便了。 Suízhe jìshù de fāzhǎn, fùkuǎn gèng fāngbiàn le. — Cùng với sự phát triển của công nghệ, việc thanh toán đã tiện hơn.

- `model_vi` · Cùng với phát triển công nghệ, thanh toán tiện hơn. → Cùng với sự phát triển của công nghệ, việc thanh toán đã tiện hơn.

Sửa cụm dịch thiếu từ “sự”, giữ quan hệ biến đổi theo thời gian của 随着.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-045 · v_hsk25_1804 · 相反 · PASS

Bài 69 · Tranh luận về làm việc ở nhà

你也觉得在家工作没意思吗？ Nǐ yě juéde zài jiā gōngzuò méi yìsi ma? — Bạn cũng thấy làm ở nhà không thú vị à?

正好相反，我很喜欢。 Zhènghǎo xiāngfǎn, wǒ hěn xǐhuan. — Hoàn toàn ngược lại, tôi rất thích.


正好相反 bác giả định không thích làm ở nhà và nêu ý kiến đối lập.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-046 · v_hsk25_1321 · 基础 · PASS

Bài 20 · Học nghề

完全不会用电脑，可以报名吗？ Wánquán bú huì yòng diànnǎo, kěyǐ bàomíng ma? — Hoàn toàn không biết dùng máy tính, có đăng ký được không?

可以，这门课从基础教起。 Kěyǐ, zhè mén kè cóng jīchǔ jiāoqǐ. — Được, khóa này dạy từ cơ bản.


从基础教起 chỉ dạy từ đầu, 教 ở đây đọc jiāo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-047 · v_hsk25_1320 · 基本上 · FIXED

Bài 20 · Đọc bản tin

这篇新闻你都看懂了吗？ Zhè piān xīnwén nǐ dōu kàn dǒng le ma? — Bạn đã đọc hiểu hết bản tin này chưa?

基本上看懂了，还有几个生词。 Jīběnshàng kàn dǒng le, hái yǒu jǐ ge shēngcí. — Về cơ bản đã hiểu, còn vài từ mới.

- `question_vi` · Bạn hiểu hết bài tin này chưa? → Bạn đã đọc hiểu hết bản tin này chưa?

基本上 khẳng định hiểu phần lớn bài tin. Đổi cách gọi tin tiếng Việt cho tự nhiên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-048 · v_hsk25_1467 · 例子 · FIXED

Bài 20 · Hỏi lại khi nghe giảng trên lớp

你听懂这句话的意思了吗？ Nǐ tīng dǒng zhè jù huà de yìsi le ma? — Bạn hiểu ý nghĩa của câu này chưa?

老师能举个例子吗？ Lǎoshī néng jǔ ge lìzi ma? — Thầy/cô có thể nêu một ví dụ không?

- `new_context_vi` · Giải thích một tục ngữ → Hỏi lại khi nghe giảng trên lớp
- `usage_note_vi` · Ví dụ; chỉ hướng luyện, chưa cung cấp tục ngữ → 举个例子 là nêu một ví dụ. Xin ví dụ là cách gián tiếp cho biết mình muốn hiểu rõ hơn.

Giữ lời xin ví dụ gián tiếp, bỏ ghi chú biên tập không có ích cho người học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-049 · v_hsk25_1337 · 加强 · PASS

Bài 30 · Thảo luận học tập cộng đồng

为什么这个小组每周见一次面？ Wèishénme zhège xiǎozǔ měi zhōu jiàn yí cì miàn? — Sao nhóm này gặp nhau mỗi tuần một lần?

大家想加强交流，互相学习。 Dàjiā xiǎng jiāqiáng jiāoliú, hùxiāng xuéxí. — Mọi người muốn tăng cường trao đổi, học lẫn nhau.


加强交流 nêu mục đích gặp mặt, 一 trong 一次 đọc yí.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B02-050 · v_hsk25_1201 · 分数 · PASS

Bài 14 · Ôn toán bằng tiếng Trung

二分之一属于哪类数？ Èr fēn zhī yī shǔyú nǎ lèi shù? — Một phần hai thuộc loại số nào?

二分之一是一个分数。 Èr fēn zhī yī shì yí ge fēnshù. — Một phần hai là một phân số.


分数 dùng với nghĩa phân số đúng ngữ cảnh. 一 cuối 二分之一 giữ âm yī, khác yí trong 一个.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 03 · 50 mục

### D02-B03-001 · v_hsk25_1906 · 约 · PASS

Bài 56 · Hẹn bạn đi xem nhà

你周六有空吗？ Nǐ zhōuliù yǒu kòng ma? — Thứ Bảy bạn có rảnh không?

我已经约了朋友去看房。 Wǒ yǐjīng yuē le péngyou qù kàn fáng. — Tôi đã hẹn bạn đi xem nhà rồi.


约了朋友去看房 giải thích lịch đã kín bằng hoạt động cụ thể vào thứ Bảy.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-002 · v_hsk25_1222 · 赶 · PASS

Bài 50 · Vội đi khám bệnh

你怎么走得这么快？ Nǐ zěnme zǒu de zhème kuài? — Sao bạn đi nhanh thế?

我得赶地铁去看医生。 Wǒ děi gǎn dìtiě qù kàn yīshēng. — Tôi phải vội bắt tàu điện ngầm đi khám bác sĩ.


得 đọc děi để nói cần bắt kịp tàu điện ngầm đi khám.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-003 · v_hsk25_1303 · 怀疑 · PASS

Bài 38 · Tìm chìa khóa thất lạc

钥匙怎么不见了？ Yàoshi zěnme bú jiàn le? — Sao chìa khóa biến mất rồi?

我怀疑自己把它忘在车上了。 Wǒ huáiyí zìjǐ bǎ tā wàng zài chē shang le. — Tôi nghi mình đã để quên nó trên xe.


怀疑 đứng trước phỏng đoán, chưa xác định chắc chìa khóa ở trên xe.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-004 · v_hsk25_1416 · 拒绝 · PASS

Bài 62 · Từ chối lời mời ăn tối

你今晚去邻居家吃饭吗？ Nǐ jīnwǎn qù línjū jiā chīfàn ma? — Tối nay bạn sang nhà hàng xóm ăn cơm không?

我今晚有事，只好拒绝他的邀请。 Wǒ jīnwǎn yǒu shì, zhǐhǎo jùjué tā de yāoqǐng. — Tối nay tôi bận nên đành từ chối lời mời của anh ấy.


只好拒绝 diễn đạt đành từ chối lời mời do bận.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-005 · v_hsk25_1558 · 破 · PASS

Bài 27 · Ô bị thủng khi trời mưa

怎么还是淋湿了？ Zěnme háishi línshī le? — Sao vẫn bị ướt mưa vậy?

我的伞破了一个洞。 Wǒ de sǎn pò le yí ge dòng. — Ô của tôi bị thủng một lỗ.


破了一个洞 giải thích nước mưa lọt qua ô, 一 trước 个 đọc yí.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-006 · v_hsk25_1862 · 夜 · FIXED

Bài 65 · Hỏi thăm sau một đêm ngủ không ngon

你昨天睡得好吗？ Nǐ zuótiān shuì de hǎo ma? — Hôm qua bạn ngủ ngon không?

我一夜都没睡好。 Wǒ yí yè dōu méi shuì hǎo. — Tôi ngủ không ngon suốt cả đêm.

- `new_context_vi` · Mất ngủ vì hàng xóm ồn → Hỏi thăm sau một đêm ngủ không ngon

一夜都没睡好 chỉ ngủ không ngon. Loại nguyên nhân chưa hề nêu và tránh hiểu nhầm hoàn toàn thức trắng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-007 · v_hsk25_1914 · 再次 · FIXED

Bài 18 · Kiểm tra màu hàng sau khi đổi

这次商家有没有发对颜色？ Zhè cì shāngjiā yǒu méiyǒu fā duì yánsè? — Lần này người bán có gửi đúng màu không?

没有，商家再次发错了颜色。 Méiyǒu, shāngjiā zàicì fā cuò le yánsè. — Không, người bán lại gửi nhầm màu rồi.

- `new_context_vi` · Người bán gửi nhầm màu lần nữa → Kiểm tra màu hàng sau khi đổi
- `question_zh` · 这次收到的是对的颜色吗？ → 这次商家有没有发对颜色？
- `question_pinyin` · Zhè cì shōudào de shì duì de yánsè ma? → Zhè cì shāngjiā yǒu méiyǒu fā duì yánsè?
- `question_vi` · Lần này nhận đúng màu chưa? → Lần này người bán có gửi đúng màu không?
- `model_vi` · Chưa, người bán lại gửi nhầm màu lần nữa. → Không, người bán lại gửi nhầm màu rồi.

Ghép câu hỏi có 没有 với lời đáp 没有 để xác nhận màu hàng đã được gửi đúng hay chưa. Bỏ lặp ý “lại” và “lần nữa”.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-008 · v_hsk25_1232 · 感受 · FIXED

Bài 23 · Cảm nhận khi sống một mình

一个人住怎么样？ Yí ge rén zhù zěnmeyàng? — Sống một mình thế nào?

刚开始不习惯，现在我感受到了一个人住的好处。 Gāng kāishǐ bù xíguàn, xiànzài wǒ gǎnshòudào le yí ge rén zhù de hǎochu. — Lúc đầu chưa quen, giờ tôi cảm nhận được lợi ích của việc sống một mình.

- `model_pinyin` · Gāng kāishǐ bù xíguàn, xiànzài wǒ gǎnshòudào le yí ge rén zhù de hǎochù. → Gāng kāishǐ bù xíguàn, xiànzài wǒ gǎnshòudào le yí ge rén zhù de hǎochu.

好处 mang nghĩa lợi ích, âm sau trong khẩu ngữ đọc nhẹ, thống nhất với câu về du lịch ở lô 02.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-009 · v_hsk25_1051 · 不得不 · PASS

Bài 34 · Nhà mất nước, phải ra ngoài ăn

今天还在家做饭吗？ Jīntiān hái zài jiā zuòfàn ma? — Hôm nay vẫn nấu cơm ở nhà chứ?

家里停水了，我不得不出去吃。 Jiā li tíngshuǐ le, wǒ bùdébù chūqu chī. — Nhà mất nước, tôi đành phải ra ngoài ăn.


不得不 nêu tình thế buộc phải ra ngoài ăn vì nhà mất nước.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-010 · v_hsk25_1745 · 通知 · FIXED

Bài 18 · Thông báo sửa thang máy

明天早上电梯还能用吗？ Míngtiān zǎoshang diàntī hái néng yòng ma? — Sáng mai thang máy còn dùng được không?

不能，物业通知我们明早要修电梯。 Bù néng, wùyè tōngzhī wǒmen míngzǎo yào xiū diàntī. — Không, ban quản lý báo cho chúng tôi biết sáng mai sẽ sửa thang máy.

- `question_zh` · 明天电梯还能用吗？ → 明天早上电梯还能用吗？
- `question_pinyin` · Míngtiān diàntī hái néng yòng ma? → Míngtiān zǎoshang diàntī hái néng yòng ma?
- `question_vi` · Ngày mai thang máy còn dùng được không? → Sáng mai thang máy còn dùng được không?
- `model_zh` · 物业通知我们明早要修电梯。 → 不能，物业通知我们明早要修电梯。
- `model_pinyin` · Wùyè tōngzhī wǒmen míngzǎo yào xiū diàntī. → Bù néng, wùyè tōngzhī wǒmen míngzǎo yào xiū diàntī.
- `model_vi` · Ban quản lý thông báo sáng mai sẽ sửa thang máy. → Không, ban quản lý báo cho chúng tôi biết sáng mai sẽ sửa thang máy.

Thông báo sửa vào buổi sáng chưa đủ để kết luận việc sử dụng cả ngày. Hỏi rõ thời điểm và thêm giờ không dùng được.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-011 · v_hsk25_1656 · 失望 · PASS

Bài 24 · Món ăn yêu thích đã hết

最想吃的菜卖完了，你觉得怎么样？ Zuì xiǎng chī de cài mài wán le, nǐ juéde zěnmeyàng? — Món muốn ăn nhất hết rồi, bạn thấy thế nào?

我有点儿失望，不过可以点别的菜。 Wǒ yǒudiǎnr shīwàng, búguò kěyǐ diǎn bié de cài. — Tôi hơi thất vọng, nhưng có thể gọi món khác.


有点儿失望 diễn đạt hụt hẫng nhẹ, 不过 chuyển sang giải pháp khác.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-012 · v_hsk25_1912 · 允许 · FIXED

Bài 70 · Quy định đồ uống trong thư viện

这里能带饮料进去吗？ Zhèlǐ néng dài yǐnliào jìnqu ma? — Ở đây có được mang đồ uống vào không?

这里不允许带别的饮料进去，只能带水。 Zhèlǐ bù yǔnxǔ dài bié de yǐnliào jìnqu, zhǐ néng dài shuǐ. — Ở đây chỉ được mang nước vào, không được mang các đồ uống khác.

- `model_zh` · 不允许带饮料进去，只能带水。 → 这里不允许带别的饮料进去，只能带水。
- `model_pinyin` · Bù yǔnxǔ dài yǐnliào jìnqu, zhǐ néng dài shuǐ. → Zhèlǐ bù yǔnxǔ dài bié de yǐnliào jìnqu, zhǐ néng dài shuǐ.
- `model_vi` · Không cho phép mang đồ uống vào, chỉ được mang nước. → Ở đây chỉ được mang nước vào, không được mang các đồ uống khác.

Làm rõ ngoại lệ nước lọc để tránh cách hiểu cấm mọi thứ uống được.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-013 · v_hsk25_1464 · 厉害 · FIXED

Bài 56 · Nhận xét tay nghề sửa điện thoại

你朋友修手机修得怎么样？ Nǐ péngyou xiū shǒujī xiū de zěnmeyàng? — Bạn của cậu sửa điện thoại có giỏi không?

他真厉害，十分钟就修好了。 Tā zhēn lìhai, shí fēnzhōng jiù xiū hǎo le. — Anh ấy thật giỏi, mười phút đã sửa xong.

- `new_context_vi` · Bạn sửa điện thoại rất giỏi → Nhận xét tay nghề sửa điện thoại
- `question_vi` · Bạn của bạn sửa điện thoại thế nào? → Bạn của cậu sửa điện thoại có giỏi không?

Bỏ lời khen có sẵn trong tiêu đề. 十分钟就修好了 là căn cứ để người đáp khen 厉害.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-014 · v_hsk25_1825 · 兴奋 · PASS

Bài 25 · Háo hức đón chó con

你马上就有小狗了，心情怎么样？ Nǐ mǎshàng jiù yǒu xiǎogǒu le, xīnqíng zěnmeyàng? — Bạn sắp có chó con rồi, tâm trạng thế nào?

我很兴奋，已经准备好它的床了。 Wǒ hěn xīngfèn, yǐjīng zhǔnbèi hǎo tā de chuáng le. — Tôi rất háo hức, đã chuẩn bị chỗ ngủ cho nó rồi.


兴 đọc xīng trong 兴奋, phù hợp tâm trạng mong đợi chó con.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-015 · v_hsk25_1395 · 精彩 · PASS

Bài 17 · Nhận xét phim ngắn của bạn

你看了我拍的短片吗？ Nǐ kàn le wǒ pāi de duǎnpiàn ma? — Bạn xem đoạn phim ngắn tôi quay chưa?

看了，最后那一段特别精彩。 Kàn le, zuìhòu nà yí duàn tèbié jīngcǎi. — Xem rồi, đoạn cuối đặc biệt hay.


最后那一段 làm rõ đoạn phim được khen, 一 đọc yí trước duàn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-016 · v_hsk25_1895 · 愉快 · PASS

Bài 11 · Trò chuyện với hàng xóm mới

昨晚跟新邻居聊得好吗？ Zuówǎn gēn xīn línjū liáo de hǎo ma? — Tối qua trò chuyện với hàng xóm mới vui không?

我们聊得很愉快。 Wǒmen liáo de hěn yúkuài. — Chúng tôi trò chuyện rất vui vẻ.


聊得很愉快 diễn tả trải nghiệm nói chuyện vui vẻ với hàng xóm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-017 · v_hsk25_1419 · 开玩笑 · PASS

Bài 74 · Bạn nói đùa tặng xe

你真的要送我一辆车吗？ Nǐ zhēn de yào sòng wǒ yí liàng chē ma? — Bạn thật sự định tặng tôi một chiếc xe à?

怎么可能？我在开玩笑呢。 Zěnme kěnéng? Wǒ zài kāiwánxiào ne. — Sao có thể chứ? Tôi đang nói đùa mà.


在开玩笑呢 đính chính lời hứa tưởng thật, 吗 mở đường cho lời vặn lại.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-018 · v_hsk25_1432 · 客气 · FIXED

Bài 53 · Cảm ơn vì lấy giúp bưu kiện

真是麻烦你了，我该怎么谢你呢？ Zhēn shì máfan nǐ le, wǒ gāi zěnme xiè nǐ ne? — Thật phiền bạn quá, tôi phải cảm ơn bạn thế nào đây?

别客气，正好我也要下楼。 Bié kèqi, zhènghǎo wǒ yě yào xià lóu. — Đừng khách sáo, vừa hay tôi cũng định xuống dưới.

- `model_vi` · Đừng khách sáo, vừa hay tôi cũng xuống tầng dưới. → Đừng khách sáo, vừa hay tôi cũng định xuống dưới.

别客气 đáp lời cảm ơn. Nêu rõ ý định xuống lầu chứ chưa khẳng định đã đi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-019 · v_hsk25_1429 · 可惜 · FIXED

Bài 54 · Hỏi mua vé đêm nhạc

你买到演唱会的票了吗？ Nǐ mǎidào yǎnchànghuì de piào le ma? — Bạn mua được vé đêm nhạc chưa?

真可惜，票已经卖完了。 Zhēn kěxī, piào yǐjīng mài wán le. — Tiếc thật, vé đã bán hết rồi.

- `new_context_vi` · Tiếc vì hết vé hòa nhạc → Hỏi mua vé đêm nhạc
- `question_vi` · Bạn mua được vé buổi hòa nhạc chưa? → Bạn mua được vé đêm nhạc chưa?

演唱会 là buổi biểu diễn ca nhạc, dễ bị hiểu thành nhạc hội hòa tấu nếu dùng “hòa nhạc”.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-020 · v_hsk25_1817 · 笑话 · PASS

Bài 53 · Ông kể chuyện cười cho cháu

孩子怎么笑个不停？ Háizi zěnme xiào ge bù tíng? — Sao đứa trẻ cười không ngừng thế?

爷爷刚给他讲了个笑话。 Yéye gāng gěi tā jiǎng le ge xiàohua. — Ông nội vừa kể cho nó một chuyện cười.


讲了个笑话 giải thích tiếng cười của cháu. 爷爷 là ông nội.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-021 · v_hsk25_1689 · 熟悉 · FIXED

Bài 22 · Mới chuyển đến, hỏi chợ

附近有便宜的菜市场吗？ Fùjìn yǒu piányi de cài shìchǎng ma? — Gần đây có chợ nào bán đồ ăn giá rẻ không?

我刚搬来，还不熟悉这一带。 Wǒ gāng bān lái, hái bù shúxi zhè yí dài. — Tôi vừa chuyển đến, vẫn chưa quen khu vực này.

- `question_vi` · Gần đây có chợ bán rau rẻ không? → Gần đây có chợ nào bán đồ ăn giá rẻ không?
- `usage_note_vi` · 熟悉 + khu vực; giữ khinh thanh xi theo catalog → 熟悉这一带 là biết rõ khu vực quanh đây. Vừa chuyển đến nên người nói chưa thể chỉ chợ.

Giữ cách đọc shúxi theo nguồn, thay ghi chú kỹ thuật bằng cách dùng thực tế và dịch 菜市场 sát nghĩa chợ thực phẩm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-022 · v_hsk25_1684 · 受不了 · FIXED

Bài 39 · Đợi trong nhà khi trời nóng

你想在家等我吗？ Nǐ xiǎng zài jiā děng wǒ ma? — Bạn muốn ở nhà đợi tôi không?

太热了，我实在受不了。 Tài rè le, wǒ shízài shòubuliǎo. — Nóng quá, tôi thực sự không chịu nổi.

- `new_context_vi` · Không chịu nổi nóng ở nhà → Đợi trong nhà khi trời nóng
- `usage_note_vi` · 受不了 chỉ giới hạn chịu đựng → 受不了 nghĩa là không chịu nổi. Âm bu đọc nhẹ, 了 đọc liǎo. Câu đáp gợi ý người nói không muốn đợi ở đây.

Giữ đáp gián tiếp. Đổi cách đặt tên dễ nhầm “nổi nóng” thành tình huống đợi trong nhà khi trời nóng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-023 · v_hsk25_1292 · 好笑 · FIXED

Bài 53 · Xem video mèo gây cười

你在看什么，笑得这么开心？ Nǐ zài kàn shénme, xiào de zhème kāixīn? — Bạn đang xem gì mà cười vui thế?

这段小猫的视频太好笑了。 Zhè duàn xiǎomāo de shìpín tài hǎoxiào le. — Đoạn video về mèo con này buồn cười quá.

- `model_zh` · 这个小猫的视频太好笑了。 → 这段小猫的视频太好笑了。
- `model_pinyin` · Zhè ge xiǎomāo de shìpín tài hǎoxiào le. → Zhè duàn xiǎomāo de shìpín tài hǎoxiào le.
- `model_vi` · Video con mèo nhỏ này buồn cười quá. → Đoạn video về mèo con này buồn cười quá.

好笑 nhận xét video gây cười. Dùng 这段 để người nghe xác định rõ đang nhắc tới video nào.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-024 · v_hsk25_1521 · 耐心 · FIXED

Bài 29 · Kiên nhẫn dạy mẹ mua vé

你妈妈还不会在网上买票吗？ Nǐ māma hái bú huì zài wǎngshàng mǎi piào ma? — Mẹ bạn vẫn chưa biết mua vé qua mạng à?

没关系，我会耐心地教她。 Méi guānxi, wǒ huì nàixīn de jiāo tā. — Không sao, tôi sẽ kiên nhẫn dạy mẹ.

- `question_zh` · 你妈妈还不会网上买票吗？ → 你妈妈还不会在网上买票吗？
- `question_pinyin` · Nǐ māma hái bú huì wǎngshàng mǎi piào ma? → Nǐ māma hái bú huì zài wǎngshàng mǎi piào ma?

Dùng 在网上 để làm rõ nơi mua vé. 耐心地 nêu cách hướng dẫn mẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-025 · v_hsk25_1462 · 礼貌 · PASS

Bài 53 · Chào người lớn trong họp mặt gia đình

孩子见到长辈该怎么做？ Háizi jiàndào zhǎngbèi gāi zěnme zuò? — Trẻ gặp người lớn tuổi nên làm gì?

主动打个招呼，这样比较有礼貌。 Zhǔdòng dǎ ge zhāohu, zhèyàng bǐjiào yǒu lǐmào. — Chủ động chào hỏi thì lịch sự hơn.


有礼貌 đi với hành động chủ động chào người lớn tuổi, 长辈 đọc zhǎngbèi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-026 · v_hsk25_1086 · 重 · PASS

Bài 41 · Viết lại mã số trên báo cáo

这份报告的编号错了，怎么办？ Zhè fèn bàogào de biānhào cuò le, zěnme bàn? — Mã số trên báo cáo này sai, làm sao đây?

请把正确的编号重写一遍。 Qǐng bǎ zhèngquè de biānhào chóng xiě yí biàn. — Hãy viết lại mã số đúng đó một lần.


重 trong 重写 đọc chóng, 一 trước 遍 đọc yí. Giữ nguyên câu dịch và ghi chú duyệt trên main.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-027 · v_hsk25_1641 · 身 · FIXED

Bài 36 · Mang theo bộ đồ làm việc

你今天怎么带了套衣服？ Nǐ jīntiān zěnme dài le tào yīfu? — Sao hôm nay bạn mang theo một bộ quần áo?

我带了一身干净的工作服，上班前可以换上。 Wǒ dài le yì shēn gānjìng de gōngzuòfú, shàngbān qián kěyǐ huànshang. — Tôi mang theo một bộ đồ làm việc sạch để thay trước khi vào ca.

- `model_zh` · 我带了一身干净的工作服。 → 我带了一身干净的工作服，上班前可以换上。
- `model_pinyin` · Wǒ dài le yì shēn gānjìng de gōngzuòfú. → Wǒ dài le yì shēn gānjìng de gōngzuòfú, shàngbān qián kěyǐ huànshang.
- `model_vi` · Tôi mang theo một bộ quần áo làm việc sạch. → Tôi mang theo một bộ đồ làm việc sạch để thay trước khi vào ca.

Giữ 一身 và lời đáp gián tiếp, thêm mục đích mang quần áo sạch để trả lời câu hỏi 怎么.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-028 · v_hsk25_1828 · 性 · PASS

Bài 77 · Kế hoạch có thời gian dự phòng

为什么这个计划要留一点时间？ Wèishénme zhè ge jìhuà yào liú yì diǎn shíjiān? — Tại sao kế hoạch này cần chừa một chút thời gian?

这样安排更有灵活性。 Zhèyàng ānpái gèng yǒu línghuóxìng. — Sắp xếp như vậy linh hoạt hơn.


灵活性 là danh từ chỉ tính linh hoạt trong kế hoạch, giữ nguyên ghi chú cách dùng chữ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-029 · v_hsk25_1049 · 步 · PASS

Bài 66 · Điền mẫu báo cáo lần đầu

我第一次填这张表，先做什么？ Wǒ dì yī cì tián zhè zhāng biǎo, xiān zuò shénme? — Tôi điền mẫu này lần đầu, làm gì trước?

第一步是填写姓名和日期。 Dì yī bù shì tiánxiě xìngmíng hé rìqī. — Bước đầu tiên là điền họ tên và ngày tháng.


第一步 là số thứ tự nên 一 đọc yī. Ghi họ tên và ngày tháng là bước cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-030 · v_hsk25_1153 · 底 · PASS

Bài 67 · Hạn nộp báo cáo cuối tháng

这份报告什么时候交给客户？ Zhè fèn bàogào shénme shíhou jiāogěi kèhù? — Khi nào giao báo cáo này cho khách hàng?

请在月底之前交给客户。 Qǐng zài yuèdǐ zhīqián jiāogěi kèhù. — Hãy giao cho khách hàng trước cuối tháng.


月底 dùng với 之前 để chỉ hạn trước cuối tháng, phân biệt với 底 chỉ đáy vật.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-031 · v_hsk25_1928 · 整 · PASS

Bài 67 · Kiểm đếm hàng trong kho

还有多少箱这种商品没数？ Hái yǒu duōshao xiāng zhè zhǒng shāngpǐn méi shǔ? — Còn bao nhiêu thùng loại hàng này chưa đếm?

这一整排都还没数。 Zhè yì zhěng pái dōu hái méi shǔ. — Cả dãy này vẫn chưa đếm.


一整排 cho biết phạm vi chưa đếm thay cho số thùng chính xác. 数 ở đây đọc shǔ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-032 · v_hsk25_1649 · 生意 · PASS

Bài 62 · Người nhà mở cửa hàng

你家人最近忙什么呢？ Nǐ jiārén zuìjìn máng shénme ne? — Gần đây người nhà bạn bận gì vậy?

他们开了家小店，生意还不错。 Tāmen kāi le jiā xiǎodiàn, shēngyi hái búcuò. — Họ mở một cửa hàng nhỏ, việc kinh doanh khá ổn.


生意 chỉ việc kinh doanh của gia đình, âm yi nhẹ, 不 trước 错 đọc bú.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-033 · v_hsk25_1593 · 区 · FIXED

Bài 37 · Chuyển hàng tới khu kiểm tra

这批产品应该送到哪儿检查？ Zhè pī chǎnpǐn yīnggāi sòng dào nǎr jiǎnchá? — Lô sản phẩm này nên đưa đến đâu kiểm tra?

先送到仓库旁边的检查区吧。 Xiān sòng dào cāngkù pángbiān de jiǎncháqū ba. — Đưa đến khu kiểm tra cạnh kho trước nhé.

- `model_zh` · 先送到检查区吧。 → 先送到仓库旁边的检查区吧。
- `model_pinyin` · Xiān sòng dào jiǎncháqū ba. → Xiān sòng dào cāngkù pángbiān de jiǎncháqū ba.
- `model_vi` · Đưa đến khu kiểm tra trước nhé. → Đưa đến khu kiểm tra cạnh kho trước nhé.

Chỉ nói đưa hàng đến khu kiểm tra chưa giúp chọn nơi. Bổ sung vị trí tương đối cho câu đáp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-034 · v_hsk25_1224 · 感 · PASS

Bài 77 · Cảm giác thành tựu khi tự hoàn thành nhiệm vụ

你第一次完成这个任务，感觉如何？ Nǐ dì yī cì wánchéng zhè ge rènwu, gǎnjué rúhé? — Lần đầu hoàn thành nhiệm vụ này, bạn cảm thấy thế nào?

我很有成就感。 Wǒ hěn yǒu chéngjiùgǎn. — Tôi thấy rất tự hào vì đã làm được việc này.


感 trong 成就感 chỉ cảm giác đạt được thành quả, giữ nguyên bản dịch đã chốt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-035 · v_hsk25_1188 · 法律 · PASS

Bài 62 · Buổi tập huấn kiến thức pháp luật tại công ty

公司为什么安排这次培训？ Gōngsī wèishénme ānpái zhè cì péixùn? — Tại sao công ty tổ chức đợt đào tạo này?

为了让大家了解和工作有关的法律。 Wèile ràng dàjiā liǎojiě hé gōngzuò yǒuguān de fǎlǜ. — Để mọi người hiểu pháp luật liên quan đến công việc.


和工作有关的法律 chỉ phạm vi pháp luật liên quan công việc trong buổi tập huấn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-036 · v_hsk25_1509 · 面对 · FIXED

Bài 29 · Xử lý phản hồi chất lượng của khách

客户对质量不满意，咱们怎么办？ Kèhù duì zhìliàng bù mǎnyì, zánmen zěnme bàn? — Khách hàng không hài lòng về chất lượng, chúng ta nên làm gì đây?

我们得面对问题，找出原因。 Wǒmen děi miànduì wèntí, zhǎochū yuányīn. — Chúng ta phải đối mặt với vấn đề và tìm ra nguyên nhân.

- `question_vi` · Khách hàng không hài lòng chất lượng, chúng ta làm gì? → Khách hàng không hài lòng về chất lượng, chúng ta nên làm gì đây?

Bổ sung “về” sau “hài lòng” và diễn đạt câu hỏi tự nhiên. Giữ nguyên đáp án tiếng Việt đã duyệt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-037 · v_hsk25_1506 · 梦想 · PASS

Bài 29 · Phỏng vấn về ước mơ nghề lúc nhỏ

你小时候想做什么工作？ Nǐ xiǎoshíhou xiǎng zuò shénme gōngzuò? — Khi còn nhỏ bạn muốn làm nghề gì?

小时候我的梦想是当厨师，现在我是质检员。 Xiǎoshíhou wǒ de mèngxiǎng shì dāng chúshī, xiànzài wǒ shì zhìjiǎnyuán. — Hồi nhỏ ước mơ của tôi là làm đầu bếp, giờ tôi là nhân viên kiểm tra chất lượng.


梦想是当厨师 đối chiếu ước mơ lúc nhỏ với công việc kiểm tra chất lượng hiện tại.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-038 · v_hsk25_1691 · 数 · PASS

Bài 75 · Xác nhận số sản phẩm không đạt

今天有几个不合格的产品？ Jīntiān yǒu jǐ ge bù hégé de chǎnpǐn? — Hôm nay có mấy sản phẩm không đạt?

具体的数还要再确认一下。 Jùtǐ de shù hái yào zài quèrèn yíxià. — Con số cụ thể vẫn cần xác nhận lại.


具体的数 là con số cụ thể cần xác nhận. Giữ cách đọc shù và trả lời gián tiếp, không bịa số.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-039 · v_hsk25_1652 · 失败 · FIXED

Bài 29 · Lần sản xuất thử thất bại

这次试生产成功了吗？ Zhè cì shìshēngchǎn chénggōng le ma? — Lần sản xuất thử này thành công chưa?

失败了，我们需要找出原因。 Shībài le, wǒmen xūyào zhǎochū yuányīn. — Thất bại rồi, chúng ta cần tìm nguyên nhân.

- `question_zh` · 这次试做成功了吗？ → 这次试生产成功了吗？
- `question_pinyin` · Zhè cì shìzuò chénggōng le ma? → Zhè cì shìshēngchǎn chénggōng le ma?

Chọn 试生产 phù hợp cách nói sản xuất thử trong nhà máy, phân biệt với thử làm một món đồ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-040 · v_hsk25_1192 · 反对 · FIXED

Bài 66 · Phản đối gửi hàng trước khi kiểm xong

你同意今天就发货吗？ Nǐ tóngyì jīntiān jiù fāhuò ma? — Bạn có đồng ý gửi hàng ngay hôm nay không?

我反对，产品还没检查完。 Wǒ fǎnduì, chǎnpǐn hái méi jiǎnchá wán. — Tôi phản đối, sản phẩm vẫn chưa kiểm tra xong.

- `question_vi` · Bạn đồng ý giao hàng ngay hôm nay không? → Bạn có đồng ý gửi hàng ngay hôm nay không?

发货 nhấn hành động gửi hàng đi. Thống nhất cách dịch theo thực tế lô hàng chưa kiểm xong.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-041 · v_hsk25_1985 · 总结 · PASS

Bài 7 · Tóm tắt sau thảo luận nhóm

小组讨论结束前要做什么？ Xiǎozǔ tǎolùn jiéshù qián yào zuò shénme? — Trước khi kết thúc thảo luận nhóm cần làm gì?

每组派一名同学总结大家的意见。 Měi zǔ pài yì míng tóngxué zǒngjié dàjiā de yìjiàn. — Mỗi nhóm cử một bạn tổng kết ý kiến của mọi người.


总结大家的意见 là nhiệm vụ cuối buổi thảo luận. 一 trước 名 đọc yì.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-042 · v_hsk25_1317 · 获奖 · PASS

Bài 54 · Thi đọc sách ở khu dân cư

你为什么被邀请上台发言？ Nǐ wèishénme bèi yāoqǐng shàng tái fāyán? — Sao bạn được mời lên sân khấu phát biểu?

我在社区读书比赛中获奖了。 Wǒ zài shèqū dúshū bǐsài zhōng huòjiǎng le. — Tôi đã đoạt giải trong cuộc thi đọc sách của khu dân cư.


在…中获奖 nêu cuộc thi cụ thể và lý do được mời phát biểu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-043 · v_hsk25_1098 · 词语 · FIXED

Bài 20 · Nhận xét cách dùng từ trong bài văn

这篇作文哪里需要改？ Zhè piān zuòwén nǎlǐ xūyào gǎi? — Bài văn này cần sửa ở đâu?

有几个词语用得不太合适。 Yǒu jǐ ge cíyǔ yòng de bú tài héshì. — Có vài từ dùng chưa phù hợp lắm.

- `question_pinyin` · Zhè piān zuòwén nǎli xūyào gǎi? → Zhè piān zuòwén nǎlǐ xūyào gǎi?

用得不太合适 là cách góp ý nhẹ nhàng, 不 trước 太 đọc bú. Dùng nǎlǐ cho 哪里 để nhất quán với mục từ, cách ghi của CVDICT và các câu hỏi cùng từ. Giữ thanh từ vựng của hai âm tiết thanh ba.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-044 · v_hsk25_1565 · 期末 · PASS

Bài 51 · Nộp báo cáo cuối học kỳ

你下个月有什么安排？ Nǐ xià ge yuè yǒu shénme ānpái? — Tháng sau bạn có kế hoạch gì?

期末要交两份报告，我得早点儿准备。 Qīmò yào jiāo liǎng fèn bàogào, wǒ děi zǎodiǎnr zhǔnbèi. — Cuối kỳ phải nộp hai báo cáo, tôi phải chuẩn bị sớm.


期末 xác định hạn nộp hai báo cáo. 得 đọc děi khi nói phải chuẩn bị sớm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-045 · v_hsk25_1737 · 听力 · PASS

Bài 7 · Luyện nghe khi đi xe buýt

你坐公交车的时候怎么学中文？ Nǐ zuò gōngjiāochē de shíhou zěnme xué Zhōngwén? — Khi đi xe buýt bạn học tiếng Trung thế nào?

我每天听一段对话来练听力。 Wǒ měitiān tīng yí duàn duìhuà lái liàn tīnglì. — Mỗi ngày tôi nghe một đoạn hội thoại để luyện nghe.


练听力 là mục đích nghe đoạn hội thoại trên xe buýt, 一段 đọc yí duàn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-046 · v_hsk25_1926 · 者 · PASS

Bài 71 · Đọc bài viết trong tạp chí

这篇文章主要写的是谁？ Zhè piān wénzhāng zhǔyào xiě de shì shéi? — Bài viết này chủ yếu viết về ai?

作者写的是自己的老师。 Zuòzhě xiě de shì zìjǐ de lǎoshī. — Tác giả viết về chính thầy cô của mình.


者 chỉ người trong 作者. 自己 chỉ chính tác giả, không phải độc giả.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-047 · v_hsk25_1187 · 法 · PASS

Bài 74 · Cách viết phần mở đầu bài văn

老师，作文开头怎么写？ Lǎoshī, zuòwén kāitóu zěnme xiě? — Thưa thầy/cô, mở đầu bài văn viết thế nào?

你可以先介绍时间和地点，这种写法比较简单。 Nǐ kěyǐ xiān jièshào shíjiān hé dìdiǎn, zhè zhǒng xiěfǎ bǐjiào jiǎndān. — Em có thể giới thiệu thời gian và địa điểm trước, cách viết này khá đơn giản.


写法 chỉ phương pháp viết. Ví dụ nêu được cách bắt đầu bằng thời gian, địa điểm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-048 · v_hsk25_1042 · 博士 · PASS

Bài 14 · Người diễn thuyết ở trường

今天来学校做讲座的是谁？ Jīntiān lái xuéxiào zuò jiǎngzuò de shì shéi? — Người đến trường nói chuyện chuyên đề hôm nay là ai?

他是一位研究语言的博士。 Tā shì yí wèi yánjiū yǔyán de bóshì. — Ông ấy là một tiến sĩ nghiên cứu ngôn ngữ.


博士 chỉ học vị của diễn giả, không nhầm với nghề bác sĩ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-049 · v_hsk25_1913 · 杂志 · PASS

Bài 20 · Tìm thứ đọc khi chờ xe

还有半个小时才上车，你想做什么？ Hái yǒu bàn ge xiǎoshí cái shàng chē, nǐ xiǎng zuò shénme? — Còn nửa tiếng nữa mới lên xe, bạn muốn làm gì?

我想买一本杂志看看。 Wǒ xiǎng mǎi yì běn zázhì kànkan. — Tôi muốn mua một cuốn tạp chí xem.


一本杂志 dùng đúng lượng từ sách báo, 看看 đọc nhẹ âm tiết sau.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B03-050 · v_hsk25_1368 · 骄傲 · PASS

Bài 54 · Tự hào em gái đi du lịch một mình

你妹妹第一次一个人旅行，你怎么看？ Nǐ mèimei dì yī cì yí ge rén lǚxíng, nǐ zěnme kàn? — Em gái bạn lần đầu đi du lịch một mình, bạn nghĩ sao?

我为她感到骄傲。 Wǒ wèi tā gǎndào jiāo'ào. — Tôi cảm thấy tự hào về em ấy.


为 đọc wèi khi nêu người khiến mình tự hào. 骄傲 ở đây mang sắc thái tích cực.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 04 · 50 mục

### D02-B04-001 · v_hsk25_1882 · 幽默 · PASS

Bài 53 · Nhận xét tính cách bạn mới

你喜欢跟小李聊天吗？ Nǐ xǐhuan gēn Xiǎo Lǐ liáotiān ma? — Bạn thích trò chuyện với Tiểu Lý không?

喜欢，他很幽默。 Xǐhuan, tā hěn yōumò. — Thích, anh ấy rất hài hước.


幽默 là lý do thích trò chuyện với Tiểu Lý, âm huan trong 喜欢 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-002 · v_hsk25_1545 · 排队 · PASS

Bài 52 · Mua trà sữa tại quầy

现在能点奶茶了吗？ Xiànzài néng diǎn nǎichá le ma? — Giờ gọi trà sữa được chưa?

还不行，得先排队。 Hái bù xíng, děi xiān páiduì. — Chưa được, phải xếp hàng trước.


得 đọc děi khi nêu việc phải xếp hàng trước khi gọi trà sữa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-003 · v_hsk25_1703 · 死 · PASS

Bài 72 · Chờ ngoài trời lạnh

你在外面冷不冷？ Nǐ zài wàimian lěng bu lěng? — Bạn ở ngoài có lạnh không?

冷死了，快让我进去吧！ Lěng sǐ le, kuài ràng wǒ jìnqu ba! — Lạnh chết đi được, cho tôi vào nhanh với!


冷死了 là lối nói phóng đại trong khẩu ngữ. 不 trong 冷不冷 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-004 · v_hsk25_1220 · 干 · PASS

Bài 21 · Kiểm tra quần áo đã phơi

那件衬衫能穿了吗？ Nà jiàn chènshān néng chuān le ma? — Cái áo sơ mi ấy mặc được chưa?

能，已经干了。 Néng, yǐjīng gān le. — Được rồi, nó đã khô.


干 đọc gān chỉ trạng thái áo đã khô sau khi phơi, khác gàn chỉ làm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-005 · v_hsk25_1473 · 两 · FIXED

Bài 45 · Đợi người nhà chuẩn bị ra ngoài

你还要多久才能出门？ Nǐ hái yào duōjiǔ cái néng chūmén? — Bạn còn cần bao lâu mới ra khỏi nhà được?

再给我两分钟就好。 Zài gěi wǒ liǎng fēnzhōng jiù hǎo. — Cho tôi thêm chừng hai phút là được.

- `usage_note_vi` · 两 trước đơn vị thời gian, cách nói ước lượng trong ngữ cảnh; giữ liǎng ID gốc → 两分钟 trong lời xin chờ có thể hiểu là chừng hai phút. Người nói chỉ xin thêm một lát.

两 thuộc ID chỉ lượng ước chừng. Bỏ chỉ dẫn quản lý ID khỏi lời giải cho người học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-006 · v_hsk25_1147 · 等 · FIXED

Bài 28 · Mua nguyên liệu bữa tối

你买了些什么菜？ Nǐ mǎi le xiē shénme cài? — Bạn đã mua những loại rau củ gì?

我买了白菜、土豆等几种菜。 Wǒ mǎi le báicài, tǔdòu děng jǐ zhǒng cài. — Tôi mua vài loại rau củ như cải thảo, khoai tây.

- `question_vi` · Bạn mua những loại rau gì? → Bạn đã mua những loại rau củ gì?

等 khép danh sách rau củ, phân biệt với động từ chờ. Dịch rộng hơn để bao gồm khoai tây.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-007 · v_hsk25_1135 · 当 · FIXED

Bài 46 · Hỏi thăm nghề nghiệp của em gái bạn

你妹妹现在做什么工作？ Nǐ mèimei xiànzài zuò shénme gōngzuò? — Em gái bạn giờ làm nghề gì?

她在一家医院当护士。 Tā zài yì jiā yīyuàn dāng hùshi. — Em ấy làm y tá ở một bệnh viện.

- `new_context_vi` · Hỏi nghề của bạn học cũ → Hỏi thăm nghề nghiệp của em gái bạn

Câu hỏi hỏi về em gái của người nghe. Điều chỉnh tên bối cảnh cho đúng người được nhắc đến.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-008 · v_hsk25_1959 · 种 · PASS

Bài 19 · Trồng rau ngoài ban công

你打算在阳台上做什么？ Nǐ dǎsuàn zài yángtái shang zuò shénme? — Bạn định làm gì ngoài ban công?

我想种几棵辣椒。 Wǒ xiǎng zhòng jǐ kē làjiāo. — Tôi muốn trồng vài cây ớt.


种 đọc zhòng khi chỉ hành động trồng ớt, 棵 là lượng từ cho cây.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-009 · v_hsk25_1311 · 活 · PASS

Bài 76 · Đón cá cảnh về nhà

这些鱼怎么样了？ Zhèxiē yú zěnmeyàng le? — Những con cá này thế nào rồi?

它们都还活着，你放心吧。 Tāmen dōu hái huózhe, nǐ fàngxīn ba. — Chúng đều còn sống, bạn yên tâm nhé.


活着 nêu trạng thái còn sống của cả đàn cá. 着 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-010 · v_hsk25_1400 · 警察 · FIXED

Bài 63 · Tìm người giúp đỡ trên đường

我该找谁帮忙？ Wǒ gāi zhǎo shéi bāngmáng? — Tôi nên tìm ai giúp đỡ?

可以找警察，前面路口就有。 Kěyǐ zhǎo jǐngchá, qiánmiàn lùkǒu jiù yǒu. — Bạn có thể nhờ cảnh sát. Ngay giao lộ phía trước có cảnh sát đấy.

- `new_context_vi` · Hỏi đường tới đồn → Tìm người giúp đỡ trên đường
- `model_vi` · Có thể tìm cảnh sát, ngay giao lộ phía trước có đấy. → Bạn có thể nhờ cảnh sát. Ngay giao lộ phía trước có cảnh sát đấy.

Câu đáp chỉ cảnh sát đang ở giao lộ. Sửa bối cảnh không nhắc đến đồn và làm rõ chủ ngữ lời Việt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-011 · v_hsk25_1819 · 心 · PASS

Bài 59 · Mong người thân tới nơi an toàn

你妈妈到家了吗？ Nǐ māma dào jiā le ma? — Mẹ bạn về đến nhà chưa?

到了，我这才放下心来。 Dào le, wǒ zhè cái fàngxià xīn lái. — Về đến rồi, lúc ấy tôi mới yên lòng.


这才放下心来 thể hiện chỉ yên lòng sau khi mẹ về đến nhà.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-012 · v_hsk25_1832 · 兄弟 · FIXED

Bài 59 · Chuyện sinh hoạt của hai anh em

你和哥哥常一起做什么？ Nǐ hé gēge cháng yìqǐ zuò shénme? — Bạn và anh trai thường cùng làm gì?

我们兄弟俩常一起做饭。 Wǒmen xiōngdì liǎ cháng yìqǐ zuòfàn. — Hai anh em tôi thường nấu cơm cùng nhau.

- `new_context_vi` · Bạn học cùng anh trai → Chuyện sinh hoạt của hai anh em
- `usage_note_vi` · 兄弟俩 hai anh em trai; giữ dì theo catalog → 兄弟俩 là hai anh em trai. 俩 đọc liǎ, đã có nghĩa là hai người.

Đổi tên bối cảnh vì hai anh em cùng nấu ăn, bỏ ghi chú dữ liệu. Giữ dì cho nghĩa hai anh em trai.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-013 · v_hsk25_1874 · 赢 · PASS

Bài 55 · Trò chơi cờ với bạn

刚才那盘棋的结果怎么样？ Gāngcái nà pán qí de jiéguǒ zěnmeyàng? — Kết quả ván cờ vừa rồi thế nào?

小王赢了，我输了。 Xiǎo Wáng yíng le, wǒ shū le. — Tiểu Vương thắng, tôi thua.


一盘棋 nói về ván cờ, lời đáp nêu cả người thắng 赢 và người thua 输.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-014 · v_hsk25_1173 · 队 · PASS

Bài 55 · Đăng ký hoạt động tình nguyện

这次活动你在哪一组？ Zhè cì huódòng nǐ zài nǎ yì zǔ? — Hoạt động lần này bạn ở nhóm nào?

我在负责打扫公园的队里。 Wǒ zài fùzé dǎsǎo gōngyuán de duì li. — Tôi ở đội phụ trách dọn dẹp công viên.


队 dùng để giới thiệu nhóm phụ trách một việc ở công viên, khác đội thi đấu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-015 · v_hsk25_1099 · 此 · FIXED

Bài 70 · Đọc lời nhắc trên vé

票上的“此票”是什么意思？ Piào shang de “cǐ piào” shì shénme yìsi? — Cụm từ này trên vé có nghĩa gì?

此票就是这张票，书面上常这么写。 Cǐ piào jiù shì zhè zhāng piào, shūmiàn shang cháng zhème xiě. — Cụm từ đó nghĩa là “tấm vé này”. Cách nói này thường gặp trong văn viết.

- `model_vi` · Cụm từ đó nghĩa là tấm vé này; trong văn viết thường viết như vậy. → Cụm từ đó nghĩa là “tấm vé này”. Cách nói này thường gặp trong văn viết.

此票 chuyển từ văn viết sang 这张票. Dùng dấu câu tiếng Việt tự nhiên hơn trong lời giải nghĩa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-016 · v_hsk25_1500 · 美 · PASS

Bài 58 · Ngắm ảnh hoàng hôn của bạn

你觉得我拍的日落怎么样？ Nǐ juéde wǒ pāi de rìluò zěnmeyàng? — Bạn thấy cảnh hoàng hôn tôi chụp thế nào?

真美，颜色也很好看。 Zhēn měi, yánsè yě hěn hǎokàn. — Đẹp thật, màu sắc cũng rất đẹp.


美 khen cảnh hoàng hôn trong ảnh. 真 thể hiện cảm thán.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-017 · v_hsk25_1645 · 甚至 · PASS

Bài 55 · Món cay tại nhà hàng

这家店的菜到底有多辣？ Zhè jiā diàn de cài dàodǐ yǒu duō là? — Món của quán này rốt cuộc cay đến mức nào?

特别辣，我甚至辣得说不出话来。 Tèbié là, wǒ shènzhì là de shuō bu chū huà lái. — Cay lắm, tôi thậm chí cay đến mức không nói nổi.


甚至 đẩy mức độ cay tới mức không nói nên lời. 不 trong 说不出 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-018 · v_hsk25_1927 · 真正 · FIXED

Bài 24 · Hỏi dự định nghề nghiệp sau này

你以后最想做什么？ Nǐ yǐhòu zuì xiǎng zuò shénme? — Sau này bạn muốn làm gì nhất?

我真正想做的是自己开店。 Wǒ zhēnzhèng xiǎng zuò de shì zìjǐ kāi diàn. — Điều tôi thực sự muốn là tự mở cửa hàng.

- `new_context_vi` · Hỏi ý định đổi nghề của người quen → Hỏi dự định nghề nghiệp sau này

Bỏ giả định đang đổi nghề. Câu chỉ nêu mong muốn tự mở cửa hàng trong tương lai.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-019 · v_hsk25_1781 · 无 · PASS

Bài 76 · Đọc nhãn đồ uống

瓶子上的“无糖”是什么意思？ Píngzi shang de “wútáng” shì shénme yìsi? — Cụm từ này trên chai có nghĩa gì?

无糖就是没有糖。 Wútáng jiù shì méiyǒu táng. — Cụm từ đó nghĩa là không có đường.


无 trong 无糖 cho phép luyện cách chuyển nhãn ngắn sang lời nói 没有糖.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-020 · v_hsk25_1162 · 调查 · FIXED

Bài 5 · Trả lời phỏng vấn cư dân

他们为什么要问附近居民这么多问题？ Tāmen wèishénme yào wèn fùjìn jūmín zhème duō wèntí? — Sao họ hỏi người dân quanh đây nhiều câu thế?

他们正在调查大家对新公园的看法。 Tāmen zhèngzài diàochá dàjiā duì xīn gōngyuán de kànfǎ. — Họ đang khảo sát ý kiến mọi người về công viên mới.

- `question_vi` · Sao họ hỏi cư dân gần đây nhiều câu vậy? → Sao họ hỏi người dân quanh đây nhiều câu thế?

附近 là khu vực xung quanh, đổi cách diễn đạt tiếng Việt để tránh hiểu là khoảng thời gian gần đây.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-021 · v_hsk25_1964 · 主意 · FIXED

Bài 9 · Lên kế hoạch một buổi gặp mặt

下雨了，我们去哪儿玩？ Xiàyǔ le, wǒmen qù nǎr wán? — Trời mưa rồi, mình đi đâu chơi?

我有个主意，去看电影吧！ Wǒ yǒu ge zhǔyi, qù kàn diànyǐng ba! — Tôi có ý này, đi xem phim nhé!

- `usage_note_vi` · 有个主意: có một ý hay → 我有个主意 nghĩa là “Tôi có ý này”. Dùng câu này trước khi đề xuất một cách làm.

有个主意 là có một ý, chưa tự đánh giá ý đó hay. Phân biệt với 好主意.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-022 · v_hsk25_1648 · 生命 · PASS

Bài 43 · Giải thích lí do không chặt cây tùy tiện

这棵树为什么不能随便砍掉？ Zhè kē shù wèishénme bù néng suíbiàn kǎndiào? — Tại sao không được tùy tiện chặt cây này?

树也有生命，我们应该爱护它。 Shù yě yǒu shēngmìng, wǒmen yīnggāi àihù tā. — Cây cũng có sự sống, chúng ta nên bảo vệ nó.


有生命 dùng cho cây. Người nói vận dụng từ vào lý do bảo vệ cây xanh.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-023 · v_hsk25_1951 · 指 · PASS

Bài 61 · Đọc bản đồ khu phố

地图上这个红点是什么意思？ Dìtú shang zhè ge hóngdiǎn shì shénme yìsi? — Chấm đỏ này trên bản đồ nghĩa là gì?

它指的是我们现在的位置。 Tā zhǐ de shì wǒmen xiànzài de wèizhi. — Nó chỉ vị trí hiện tại của chúng ta.


指的是 giải nghĩa ký hiệu bản đồ. Câu trả lời xác định vị trí hiện tại.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-024 · v_hsk25_1974 · 装 · PASS

Bài 32 · Mang đồ ăn thừa về

这些菜没吃完，怎么办？ Zhèxiē cài méi chī wán, zěnme bàn? — Những món này ăn chưa hết, làm sao đây?

装进盒子里带回家吧。 Zhuāng jìn hézi li dài huí jiā ba. — Cho vào hộp mang về nhà nhé.


装进盒子里 nêu động tác bỏ vào hộp trước khi mang về nhà.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-025 · v_hsk25_1666 · 使 · FIXED

Bài 15 · Khó ngủ vì tiếng ồn

昨晚你怎么没睡好？ Zuówǎn nǐ zěnme méi shuì hǎo? — Sao đêm qua bạn ngủ không ngon?

外面的声音使我很难入睡。 Wàimian de shēngyīn shǐ wǒ hěn nán rùshuì. — Tiếng động bên ngoài khiến tôi rất khó ngủ.

- `model_vi` · Tiếng ồn bên ngoài làm tôi khó ngủ. → Tiếng động bên ngoài khiến tôi rất khó ngủ.

声音 là âm thanh nói chung. Điều chỉnh lời Việt để giữ ý khó đi vào giấc ngủ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-026 · v_hsk25_1869 · 一生 · PASS

Bài 29 · Tri ân công nhân sắp nghỉ hưu

你为什么这么尊敬李师傅？ Nǐ wèishénme zhème zūnjìng Lǐ shīfu? — Sao bạn kính trọng bác Lý đến vậy?

因为他一生都在认真地做这份工作。 Yīnwèi tā yìshēng dōu zài rènzhēn de zuò zhè fèn gōngzuò. — Vì bác ấy dành cả đời làm công việc này một cách tận tâm.


一生 đọc yìshēng, nhấn mạnh thời gian tận tâm làm việc trong lời tri ân.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-027 · v_hsk25_1776 · 闻 · PASS

Bài 38 · Kiểm tra mùi của mẫu sản phẩm

这个样品有香味吗？ Zhè ge yàngpǐn yǒu xiāngwèi ma? — Mẫu sản phẩm này có mùi thơm không?

有，我闻到了一股茶香。 Yǒu, wǒ wéndào le yì gǔ cháxiāng. — Có, tôi ngửi thấy mùi trà thơm.


闻到 nhấn mạnh kết quả ngửi thấy hương trà. 一 trước 股 đọc yì.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-028 · v_hsk25_1822 · 信号 · FIXED

Bài 22 · Phối hợp với đồng nghiệp khi thuyết trình

你怎么知道该换下一张图片了？ Nǐ zěnme zhīdào gāi huàn xià yì zhāng túpiàn le? — Sao bạn biết đến lúc phải chuyển sang hình tiếp theo?

同事给了我一个信号，我就换了。 Tóngshì gěi le wǒ yí ge xìnhào, wǒ jiù huàn le. — Đồng nghiệp ra hiệu cho tôi nên tôi chuyển hình.

- `new_context_vi` · Điện thoại mất sóng ở công trường → Phối hợp với đồng nghiệp khi thuyết trình
- `question_zh` · 你怎么没收到我发的消息？ → 你怎么知道该换下一张图片了？
- `question_pinyin` · Nǐ zěnme méi shōudào wǒ fā de xiāoxi? → Nǐ zěnme zhīdào gāi huàn xià yì zhāng túpiàn le?
- `question_vi` · Sao bạn không nhận được tin tôi gửi? → Sao bạn biết đến lúc phải chuyển sang hình tiếp theo?
- `model_zh` · 刚才这里没有手机信号。 → 同事给了我一个信号，我就换了。
- `model_pinyin` · Gāngcái zhèlǐ méiyǒu shǒujī xìnhào. → Tóngshì gěi le wǒ yí ge xìnhào, wǒ jiù huàn le.
- `model_vi` · Lúc nãy ở đây không có sóng điện thoại. → Đồng nghiệp ra hiệu cho tôi nên tôi chuyển hình.
- `usage_note_vi` · 手机信号 sóng điện thoại → 给某人一个信号 là ra hiệu cho ai đó. 信号 cũng có thể chỉ tín hiệu điện thoại.

Câu gốc đã dùng mất sóng để giải thích chậm xem tin. Dùng tín hiệu trong một cuộc họp để tạo tình huống mới.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-029 · v_hsk25_1975 · 准 · FIXED

Bài 75 · Kiểm tra giờ của đồng hồ chấm công

这个钟显示的时间跟手机上的一样吗？ Zhè ge zhōng xiǎnshì de shíjiān gēn shǒujī shang de yíyàng ma? — Giờ trên đồng hồ này có giống giờ trên điện thoại không?

一样，它走得很准。 Yíyàng, tā zǒu de hěn zhǔn. — Giống nhau, đồng hồ này chạy rất chuẩn.

- `question_zh` · 这个钟跟手机上的时间一样吗？ → 这个钟显示的时间跟手机上的一样吗？
- `question_pinyin` · Zhè ge zhōng gēn shǒujī shang de shíjiān yíyàng ma? → Zhè ge zhōng xiǎnshì de shíjiān gēn shǒujī shang de yíyàng ma?
- `model_vi` · Giống nhau, đồng hồ chạy rất đúng giờ. → Giống nhau, đồng hồ này chạy rất chuẩn.

So sánh hai mốc giờ thay vì đồng hồ với thời gian. 走得很准 dùng cho đồng hồ chạy chính xác.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-030 · v_hsk25_1543 · 排 · FIXED

Bài 37 · Sắp thứ tự xử lý đơn hàng

今天这些订单怎么安排？ Jīntiān zhèxiē dìngdān zěnme ānpái? — Hôm nay sắp xếp các đơn hàng này thế nào?

把最急的订单排在前面吧。 Bǎ zuì jí de dìngdān pái zài qiánmian ba. — Xếp những đơn gấp nhất lên trước nhé.

- `new_context_vi` · Sắp thứ tự lô hàng trên phiếu công việc → Sắp thứ tự xử lý đơn hàng

排在前面 là đưa lên trước theo độ gấp. Dùng đúng đối tượng là đơn hàng, không thêm phiếu công việc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-031 · v_hsk25_1950 · 职业 · PASS

Bài 29 · Nói chuyện về định hướng nghề với đồng nghiệp

你毕业后想做什么样的工作？ Nǐ bìyè hòu xiǎng zuò shénme yàng de gōngzuò? — Sau khi tốt nghiệp bạn muốn làm công việc thế nào?

我想选择跟电脑有关的职业。 Wǒ xiǎng xuǎnzé gēn diànnǎo yǒuguān de zhíyè. — Tôi muốn chọn nghề liên quan đến máy tính.


选择职业 nêu định hướng công việc sau tốt nghiệp, 跟…有关 giới hạn lĩnh vực máy tính.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-032 · v_hsk25_1973 · 赚 · PASS

Bài 39 · Hỏi đồng nghiệp về việc làm thêm

你假日为什么还去帮人修电脑？ Nǐ jiàrì wèishénme hái qù bāng rén xiū diànnǎo? — Sao ngày nghỉ bạn còn đi sửa máy tính giúp người ta?

我想多赚一点儿钱。 Wǒ xiǎng duō zhuàn yì diǎnr qián. — Tôi muốn kiếm thêm chút tiền.


赚 đọc zhuàn khi chỉ kiếm tiền, 一点儿 đọc yì diǎnr.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-033 · v_hsk25_1518 · 目的 · PASS

Bài 66 · Giải thích mục đích kiểm thử hàng mẫu

这次先做少量产品是为了什么？ Zhè cì xiān zuò shǎoliàng chǎnpǐn shì wèile shénme? — Lần này sản xuất trước một lượng nhỏ sản phẩm để làm gì?

目的是先确认产品质量。 Mùdì shì xiān quèrèn chǎnpǐn zhìliàng. — Mục đích là xác nhận chất lượng sản phẩm trước.


目的是 dẫn mục tiêu kiểm tra chất lượng trước khi sản xuất nhiều.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-034 · v_hsk25_1190 · 烦 · FIXED

Bài 62 · Sửa đi sửa lại một biểu mẫu

你今天为什么心情不好？ Nǐ jīntiān wèishénme xīnqíng bù hǎo? — Sao hôm nay tâm trạng bạn không tốt?

因为这份表改了好几次，我有点儿烦。 Yīnwèi zhè fèn biǎo gǎi le hǎo jǐ cì, wǒ yǒudiǎnr fán. — Vì bảng này sửa mấy lần rồi nên tôi hơi bực.

- `new_context_vi` · Viết báo cáo nhiều lần vì sai số → Sửa đi sửa lại một biểu mẫu

Bỏ nguyên nhân sai số chưa xuất hiện trong câu. 烦 diễn tả sự bực mình khi sửa bảng nhiều lần.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-035 · v_hsk25_1813 · 小伙子 · PASS

Bài 36 · Hỏi người hỗ trợ chuyển tài liệu

刚才谁帮你拿了文件？ Gāngcái shéi bāng nǐ ná le wénjiàn? — Vừa rồi ai giúp bạn lấy tài liệu?

是新来的那个小伙子。 Shì xīn lái de nà ge xiǎohuǒzi. — Là cậu thanh niên mới đến ấy.


小伙子 chỉ chàng trai đã giúp lấy tài liệu, âm zi đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-036 · v_hsk25_1839 · 压 · FIXED

Bài 75 · Báo cáo tài liệu bị đè

桌上的这张纸为什么拿不出来？ Zhuō shang de zhè zhāng zhǐ wèishénme ná bu chūlai? — Sao tờ giấy trên bàn này không lấy ra được?

因为上面压着几本书。 Yīnwèi shàngmian yāzhe jǐ běn shū. — Vì có mấy cuốn sách đè lên trên.

- `model_zh` · 因为上面压着一摞书。 → 因为上面压着几本书。
- `model_pinyin` · Yīnwèi shàngmian yāzhe yí luò shū. → Yīnwèi shàngmian yāzhe jǐ běn shū.
- `model_vi` · Vì phía trên có một chồng sách đè lên. → Vì có mấy cuốn sách đè lên trên.

压着 nêu trạng thái bị đè. Đổi lượng từ ít gặp 摞 sang 几本 để người học tập trung vào động từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-037 · v_hsk25_1029 · 毕业 · FIXED

Bài 6 · Cùng đồng nghiệp nói về trường cũ

你的维修技术是在哪儿学的？ Nǐ de wéixiū jìshù shì zài nǎr xué de? — Bạn học kỹ thuật sửa chữa ở đâu?

我在技术学校学的，三年前就从那儿毕业了。 Wǒ zài jìshù xuéxiào xué de, sān nián qián jiù cóng nàr bìyè le. — Tôi học ở trường kỹ thuật và đã tốt nghiệp ở đó từ ba năm trước.

- `question_zh` · 你是哪年毕业的？ → 你的维修技术是在哪儿学的？
- `question_pinyin` · Nǐ shì nǎ nián bìyè de? → Nǐ de wéixiū jìshù shì zài nǎr xué de?
- `question_vi` · Bạn tốt nghiệp năm nào? → Bạn học kỹ thuật sửa chữa ở đâu?
- `model_zh` · 我是去年从技术学校毕业的。 → 我在技术学校学的，三年前就从那儿毕业了。
- `model_pinyin` · Wǒ shì qùnián cóng jìshù xuéxiào bìyè de. → Wǒ zài jìshù xuéxiào xué de, sān nián qián jiù cóng nàr bìyè le.
- `model_vi` · Tôi tốt nghiệp trường kỹ thuật năm ngoái. → Tôi học ở trường kỹ thuật và đã tốt nghiệp ở đó từ ba năm trước.

Câu gốc đã nói tốt nghiệp năm ngoái. Chuyển sang hỏi nơi học nghề để luyện 从…毕业 trong cuộc trò chuyện với đồng nghiệp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-038 · v_hsk25_1258 · 共 · FIXED

Bài 37 · Thống kê số lượng mẫu đạt và không đạt

七十五件合格，五件不合格，今天检查了多少件？ Qīshíwǔ jiàn hégé, wǔ jiàn bù hégé, jīntiān jiǎnchá le duōshao jiàn? — Bảy mươi lăm sản phẩm đạt, năm sản phẩm không đạt. Hôm nay kiểm tra tất cả bao nhiêu sản phẩm?

共检查了八十件。 Gòng jiǎnchá le bāshí jiàn. — Tổng cộng kiểm tra tám mươi sản phẩm.

- `question_zh` · 今天总共检查了多少件产品？ → 七十五件合格，五件不合格，今天检查了多少件？
- `question_pinyin` · Jīntiān zǒnggòng jiǎnchá le duōshao jiàn chǎnpǐn? → Qīshíwǔ jiàn hégé, wǔ jiàn bù hégé, jīntiān jiǎnchá le duōshao jiàn?
- `question_vi` · Hôm nay tổng cộng kiểm tra bao nhiêu sản phẩm? → Bảy mươi lăm sản phẩm đạt, năm sản phẩm không đạt. Hôm nay kiểm tra tất cả bao nhiêu sản phẩm?

Thêm hai nhóm sản phẩm để người học phải hiểu và tính tổng, không lặp sẵn 共 trong câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-039 · v_hsk25_1843 · 烟 · FIXED

Bài 38 · Đọc biển nội quy trong xưởng

这里能吸烟吗？ Zhèlǐ néng xīyān ma? — Ở đây được hút thuốc không?

不能，厂里有写着“禁止吸烟”的牌子。 Bù néng, chǎng li yǒu xiězhe “jìnzhǐ xīyān” de páizi. — Không được, trong xưởng có biển ghi “cấm hút thuốc”.

- `new_context_vi` · Tìm nơi hút thuốc ngoài khu làm việc → Đọc biển nội quy trong xưởng

Bối cảnh hỏi nội quy tại xưởng. Bỏ giả định đang tìm nơi khác để hút thuốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-040 · v_hsk25_1417 · 距离 · FIXED

Bài 50 · Hỏi đường từ kho đến văn phòng

仓库离办公室远吗？ Cāngkù lí bàngōngshì yuǎn ma? — Kho hàng cách văn phòng xa không?

不远，距离只有五百米。 Bù yuǎn, jùlí zhǐ yǒu wǔbǎi mǐ. — Không xa, khoảng cách chỉ năm trăm mét.

- `new_context_vi` · Hỏi khoảng cách giữa hai chi nhánh → Hỏi đường từ kho đến văn phòng
- `usage_note_vi` · 距离 + số lượng → 距离 là khoảng cách. 只有五百米 nhấn mạnh quãng đường chỉ dài năm trăm mét.

Kho và văn phòng chưa chắc là hai chi nhánh. Đặt lại tình huống và nêu đúng vai trò danh từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-041 · v_hsk25_1544 · 牌 · PASS

Bài 71 · Hỏi biển báo ở phòng thi

你怎么知道考场在哪儿？ Nǐ zěnme zhīdào kǎochǎng zài nǎr? — Sao bạn biết phòng thi ở đâu?

我看了走廊上的指示牌。 Wǒ kàn le zǒuláng shang de zhǐshìpái. — Tôi xem biển chỉ dẫn trên hành lang.


指示牌 chỉ biển dẫn đường, câu đáp giải thích cách tìm đúng phòng thi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-042 · v_hsk25_1375 · 教授 · FIXED

Bài 14 · Giới thiệu giảng viên môn ngôn ngữ

谁教你这门语言课？ Shéi jiāo nǐ zhè mén yǔyán kè? — Ai dạy bạn môn ngôn ngữ này?

一位姓陈的教授教我们。 Yí wèi xìng Chén de jiàoshòu jiāo wǒmen. — Một giáo sư họ Trần dạy chúng tôi.

- `new_context_vi` · Kể về người hướng dẫn nghiên cứu → Giới thiệu giảng viên môn ngôn ngữ

Bài hỏi người dạy môn học, không nêu hoạt động hướng dẫn nghiên cứu. Danh từ 教授 đọc jiàoshòu, động từ 教 đọc jiāo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-043 · v_hsk25_1790 · 吸引 · PASS

Bài 20 · Chọn chủ đề thuyết trình

你为什么选这个话题？ Nǐ wèishénme xuǎn zhè ge huàtí? — Sao bạn chọn chủ đề này?

因为这个话题很吸引我。 Yīnwèi zhè ge huàtí hěn xīyǐn wǒ. — Vì chủ đề này rất thu hút tôi.


吸引我 cho biết sức hút của chủ đề đối với người thuyết trình.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-044 · v_hsk25_1359 · 奖 · FIXED

Bài 54 · Cuộc thi viết bằng tiếng Trung

小林在中文写作比赛中得了什么？ Xiǎo Lín zài Zhōngwén xiězuò bǐsài zhōng dé le shénme? — Tiểu Lâm đã nhận được gì trong cuộc thi viết tiếng Trung?

他得了二等奖，还收到了一本书。 Tā dé le èr děng jiǎng, hái shōudào le yì běn shū. — Bạn ấy đoạt giải nhì và còn nhận được một cuốn sách.

- `question_zh` · 比赛第一名能得到什么？ → 小林在中文写作比赛中得了什么？
- `question_pinyin` · Bǐsài dì yī míng néng dédào shénme? → Xiǎo Lín zài Zhōngwén xiězuò bǐsài zhōng dé le shénme?
- `question_vi` · Người đứng nhất cuộc thi nhận được gì? → Tiểu Lâm đã nhận được gì trong cuộc thi viết tiếng Trung?
- `model_zh` · 能得到一个奖，还有一本书。 → 他得了二等奖，还收到了一本书。
- `model_pinyin` · Néng dédào yí ge jiǎng, hái yǒu yì běn shū. → Tā dé le èr děng jiǎng, hái shōudào le yì běn shū.
- `model_vi` · Có thể nhận một giải thưởng và một cuốn sách. → Bạn ấy đoạt giải nhì và còn nhận được một cuốn sách.
- `usage_note_vi` · 得到奖 nhận giải thưởng → 二等奖 là giải nhì. 得奖 là đoạt giải, 得 đọc dé.

Thay phần thưởng chung chung bằng giải cụ thể. Câu mới buộc phân biệt loại giải với phần quà kèm theo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-045 · v_hsk25_1945 · 之中 · PASS

Bài 71 · So sánh ba cách ghi nhớ từ

这三种方法哪一种最适合你？ Zhè sān zhǒng fāngfǎ nǎ yì zhǒng zuì shìhé nǐ? — Ba phương pháp này, cách nào hợp bạn nhất?

三种方法之中，第二种最适合我。 Sān zhǒng fāngfǎ zhīzhōng, dì èr zhǒng zuì shìhé wǒ. — Trong ba phương pháp, cách thứ hai hợp với tôi nhất.


之中 giới hạn phạm vi so sánh trong ba cách học, 第二种 nêu lựa chọn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-046 · v_hsk25_1530 · 内心 · FIXED

Bài 53 · Phát biểu trước khán giả

你刚才上台的时候紧张吗？ Nǐ gāngcái shàng tái de shíhou jǐnzhāng ma? — Lúc nãy lên sân khấu bạn có hồi hộp không?

表面上不紧张，其实内心很紧张。 Biǎomiàn shang bù jǐnzhāng, qíshí nèixīn hěn jǐnzhāng. — Trông thì có vẻ bình tĩnh, chứ thật ra trong lòng tôi hồi hộp lắm.

- `new_context_vi` · Nói trước lớp khi thi nói → Phát biểu trước khán giả
- `model_vi` · Bề ngoài không hồi hộp, thật ra trong lòng rất hồi hộp. → Trông thì có vẻ bình tĩnh, chứ thật ra trong lòng tôi hồi hộp lắm.
- `usage_note_vi` · 表面上 vs 内心 đối chiếu → 表面上 nói về điều người khác nhìn thấy. 内心 nói về cảm xúc thật bên trong.

Chỉnh lời dịch cho rõ sự đối lập giữa biểu hiện và cảm giác thực khi lên sân khấu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-047 · v_hsk25_1883 · 优秀 · FIXED

Bài 14 · Đánh giá bài viết của bạn học

你觉得小林的作文怎么样？ Nǐ juéde Xiǎo Lín de zuòwén zěnmeyàng? — Bạn thấy bài văn của Tiểu Lâm thế nào?

这是一篇优秀的作文，内容清楚，例子也很好。 Zhè shì yì piān yōuxiù de zuòwén, nèiróng qīngchu, lìzi yě hěn hǎo. — Đây là một bài văn xuất sắc. Nội dung rõ ràng, ví dụ cũng rất hay.

- `model_zh` · 很优秀，内容清楚，例子也很好。 → 这是一篇优秀的作文，内容清楚，例子也很好。
- `model_pinyin` · Hěn yōuxiù, nèiróng qīngchu, lìzi yě hěn hǎo. → Zhè shì yì piān yōuxiù de zuòwén, nèiróng qīngchu, lìzi yě hěn hǎo.
- `model_vi` · Rất xuất sắc, nội dung rõ ràng, ví dụ cũng rất hay. → Đây là một bài văn xuất sắc. Nội dung rõ ràng, ví dụ cũng rất hay.

Dùng 优秀 trước 作文 cho tự nhiên khi đánh giá bài văn, nêu lý do về nội dung và ví dụ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-048 · v_hsk25_1554 · 篇 · FIXED

Bài 7 · Phân công đọc bài ngắn để thảo luận

我们今天要读几篇短文？ Wǒmen jīntiān yào dú jǐ piān duǎnwén? — Hôm nay chúng ta phải đọc mấy bài văn ngắn?

今天读两篇，然后讨论它们的内容。 Jīntiān dú liǎng piān, ránhòu tǎolùn tāmen de nèiróng. — Hôm nay đọc hai bài, sau đó thảo luận nội dung của chúng.

- `new_context_vi` · Chọn bài báo để thảo luận nhóm → Phân công đọc bài ngắn để thảo luận

短文 là bài văn ngắn. Sửa tiêu đề tránh tự thu hẹp thành bài báo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-049 · v_hsk25_1672 · 世纪 · PASS

Bài 71 · Hỏi cách gọi thế kỷ khi đọc tài liệu lịch sử

公元二零零二年属于哪个世纪？ Gōngyuán èr líng líng èr nián shǔyú nǎ ge shìjì? — Năm 2002 thuộc thế kỷ nào?

属于二十一世纪。 Shǔyú èrshíyī shìjì. — Thuộc thế kỷ hai mươi mốt.


二零零二 đọc từng chữ số khi chỉ năm. 二十一世纪 xác định đúng thế kỷ, 一 giữ thanh một.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B04-050 · v_hsk25_1114 · 达到 · PASS

Bài 51 · Đặt mục tiêu luyện đọc

你这个月的阅读目标是什么？ Nǐ zhè ge yuè de yuèdú mùbiāo shì shénme? — Mục tiêu đọc của bạn tháng này là gì?

我希望阅读速度能达到每分钟一百字。 Wǒ xīwàng yuèdú sùdù néng dádào měi fēnzhōng yìbǎi zì. — Tôi hy vọng tốc độ đọc có thể đạt một trăm chữ mỗi phút.


达到 đi cùng tốc độ đọc đích. 一百 đọc yìbǎi, chỉ là mục tiêu tự đặt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 05 · 50 mục

### D02-B05-001 · v_hsk25_1579 · 强 · FIXED

Bài 15 · Hỏi thời tiết trước khi ra ngoài

外面风大吗？ Wàimiàn fēng dà ma? — Ngoài trời có gió to không?

风很强，带件外套吧。 Fēng hěn qiáng, dài jiàn wàitào ba. — Gió mạnh lắm, mang theo áo khoác nhé.

- `new_context_vi` · Nhận xét đội bóng → Hỏi thời tiết trước khi ra ngoài
- `question_zh` · 你觉得对方的球队怎么样？ → 外面风大吗？
- `question_pinyin` · Nǐ juéde duìfāng de qiúduì zěnmeyàng? → Wàimiàn fēng dà ma?
- `question_vi` · Bạn thấy đội đối phương thế nào? → Ngoài trời có gió to không?
- `model_zh` · 他们的实力很强。 → 风很强，带件外套吧。
- `model_pinyin` · Tāmen de shílì hěn qiáng. → Fēng hěn qiáng, dài jiàn wàitào ba.
- `model_vi` · Thực lực của họ rất mạnh. → Gió mạnh lắm, mang theo áo khoác nhé.
- `usage_note_vi` · 强 qiáng chỉ năng lực, sức mạnh. → 风很强 diễn tả gió mạnh. Trong khẩu ngữ cũng thường nghe 风很大.

Chuyển từ sức mạnh đội bóng sang sức gió để tránh lặp bài gốc, vẫn đọc qiáng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-002 · v_hsk25_1818 · 血 · FIXED

Bài 43 · Hỏi về vết đỏ trên áo

你衣服上红红的是什么？ Nǐ yīfu shang hónghóng de shì shénme? — Vết đỏ trên áo bạn là gì vậy?

是血，我刚才把手划破了。 Shì xiě, wǒ gāngcái bǎ shǒu huápò le. — Là máu, mình vừa bị đứt tay.

- `new_context_vi` · Hỏi thăm vết trầy → Hỏi về vết đỏ trên áo
- `question_zh` · 你刚才摔倒了，手没事吧？ → 你衣服上红红的是什么？
- `question_pinyin` · Nǐ gāngcái shuāidǎo le, shǒu méi shì ba? → Nǐ yīfu shang hónghóng de shì shénme?
- `question_vi` · Bạn vừa ngã, tay không sao chứ? → Vết đỏ trên áo bạn là gì vậy?
- `model_zh` · 手上有一点儿血。 → 是血，我刚才把手划破了。
- `model_pinyin` · Shǒu shang yǒu yìdiǎnr xiě. → Shì xiě, wǒ gāngcái bǎ shǒu huápò le.
- `model_vi` · Trên tay có chút máu. → Là máu, mình vừa bị đứt tay.

Thay tình huống ngã trầy tay đã có bằng vết máu trên áo, giữ cách đọc khẩu ngữ xiě.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-003 · v_hsk25_1430 · 克 · PASS

Bài 46 · Cân gạo nấu cơm

今天煮饭要放多少米？ Jīntiān zhǔfàn yào fàng duōshao mǐ? — Hôm nay nấu cơm cần cho bao nhiêu gạo?

放三百克米就够了。 Fàng sānbǎi kè mǐ jiù gòu le. — Cho ba trăm gam gạo là đủ.


Đổi từ mua thịt sang đong gạo. 三百克 gắn đúng với khối lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-004 · v_hsk25_1980 · 自 · FIXED

Bài 76 · Đọc thông báo của thư viện

图书馆从什么时候开始周日也开放？ Túshūguǎn cóng shénme shíhou kāishǐ zhōurì yě kāifàng? — Từ khi nào thư viện mở cửa cả Chủ nhật?

自本月起，图书馆周日也开放。 Zì běn yuè qǐ, túshūguǎn zhōurì yě kāifàng. — Từ tháng này, thư viện mở cửa cả Chủ nhật.

- `new_context_vi` · Hỏi thời gian đổi tuyến xe → Đọc thông báo của thư viện
- `question_zh` · 这条公交路线是什么时候开通的？ → 图书馆从什么时候开始周日也开放？
- `question_pinyin` · Zhè tiáo gōngjiāo lùxiàn shì shénme shíhou kāitōng de? → Túshūguǎn cóng shénme shíhou kāishǐ zhōurì yě kāifàng?
- `question_vi` · Tuyến xe buýt này khai thông khi nào? → Từ khi nào thư viện mở cửa cả Chủ nhật?
- `model_zh` · 自上个月起，这条路线就开始运行了。 → 自本月起，图书馆周日也开放。
- `model_pinyin` · Zì shàng ge yuè qǐ, zhè tiáo lùxiàn jiù kāishǐ yùnxíng le. → Zì běn yuè qǐ, túshūguǎn zhōurì yě kāifàng.
- `model_vi` · Từ tháng trước, tuyến này đã bắt đầu hoạt động. → Từ tháng này, thư viện mở cửa cả Chủ nhật.

Chuyển sang thông báo giờ mở cửa để tách khỏi chủ đề tuyến xe, giữ tự nhiên với 自…起.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-005 · v_hsk25_1496 · 满 · PASS

Bài 65 · Hỏi túi có chỗ trống không

我的水瓶还能放进你的包里吗？ Wǒ de shuǐpíng hái néng fàng jìn nǐ de bāo lǐ ma? — Bình nước của tôi còn bỏ vào túi bạn được không?

不行，包里已经满了。 Bù xíng, bāo lǐ yǐjīng mǎn le. — Không được, trong túi đã đầy rồi.


包里已经满了 giải thích rõ vì sao không thể để thêm bình.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-006 · v_hsk25_1511 · 秒 · PASS

Bài 55 · Hỏi thời gian đèn xanh

这边的绿灯还有多久？ Zhè biān de lǜdēng hái yǒu duōjiǔ? — Đèn xanh bên này còn bao lâu?

还有十秒。 Hái yǒu shí miǎo. — Còn mười giây.


十秒 là lượng thời gian còn lại của đèn, phù hợp để phản xạ về thời lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-007 · v_hsk25_1991 · 座 · FIXED

Bài 23 · Hỏi địa danh gần nhà

你家附近有什么特别的地方？ Nǐ jiā fùjìn yǒu shénme tèbié de dìfang? — Gần nhà bạn có nơi nào đặc biệt?

有一座很高的山。 Yǒu yí zuò hěn gāo de shān. — Có một ngọn núi rất cao.

- `model_zh` · 有一座很老的桥。 → 有一座很高的山。
- `model_pinyin` · Yǒu yí zuò hěn lǎo de qiáo. → Yǒu yí zuò hěn gāo de shān.
- `model_vi` · Có một cây cầu rất cổ. → Có một ngọn núi rất cao.

Thay cầu bằng núi để tập lượng từ 座 với danh từ mới.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-008 · v_hsk25_1167 · 动作 · PASS

Bài 26 · Xin hướng dẫn động tác

我没看清，你能再教我一次吗？ Wǒ méi kàn qīng, nǐ néng zài jiāo wǒ yí cì ma? — Tôi chưa nhìn rõ, bạn có thể dạy lại một lần không?

可以，我再做一遍这个动作。 Kěyǐ, wǒ zài zuò yí biàn zhè ge dòngzuò. — Được, tôi làm động tác này lại một lần.


Động tác minh họa lại là đáp án hợp với 看清. 一遍 đọc yí biàn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-009 · v_hsk25_1610 · 人生 · FIXED

Bài 60 · Chia sẻ quan điểm cuộc sống

这次旅行给你最大的感受是什么？ Zhè cì lǚxíng gěi nǐ zuì dà de gǎnshòu shì shénme? — Sau chuyến đi này, điều gì đọng lại trong bạn nhiều nhất?

我觉得人生不能只有工作。 Wǒ juéde rénshēng bù néng zhǐ yǒu gōngzuò. — Tôi thấy cuộc sống không thể chỉ có công việc.

- `usage_note_vi` · 人生 nói về đời người, khác lịch sinh hoạt (生活). → 人生 nói về cả cuộc đời một người. 生活 có thể chỉ cách sống hoặc sinh hoạt hằng ngày.
- `question_vi` · Cảm nhận lớn nhất chuyến đi này mang lại cho bạn là gì? → Sau chuyến đi này, điều gì đọng lại trong bạn nhiều nhất?

生活 rộng hơn lịch sinh hoạt. Sửa ghi chú và câu Việt cho tự nhiên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-010 · v_hsk25_1849 · 演 · FIXED

Bài 17 · Hỏi về vai diễn trong phim ngắn

你在这部短片里是什么角色？ Nǐ zài zhè bù duǎnpiàn lǐ shì shénme juésè? — Trong phim ngắn này bạn vào vai gì?

我演一个年轻的医生。 Wǒ yǎn yí ge niánqīng de yīshēng. — Tôi đóng vai một bác sĩ trẻ.

- `new_context_vi` · Hỏi vai trong vở kịch → Hỏi về vai diễn trong phim ngắn
- `question_zh` · 这次你在话剧里扮演谁？ → 你在这部短片里是什么角色？
- `question_pinyin` · Zhè cì nǐ zài huàjù lǐ bànyǎn shéi? → Nǐ zài zhè bù duǎnpiàn lǐ shì shénme juésè?
- `question_vi` · Lần này bạn đóng vai ai trong kịch nói? → Trong phim ngắn này bạn vào vai gì?

Đổi sang phim ngắn, bỏ động từ chứa chữ đích ở câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-011 · v_hsk25_1137 · 刀 · PASS

Bài 16 · Tìm dụng cụ làm bếp

切水果用什么比较方便？ Qiē shuǐguǒ yòng shénme bǐjiào fāngbiàn? — Dùng gì cắt trái cây thì tiện hơn?

用这把小刀吧。 Yòng zhè bǎ xiǎodāo ba. — Dùng con dao nhỏ này nhé.


把 đi với dụng cụ cầm tay, gợi ý chọn dao phù hợp để cắt trái cây.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-012 · v_hsk25_1316 · 获得 · FIXED

Bài 15 · Chia sẻ tin vui với bạn

你今天怎么这么开心？ Nǐ jīntiān zěnme zhème kāixīn? — Hôm nay sao bạn vui thế?

我获得了去北京学习的机会。 Wǒ huòdé le qù Běijīng xuéxí de jīhuì. — Mình có cơ hội đến Bắc Kinh học rồi.

- `new_context_vi` · Hỏi phần thưởng thi đấu → Chia sẻ tin vui với bạn
- `question_zh` · 你参加比赛拿到什么奖了？ → 你今天怎么这么开心？
- `question_pinyin` · Nǐ cānjiā bǐsài ná dào shénme jiǎng le? → Nǐ jīntiān zěnme zhème kāixīn?
- `question_vi` · Bạn thi đấu nhận được giải gì? → Hôm nay sao bạn vui thế?
- `model_zh` · 我获得了一等奖。 → 我获得了去北京学习的机会。
- `model_pinyin` · Wǒ huòdé le yīděngjiǎng. → Wǒ huòdé le qù Běijīng xuéxí de jīhuì.
- `model_vi` · Tôi nhận được một giải nhất. → Mình có cơ hội đến Bắc Kinh học rồi.

Đổi từ giải thi đấu sang cơ hội mới. Loại cách dịch thừa số lượng cho giải nhất.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-013 · v_hsk25_1743 · 通 · FIXED

Bài 76 · Hỏi đường gần ga tàu

沿着这条路能走到哪儿？ Yánzhe zhè tiáo lù néng zǒu dào nǎr? — Đi theo con đường này thì đến đâu?

这条路一直通到地铁站。 Zhè tiáo lù yìzhí tōng dào dìtiězhàn. — Lối này dẫn thẳng đến ga tàu điện ngầm.

- `new_context_vi` · Tìm đường đi bộ → Hỏi đường gần ga tàu
- `question_zh` · 从这里能走到公园吗？ → 沿着这条路能走到哪儿？
- `question_pinyin` · Cóng zhèlǐ néng zǒu dào gōngyuán ma? → Yánzhe zhè tiáo lù néng zǒu dào nǎr?
- `question_vi` · Từ đây đi bộ đến công viên được không? → Đi theo con đường này thì đến đâu?
- `model_zh` · 能，这条小路通到公园的北门。 → 这条路一直通到地铁站。
- `model_pinyin` · Néng, zhè tiáo xiǎolù tōng dào gōngyuán de běimén. → Zhè tiáo lù yìzhí tōng dào dìtiězhàn.
- `model_vi` · Được, con đường nhỏ này thông tới cổng bắc công viên. → Lối này dẫn thẳng đến ga tàu điện ngầm.

Tách khỏi lối vào công viên trong bài gốc, dùng 通到 với điểm đến mới.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-014 · v_hsk25_1622 · 入 · FIXED

Bài 76 · Đọc lời nhắc trên cửa tòa nhà

门上的牌子写着什么？ Mén shang de páizi xiězhe shénme? — Tấm biển trên cửa ghi gì?

写着“入内请先登记”。 Xiězhe “rùnèi qǐng xiān dēngjì”. — Biển ghi “Xin đăng ký trước khi vào”.

- `new_context_vi` · Đọc biển cấm vào → Đọc lời nhắc trên cửa tòa nhà
- `model_zh` · 写着“禁止入内”。 → 写着“入内请先登记”。
- `model_pinyin` · Xiězhe “jìnzhǐ rùnèi”. → Xiězhe “rùnèi qǐng xiān dēngjì”.
- `model_vi` · Ghi “Cấm vào”. → Biển ghi “Xin đăng ký trước khi vào”.
- `usage_note_vi` · 入内 là vào trong; chủ yếu xuất hiện trong cụm/biển báo, khẩu ngữ dùng 进去. → 入内 nghĩa là vào trong, thường thấy trên biển báo. Khi nói có thể dùng 进去.

Đổi biển cấm vào sang chỉ dẫn đăng ký khi vào tòa nhà để tránh lặp ý 无票不得入.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-015 · v_hsk25_1920 · 责任 · FIXED

Bài 9 · Chia sẻ việc nhà

家务应该由谁来做？ Jiāwù yīnggāi yóu shéi lái zuò? — Ai nên đảm nhận việc nhà?

这是大家的共同责任。 Zhè shì dàjiā de gòngtóng zérèn. — Đây là trách nhiệm chung của mọi người.

- `question_zh` · 家里的事应该谁来做？ → 家务应该由谁来做？
- `question_pinyin` · Jiā lǐ de shì yīnggāi shéi lái zuò? → Jiāwù yīnggāi yóu shéi lái zuò?
- `question_vi` · Ai nên làm việc nhà? → Ai nên đảm nhận việc nhà?
- `qa_indirect` · False → True

Hỏi bằng 家务 và 由 để rõ trách nhiệm. Câu trả lời gián tiếp nhấn mạnh việc chung.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-016 · v_hsk25_1663 · 食物 · FIXED

Bài 44 · Chuẩn bị cho buổi dã ngoại

明天去野餐，你打算带什么？ Míngtiān qù yěcān, nǐ dǎsuàn dài shénme? — Mai đi dã ngoại bạn định mang gì?

我想带些方便吃的食物。 Wǒ xiǎng dài xiē fāngbiàn chī de shíwù. — Mình muốn mang theo đồ ăn tiện dùng.

- `new_context_vi` · Chọn món dễ tiêu → Chuẩn bị cho buổi dã ngoại
- `question_zh` · 你胃不舒服，今天想吃什么？ → 明天去野餐，你打算带什么？
- `question_pinyin` · Nǐ wèi bù shūfu, jīntiān xiǎng chī shénme? → Míngtiān qù yěcān, nǐ dǎsuàn dài shénme?
- `question_vi` · Bạn khó chịu ở dạ dày, hôm nay muốn ăn gì? → Mai đi dã ngoại bạn định mang gì?
- `model_zh` · 我想吃容易消化的食物。 → 我想带些方便吃的食物。
- `model_pinyin` · Wǒ xiǎng chī róngyì xiāohuà de shíwù. → Wǒ xiǎng dài xiē fāngbiàn chī de shíwù.
- `model_vi` · Tôi muốn ăn thức ăn dễ tiêu. → Mình muốn mang theo đồ ăn tiện dùng.
- `usage_note_vi` · 食物 là thức ăn nói chung; không tự xem câu là tư vấn y tế. → 食物 chỉ thức ăn nói chung. 带些食物 nghĩa là mang theo ít đồ ăn.

Đổi bối cảnh ăn uống ở phòng khám sang dã ngoại và tập cách mô tả đồ ăn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-017 · v_hsk25_1875 · 赢得 · FIXED

Bài 15 · Nhận xét về cách cư xử

他总是主动帮助别人，大家怎么看他？ Tā zǒngshì zhǔdòng bāngzhù biérén, dàjiā zěnme kàn tā? — Anh ấy luôn chủ động giúp người khác, mọi người nghĩ gì về anh ấy?

他赢得了大家的尊重。 Tā yíngdé le dàjiā de zūnzhòng. — Anh ấy đã nhận được sự tôn trọng của mọi người.

- `new_context_vi` · Hỏi kết quả trận đấu → Nhận xét về cách cư xử
- `question_zh` · 你们昨晚的比赛结果怎么样？ → 他总是主动帮助别人，大家怎么看他？
- `question_pinyin` · Nǐmen zuówǎn de bǐsài jiéguǒ zěnmeyàng? → Tā zǒngshì zhǔdòng bāngzhù biérén, dàjiā zěnme kàn tā?
- `question_vi` · Kết quả trận đấu tối qua của các bạn thế nào? → Anh ấy luôn chủ động giúp người khác, mọi người nghĩ gì về anh ấy?
- `model_zh` · 我们赢得了这场比赛。 → 他赢得了大家的尊重。
- `model_pinyin` · Wǒmen yíngdé le zhè chǎng bǐsài. → Tā yíngdé le dàjiā de zūnzhòng.
- `model_vi` · Chúng tôi đã thắng trận này. → Anh ấy đã nhận được sự tôn trọng của mọi người.

Tránh lặp 赢得比赛, tập 赢得尊重 với lý do rõ ràng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-018 · v_hsk25_1503 · 美丽 · FIXED

Bài 23 · Nhận xét ảnh cưới

你觉得照片里的新娘怎么样？ Nǐ juéde zhàopiàn lǐ de xīnniáng zěnmeyàng? — Bạn thấy cô dâu trong ảnh thế nào?

她穿着白色的婚纱，非常美丽。 Tā chuānzhe báisè de hūnshā, fēicháng měilì. — Cô ấy mặc váy cưới màu trắng, trông rất xinh đẹp.

- `new_context_vi` · Kể chuyến du lịch → Nhận xét ảnh cưới
- `question_zh` · 你为什么还想去那个地方？ → 你觉得照片里的新娘怎么样？
- `question_pinyin` · Nǐ wèishénme hái xiǎng qù nà ge dìfang? → Nǐ juéde zhàopiàn lǐ de xīnniáng zěnmeyàng?
- `question_vi` · Vì sao bạn còn muốn đến nơi ấy? → Bạn thấy cô dâu trong ảnh thế nào?
- `model_zh` · 因为那里的风景很美丽。 → 她穿着白色的婚纱，非常美丽。
- `model_pinyin` · Yīnwèi nàlǐ de fēngjǐng hěn měilì. → Tā chuānzhe báisè de hūnshā, fēicháng měilì.
- `model_vi` · Vì phong cảnh ở đó rất đẹp. → Cô ấy mặc váy cưới màu trắng, trông rất xinh đẹp.

Dùng 美丽 để tả cô dâu thay vì phong cảnh như bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-019 · v_hsk25_1271 · 观众 · PASS

Bài 17 · Hỏi số người xem

昨晚的电影有很多人看吗？ Zuówǎn de diànyǐng yǒu hěn duō rén kàn ma? — Phim tối qua có nhiều người xem không?

有，电影院里坐满了观众。 Yǒu, diànyǐngyuàn lǐ zuòmǎn le guānzhòng. — Có, rạp phim chật kín khán giả.


坐满了观众 thể hiện mức độ đông trong rạp phim. Câu đáp giữ đúng chủ thể người xem.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-020 · v_hsk25_1851 · 演出 · FIXED

Bài 17 · Chia sẻ kế hoạch tối thứ Bảy

周六晚上你有什么安排？ Zhōuliù wǎnshang nǐ yǒu shénme ānpái? — Tối thứ Bảy bạn có lịch gì?

我打算去看一场演出。 Wǒ dǎsuàn qù kàn yì chǎng yǎnchū. — Tôi định đi xem một buổi biểu diễn.

- `new_context_vi` · Rủ đi xem biểu diễn → Chia sẻ kế hoạch tối thứ Bảy

Sửa tiêu đề vì người đáp chỉ nói kế hoạch, chưa rủ ai đi cùng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-021 · v_hsk25_1179 · 顿 · FIXED

Bài 16 · Mời mọi người đi ăn mừng sinh nhật

你想怎么庆祝生日？ Nǐ xiǎng zěnme qìngzhù shēngrì? — Bạn muốn mừng sinh nhật thế nào?

我想请大家吃顿饭。 Wǒ xiǎng qǐng dàjiā chī dùn fàn. — Tôi muốn mời mọi người ăn một bữa.

- `new_context_vi` · Mời bạn ăn tối → Mời mọi người đi ăn mừng sinh nhật

Câu gốc không nói bữa tối. Tiêu đề mới bám đúng ý mời ăn sinh nhật.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-022 · v_hsk25_1981 · 自然 · PASS

Bài 64 · Hỏi sở thích đi chơi

周末你更喜欢去哪儿玩？ Zhōumò nǐ gèng xǐhuan qù nǎr wán? — Cuối tuần bạn thích đi đâu chơi hơn?

我更喜欢到户外去，亲近大自然。 Wǒ gèng xǐhuan dào hùwài qù, qīnjìn dàzìrán. — Tôi thích ra ngoài trời, hòa mình vào thiên nhiên hơn.


亲近大自然 diễn đạt sở thích cuối tuần tự nhiên, phân biệt rõ danh từ và phó từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-023 · v_hsk25_1155 · 地球 · FIXED

Bài 23 · Giải thích thói quen mang túi riêng

为什么你出门总是带自己的袋子？ Wèishénme nǐ chūmén zǒngshì dài zìjǐ de dàizi? — Vì sao ra ngoài bạn luôn mang túi riêng?

我想少用塑料袋，保护地球。 Wǒ xiǎng shǎo yòng sùliàodài, bǎohù dìqiú. — Tôi muốn dùng ít túi nhựa để bảo vệ Trái Đất.

- `new_context_vi` · Nói về dùng túi giấy → Giải thích thói quen mang túi riêng

Không có chi tiết túi giấy trong câu Trung, sửa tên tình huống.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-024 · v_hsk25_1695 · 帅 · PASS

Bài 60 · Nhận xét kiểu tóc

你觉得我这个新发型怎么样？ Nǐ juéde wǒ zhè ge xīn fàxíng zěnmeyàng? — Bạn thấy kiểu tóc mới của tôi thế nào?

挺帅的，很适合你。 Tǐng shuài de, hěn shìhé nǐ. — Khá bảnh, rất hợp với bạn.


挺帅的 dùng để khen kiểu tóc hợp với người hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-025 · v_hsk25_1755 · 推 · FIXED

Bài 33 · Hỏi cách mở cửa

这扇门怎么打不开？ Zhè shàn mén zěnme dǎ bu kāi? — Cánh cửa này sao không mở được?

你要往里推，不是往外拉。 Nǐ yào wǎng lǐ tuī, bú shì wǎng wài lā. — Bạn phải đẩy vào trong, không phải kéo ra ngoài.

- `question_pinyin` · Zhè shàn mén zěnme dǎ bù kāi? → Zhè shàn mén zěnme dǎ bu kāi?

不 ở giữa động từ và bổ ngữ khả năng đọc nhẹ, khác bú trong 不是.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-026 · v_hsk25_1339 · 加上 · FIXED

Bài 36 · Giải thích tiến độ trễ

这批货为什么还没做好？ Zhè pī huò wèishénme hái méi zuòhǎo? — Sao lô hàng này vẫn chưa làm xong?

人手不够，加上材料来晚了。 Rénshǒu bú gòu, jiāshàng cáiliào lái wǎn le. — Thiếu người, thêm vào đó vật liệu đến muộn.

- `question_zh` · 这批货为什么还没完成？ → 这批货为什么还没做好？
- `question_pinyin` · Zhè pī huò wèishénme hái méi wánchéng? → Zhè pī huò wèishénme hái méi zuòhǎo?
- `question_vi` · Vì sao lô hàng này vẫn chưa xong? → Sao lô hàng này vẫn chưa làm xong?

Thay 完成 chung chung bằng 做好 khi hỏi lô hàng đã làm xong chưa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-027 · v_hsk25_1983 · 自信 · FIXED

Bài 29 · Hỏi cảm giác khi báo cáo lần đầu

第一次做报告，你紧张吗？ Dì yī cì zuò bàogào, nǐ jǐnzhāng ma? — Lần đầu báo cáo, bạn có căng thẳng không?

有一点儿，不过我现在比以前自信多了。 Yǒu yìdiǎnr, búguò wǒ xiànzài bǐ yǐqián zìxìn duō le. — Có một chút, nhưng giờ tôi tự tin hơn trước nhiều.

- `new_context_vi` · Động viên báo cáo → Hỏi cảm giác khi báo cáo lần đầu

Người hỏi thăm cảm giác khi trình bày lần đầu, không trực tiếp động viên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-028 · v_hsk25_1586 · 轻 · PASS

Bài 67 · Chọn hộp dễ vận chuyển

这两个箱子哪个比较容易搬？ Zhè liǎng ge xiāngzi nǎ ge bǐjiào róngyì bān? — Hai thùng này thùng nào dễ chuyển hơn?

这个比较轻，先搬这个吧。 Zhè ge bǐjiào qīng, xiān bān zhè ge ba. — Cái này nhẹ hơn, chuyển cái này trước nhé.


轻 chỉ khối lượng thay vì cách lau. Câu trả lời có cả tiêu chí và đề xuất ưu tiên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-029 · v_hsk25_1377 · 教育 · FIXED

Bài 29 · Hỏi nội dung buổi đào tạo

新员工第一天要学什么？ Xīn yuángōng dì yī tiān yào xué shénme? — Ngày đầu nhân viên mới phải học gì?

他们要接受安全教育。 Tāmen yào jiēshòu ānquán jiàoyù. — Họ phải được đào tạo về an toàn.

- `new_context_vi` · Hỏi kinh nghiệm nghề → Hỏi nội dung buổi đào tạo
- `question_zh` · 你以前在哪个行业工作？ → 新员工第一天要学什么？
- `question_pinyin` · Nǐ yǐqián zài nǎ ge hángyè gōngzuò? → Xīn yuángōng dì yī tiān yào xué shénme?
- `question_vi` · Trước đây bạn làm trong ngành nào? → Ngày đầu nhân viên mới phải học gì?
- `model_zh` · 我以前从事教育工作。 → 他们要接受安全教育。
- `model_pinyin` · Wǒ yǐqián cóngshì jiàoyù gōngzuò. → Tāmen yào jiēshòu ānquán jiàoyù.
- `model_vi` · Trước đây tôi làm công việc giáo dục. → Họ phải được đào tạo về an toàn.
- `usage_note_vi` · 从事教育工作 là làm nghề giáo dục. → 接受安全教育 là được đào tạo về an toàn. 教育 dùng với nội dung đào tạo.

Mở rộng ngữ cảnh ngoài công việc giáo dục nói chung sang công tác đào tạo nhân viên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-030 · v_hsk25_1163 · 订 · FIXED

Bài 50 · Kiểm tra việc đặt phòng họp

明天开会的地方安排好了吗？ Míngtiān kāihuì de dìfang ānpáihǎo le ma? — Đã lo xong chỗ họp ngày mai chưa?

我已经订好了三楼的会议室。 Wǒ yǐjīng dìnghǎo le sān lóu de huìyìshì. — Tôi đã đặt xong phòng họp ở tầng ba.

- `new_context_vi` · Chuẩn bị đi công tác → Kiểm tra việc đặt phòng họp
- `question_zh` · 明天出差的车票买好了吗？ → 明天开会的地方安排好了吗？
- `question_pinyin` · Míngtiān chūchāi de chēpiào mǎihǎo le ma? → Míngtiān kāihuì de dìfang ānpáihǎo le ma?
- `question_vi` · Vé xe đi công tác ngày mai mua xong chưa? → Đã lo xong chỗ họp ngày mai chưa?
- `model_zh` · 已经订好了，是早上八点的车。 → 我已经订好了三楼的会议室。
- `model_pinyin` · Yǐjīng dìnghǎo le, shì zǎoshang bā diǎn de chē. → Wǒ yǐjīng dìnghǎo le sān lóu de huìyìshì.
- `model_vi` · Đặt xong rồi, là chuyến tám giờ sáng. → Tôi đã đặt xong phòng họp ở tầng ba.
- `usage_note_vi` · 订票 đặt vé, không đồng nghĩa đã thanh toán nếu chưa nêu. → 订会议室 là đặt phòng họp. 订好 diễn tả đã đặt xong.

Không suy từ đặt sang mua. Chuyển sang đặt phòng họp, tránh lặp 订车票.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-031 · v_hsk25_1990 · 左右 · PASS

Bài 50 · Báo thời gian kiểm tra

检查这批产品需要多长时间？ Jiǎnchá zhè pī chǎnpǐn xūyào duō cháng shíjiān? — Cần bao lâu để kiểm tra lô sản phẩm này?

两个小时左右。 Liǎng ge xiǎoshí zuǒyòu. — Khoảng hai tiếng.


左右 đứng sau 两个小时, giữ đúng ý thời gian kiểm tra ước lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-032 · v_hsk25_1699 · 说法 · FIXED

Bài 62 · Xác nhận lời giải thích

客户认为是包装出了问题，你同意吗？ Kèhù rènwéi shì bāozhuāng chū le wèntí, nǐ tóngyì ma? — Khách hàng cho rằng bao bì có vấn đề, bạn đồng ý không?

现在还不能确定这种说法是否正确。 Xiànzài hái bù néng quèdìng zhè zhǒng shuōfǎ shìfǒu zhèngquè. — Hiện chưa thể xác định cách giải thích này có đúng không.

- `qa_indirect` · False → True
- `usage_note_vi` · 说法 là cách nói/quan điểm; không chỉ thuyết giảng. → 这种说法 chỉ nhận định của khách hàng. Câu đáp giữ ý chưa thể kết luận.

Người đáp chưa khẳng định đồng ý hay phản đối. Đánh dấu gián tiếp, tách nghĩa theo ngữ cảnh.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-033 · v_hsk25_1903 · 远离 · FIXED

Bài 38 · Hỏi chỗ để thùng giấy

纸箱能放在热源旁边吗？ Zhǐxiāng néng fàng zài rèyuán pángbiān ma? — Có thể đặt thùng giấy cạnh nguồn nhiệt không?

不应该，纸箱应该远离热源。 Bù yīnggāi, zhǐxiāng yīnggāi yuǎnlí rèyuán. — Không nên, thùng giấy nên để xa nguồn nhiệt.

- `question_zh` · 根据这条提示，纸箱应该放在热源附近吗？ → 纸箱能放在热源旁边吗？
- `question_pinyin` · Gēnjù zhè tiáo tíshì, zhǐxiāng yīnggāi fàng zài rèyuán fùjìn ma? → Zhǐxiāng néng fàng zài rèyuán pángbiān ma?
- `question_vi` · Theo lời nhắc này, có nên đặt thùng giấy gần nguồn nhiệt không? → Có thể đặt thùng giấy cạnh nguồn nhiệt không?
- `new_context_vi` · Biển cảnh báo khu vực làm việc → Hỏi chỗ để thùng giấy

Không yêu cầu đọc một biển báo chưa được cung cấp. Chuyển sang phản xạ chọn vị trí.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-034 · v_hsk25_1475 · 列 · PASS

Bài 66 · Chuẩn bị bảng lỗi

开会前我们需要准备什么？ Kāihuì qián wǒmen xūyào zhǔnbèi shénme? — Trước cuộc họp chúng ta cần chuẩn bị gì?

先列出今天发现的问题。 Xiān lièchū jīntiān fāxiàn de wèntí. — Trước tiên liệt kê các vấn đề phát hiện hôm nay.


列出今天发现的问题 diễn đạt đúng việc liệt kê lỗi trước cuộc họp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-035 · v_hsk25_1357 · 将来 · PASS

Bài 29 · Kế hoạch phát triển nghề

你以后想做什么工作？ Nǐ yǐhòu xiǎng zuò shénme gōngzuò? — Sau này bạn muốn làm công việc gì?

将来我想负责产品质量管理。 Jiānglái wǒ xiǎng fùzé chǎnpǐn zhìliàng guǎnlǐ. — Trong tương lai tôi muốn phụ trách quản lý chất lượng sản phẩm.


将来 đối ứng 以后, gợi mục tiêu nghề nghiệp cụ thể trong quản lý chất lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-036 · v_hsk25_1078 · 乘 · PASS

Bài 50 · Chọn phương tiện công tác

你准备怎么去客户那边？ Nǐ zhǔnbèi zěnme qù kèhù nà biān? — Bạn định đi tới chỗ khách hàng bằng cách nào?

我准备乘高铁过去。 Wǒ zhǔnbèi chéng gāotiě guòqù. — Tôi định đi tàu cao tốc tới đó.


Đổi từ ô tô sang tàu cao tốc, giữ 乘 chéng trong ngữ cảnh đi công tác.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-037 · v_hsk25_1112 · 答 · PASS

Bài 40 · Kiểm tra sau đào tạo

刚才的安全知识题你做得怎么样？ Gāngcái de ānquán zhīshi tí nǐ zuò de zěnmeyàng? — Bạn làm bài kiến thức an toàn vừa rồi thế nào?

十道题我答对了九道。 Shí dào tí wǒ dá duì le jiǔ dào. — Mười câu tôi trả lời đúng chín câu.


十道题 và 九道 đối ứng rõ, đáp đúng số câu với 答 dá.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-038 · v_hsk25_1444 · 快速 · FIXED

Bài 22 · Tìm báo cáo cũ

这个系统最方便的地方是什么？ Zhè ge xìtǒng zuì fāngbiàn de dìfang shì shénme? — Điểm tiện nhất của hệ thống này là gì?

它能帮助我们快速找到以前的报告。 Tā néng bāngzhù wǒmen kuàisù zhǎodào yǐqián de bàogào. — Hệ thống giúp chúng tôi nhanh chóng tìm được các báo cáo cũ.

- `model_vi` · Nó có thể giúp chúng tôi nhanh chóng tìm báo cáo cũ. → Hệ thống giúp chúng tôi nhanh chóng tìm được các báo cáo cũ.
- `new_context_vi` · Tìm báo cáo lỗi → Tìm báo cáo cũ

Làm rõ kết quả của 找到 và bỏ chi tiết lỗi không xuất hiện trong câu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-039 · v_hsk25_1463 · 理想 · FIXED

Bài 29 · Chọn nghề mơ ước

你最想找什么样的工作？ Nǐ zuì xiǎng zhǎo shénme yàng de gōngzuò? — Bạn muốn tìm công việc như thế nào nhất?

我理想中的工作既能让我学到东西，又能让我帮助别人。 Wǒ lǐxiǎng zhōng de gōngzuò jì néng ràng wǒ xué dào dōngxi, yòu néng ràng wǒ bāngzhù biérén. — Công việc lý tưởng của tôi là công việc giúp tôi vừa học hỏi vừa giúp đỡ người khác.

- `model_vi` · Công việc lý tưởng cho tôi vừa học hỏi vừa giúp đỡ người khác. → Công việc lý tưởng của tôi là công việc giúp tôi vừa học hỏi vừa giúp đỡ người khác.

Câu Việt cần diễn đạt cả hai lợi ích song song của việc làm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-040 · v_hsk25_1953 · 只好 · FIXED

Bài 12 · Đổi cách gửi báo cáo

办公室断网了，报告又得马上交，怎么办？ Bàngōngshì duànwǎng le, bàogào yòu děi mǎshàng jiāo, zěnme bàn? — Văn phòng mất mạng mà báo cáo phải nộp ngay, làm sao đây?

我们只好先用手机发送。 Wǒmen zhǐhǎo xiān yòng shǒujī fāsòng. — Chúng tôi đành gửi trước bằng điện thoại.

- `question_zh` · 网络坏了，报告又急着交，怎么办？ → 办公室断网了，报告又得马上交，怎么办？
- `question_pinyin` · Wǎngluò huài le, bàogào yòu jízhe jiāo, zěnme bàn? → Bàngōngshì duànwǎng le, bàogào yòu děi mǎshàng jiāo, zěnme bàn?
- `question_vi` · Mạng hỏng, báo cáo lại cần nộp gấp, làm sao? → Văn phòng mất mạng mà báo cáo phải nộp ngay, làm sao đây?

Làm rõ mạng văn phòng gặp trục trặc, còn điện thoại có thể gửi. Dùng cách nói tự nhiên hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-041 · v_hsk25_1564 · 期 · FIXED

Bài 74 · Tìm bài đọc trên tạp chí

这篇文章登在第几期杂志上？ Zhè piān wénzhāng dēng zài dì jǐ qī zázhì shang? — Bài viết này đăng trên tạp chí số mấy?

登在今年的第三期。 Dēng zài jīnnián de dì sān qī. — Đăng trên số thứ ba năm nay.

- `new_context_vi` · Hỏi tập podcast → Tìm bài đọc trên tạp chí
- `question_zh` · 这个节目我们要听第几期？ → 这篇文章登在第几期杂志上？
- `question_pinyin` · Zhè ge jiémù wǒmen yào tīng dì jǐ qī? → Zhè piān wénzhāng dēng zài dì jǐ qī zázhì shang?
- `question_vi` · Chúng ta cần nghe tập thứ mấy của chương trình này? → Bài viết này đăng trên tạp chí số mấy?
- `model_zh` · 听第五期。 → 登在今年的第三期。
- `model_pinyin` · Tīng dì wǔ qī. → Dēng zài jīnnián de dì sān qī.
- `model_vi` · Nghe tập thứ năm. → Đăng trên số thứ ba năm nay.
- `usage_note_vi` · 期 lượng từ cho số/tập chương trình định kỳ. → 第几期 hỏi số của một ấn phẩm định kỳ.

Thay tập chương trình bằng số tạp chí, duy trì 期 làm lượng từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-042 · v_hsk25_1250 · 工厂 · FIXED

Bài 30 · Đọc thông tin nơi sản xuất

这家公司在哪里生产商品？ Zhè jiā gōngsī zài nǎlǐ shēngchǎn shāngpǐn? — Công ty này sản xuất hàng ở đâu?

在城外的一家工厂里生产。 Zài chéngwài de yì jiā gōngchǎng lǐ shēngchǎn. — Hàng được sản xuất tại một nhà máy ngoài thành phố.

- `model_zh` · 它在城外有一家工厂。 → 在城外的一家工厂里生产。
- `model_pinyin` · Tā zài chéngwài yǒu yì jiā gōngchǎng. → Zài chéngwài de yì jiā gōngchǎng lǐ shēngchǎn.
- `model_vi` · Công ty có một nhà máy ngoài thành phố. → Hàng được sản xuất tại một nhà máy ngoài thành phố.

Câu cũ chỉ nêu nơi có nhà máy. Khẳng định trực tiếp nơi sản xuất theo câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-043 · v_hsk25_1814 · 小说 · FIXED

Bài 20 · Hỏi loại sách

你最近在读什么书？ Nǐ zuìjìn zài dú shénme shū? — Gần đây bạn đang đọc sách gì?

我最近在看一本中文小说。 Wǒ zuìjìn zài kàn yì běn Zhōngwén xiǎoshuō. — Gần đây tôi đang đọc một cuốn tiểu thuyết tiếng Trung.

- `question_zh` · 你最近喜欢看什么书？ → 你最近在读什么书？
- `question_pinyin` · Nǐ zuìjìn xǐhuan kàn shénme shū? → Nǐ zuìjìn zài dú shénme shū?
- `question_vi` · Gần đây bạn thích đọc sách gì? → Gần đây bạn đang đọc sách gì?

Hỏi sách đang đọc thay cho sở thích để khớp với 在看.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-044 · v_hsk25_1838 · 学院 · FIXED

Bài 14 · Hỏi nơi học trong trường

你妹妹在哪儿学画画？ Nǐ mèimei zài nǎr xué huàhuà? — Em gái bạn học vẽ ở đâu?

她在我们大学的美术学院学习。 Tā zài wǒmen dàxué de měishù xuéyuàn xuéxí. — Em ấy học ở khoa mỹ thuật của trường đại học chúng tôi.

- `new_context_vi` · Tìm đơn vị tổ chức → Hỏi nơi học trong trường
- `question_zh` · 这次讲座是谁组织的？ → 你妹妹在哪儿学画画？
- `question_pinyin` · Zhè cì jiǎngzuò shì shéi zǔzhī de? → Nǐ mèimei zài nǎr xué huàhuà?
- `question_vi` · Buổi chuyên đề này do ai tổ chức? → Em gái bạn học vẽ ở đâu?
- `model_zh` · 是我们学院组织的。 → 她在我们大学的美术学院学习。
- `model_pinyin` · Shì wǒmen xuéyuàn zǔzhī de. → Tā zài wǒmen dàxué de měishù xuéyuàn xuéxí.
- `model_vi` · Do khoa của chúng tôi tổ chức. → Em ấy học ở khoa mỹ thuật của trường đại học chúng tôi.

Thay chủ đề đơn vị tổ chức đã có bằng nơi học. Giữ nghĩa 学院 theo cơ cấu trường.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-045 · v_hsk25_1601 · 全球 · PASS

Bài 30 · Hỏi phạm vi thị trường

这家公司的产品只在国内销售吗？ Zhè jiā gōngsī de chǎnpǐn zhǐ zài guónèi xiāoshòu ma? — Sản phẩm công ty này chỉ bán trong nước thôi sao?

不是，产品销往全球。 Bú shì, chǎnpǐn xiāowǎng quánqiú. — Không, sản phẩm được bán đi khắp thế giới.


销往全球 trả lời chính xác phạm vi bán hàng, phủ định giới hạn 只在国内.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-046 · v_hsk25_1968 · 专门 · FIXED

Bài 69 · Hỏi mục đích lớp học

这个班是给谁开的？ Zhè ge bān shì gěi shéi kāi de? — Lớp này mở cho ai?

这个班是专门为初学者开的。 Zhè ge bān shì zhuānmén wèi chūxuézhě kāi de. — Lớp này được mở riêng cho người mới học.

- `model_zh` · 这个班专门为想练口语的人开设。 → 这个班是专门为初学者开的。
- `model_pinyin` · Zhè ge bān zhuānmén wèi xiǎng liàn kǒuyǔ de rén kāishè. → Zhè ge bān shì zhuānmén wèi chūxuézhě kāi de.
- `model_vi` · Lớp này mở riêng cho những người muốn luyện khẩu ngữ. → Lớp này được mở riêng cho người mới học.

Chuyển đối tượng lớp học sang người mới học, tránh lặp lớp luyện nói ở bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-047 · v_hsk25_1344 · 家长 · PASS

Bài 51 · Hỏi người được mời họp

周五学校请哪些人来开会？ Zhōuwǔ xuéxiào qǐng nǎxiē rén lái kāihuì? — Thứ Sáu trường mời những ai họp?

请学生的家长来开会。 Qǐng xuéshēng de jiāzhǎng lái kāihuì. — Mời phụ huynh học sinh tới họp.


Họp phụ huynh khác với cha mẹ theo dõi học tập. 家长 đọc jiāzhǎng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-048 · v_hsk25_1425 · 科技 · FIXED

Bài 30 · Tìm chủ đề bài đọc

这篇文章介绍机器人在家里的用途，主题是什么？ Zhè piān wénzhāng jièshào jīqìrén zài jiā lǐ de yòngtú, zhǔtí shì shénme? — Bài viết giới thiệu công dụng của rô-bốt trong gia đình. Chủ đề là gì?

主题是科技与日常生活。 Zhǔtí shì kējì yǔ rìcháng shēnghuó. — Chủ đề là khoa học công nghệ và đời sống hằng ngày.

- `question_zh` · 这篇文章主要介绍什么？ → 这篇文章介绍机器人在家里的用途，主题是什么？
- `question_pinyin` · Zhè piān wénzhāng zhǔyào jièshào shénme? → Zhè piān wénzhāng jièshào jīqìrén zài jiā lǐ de yòngtú, zhǔtí shì shénme?
- `question_vi` · Bài văn này chủ yếu giới thiệu điều gì? → Bài viết giới thiệu công dụng của rô-bốt trong gia đình. Chủ đề là gì?
- `model_zh` · 主要介绍科技怎样改变我们的生活。 → 主题是科技与日常生活。
- `model_pinyin` · Zhǔyào jièshào kējì zěnyàng gǎibiàn wǒmen de shēnghuó. → Zhǔtí shì kējì yǔ rìcháng shēnghuó.
- `model_vi` · Chủ yếu giới thiệu khoa học công nghệ thay đổi cuộc sống ra sao. → Chủ đề là khoa học công nghệ và đời sống hằng ngày.

Tránh yêu cầu đoán nội dung bài vắng mặt. Thêm căn cứ về công nghệ trong câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-049 · v_hsk25_1102 · 从此 · FIXED

Bài 53 · Kể bước ngoặt học tập

你什么时候开始喜欢阅读？ Nǐ shénme shíhou kāishǐ xǐhuan yuèdú? — Bạn bắt đầu thích đọc từ khi nào?

去年我读了一本有趣的书，从此就爱上了阅读。 Qùnián wǒ dú le yì běn yǒuqù de shū, cóngcǐ jiù àishàng le yuèdú. — Năm ngoái tôi đọc một cuốn sách thú vị và từ đó mê đọc sách.

- `model_zh` · 去年读完那本书，从此我就爱上了阅读。 → 去年我读了一本有趣的书，从此就爱上了阅读。
- `model_pinyin` · Qùnián dú wán nà běn shū, cóngcǐ wǒ jiù àishàng le yuèdú. → Qùnián wǒ dú le yì běn yǒuqù de shū, cóngcǐ jiù àishàng le yuèdú.
- `model_vi` · Năm ngoái đọc xong cuốn sách đó, từ đó tôi yêu thích việc đọc. → Năm ngoái tôi đọc một cuốn sách thú vị và từ đó mê đọc sách.

Thêm chủ thể ở mệnh đề đầu để 从此 nối rõ mốc và sự thay đổi. Bỏ lặp từ đó trong tiếng Việt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B05-050 · v_hsk25_1842 · 亚洲 · FIXED

Bài 71 · Xác định vị trí địa lý

越南和中国都在哪个洲？ Yuènán hé Zhōngguó dōu zài nǎ ge zhōu? — Việt Nam và Trung Quốc cùng thuộc châu lục nào?

这两个国家都在亚洲。 Zhè liǎng ge guójiā dōu zài Yàzhōu. — Cả hai nước đều ở châu Á.

- `new_context_vi` · Tham quan triển lãm → Xác định vị trí địa lý
- `question_zh` · 这些展品来自哪个洲？ → 越南和中国都在哪个洲？
- `question_pinyin` · Zhèxiē zhǎnpǐn láizì nǎ ge zhōu? → Yuènán hé Zhōngguó dōu zài nǎ ge zhōu?
- `question_vi` · Những hiện vật này đến từ châu lục nào? → Việt Nam và Trung Quốc cùng thuộc châu lục nào?
- `model_zh` · 这些展品主要来自亚洲。 → 这两个国家都在亚洲。
- `model_pinyin` · Zhèxiē zhǎnpǐn zhǔyào láizì Yàzhōu. → Zhè liǎng ge guójiā dōu zài Yàzhōu.
- `model_vi` · Những hiện vật này chủ yếu đến từ châu Á. → Cả hai nước đều ở châu Á.

Chuyển từ hiện vật bảo tàng sang hỏi vị trí địa lý để ngữ cảnh mới có đáp án xác định.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 06 · 50 mục

### D02-B06-001 · v_hsk25_1439 · 空 · FIXED

Bài 56 · Nhờ bạn giúp chuyển nhà

明天下班后能帮我搬家吗？ Míngtiān xiàbān hòu néng bāng wǒ bānjiā ma? — Mai tan làm bạn có thể giúp tôi chuyển nhà không?

可以，我六点以后有空。 Kěyǐ, wǒ liù diǎn yǐhòu yǒu kòng. — Được, sau sáu giờ tôi rảnh.

- `new_context_vi` · Rủ bạn đánh cầu lông → Nhờ bạn giúp chuyển nhà
- `question_zh` · 明天下班后能一起打羽毛球吗？ → 明天下班后能帮我搬家吗？
- `question_pinyin` · Míngtiān xiàbān hòu néng yìqǐ dǎ yǔmáoqiú ma? → Míngtiān xiàbān hòu néng bāng wǒ bānjiā ma?
- `question_vi` · Ngày mai tan làm có thể đánh cầu lông cùng nhau không? → Mai tan làm bạn có thể giúp tôi chuyển nhà không?

Chuyển từ hẹn chơi thể thao sang nhờ giúp chuyển nhà. 有空 vẫn đọc kòng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-002 · v_hsk25_1915 · 再说 · PASS

Bài 73 · Hoãn mua điện thoại

你为什么不换新手机？ Nǐ wèishénme bú huàn xīn shǒujī? — Vì sao bạn không đổi điện thoại mới?

旧的还能用，再说新的太贵了。 Jiù de hái néng yòng, zàishuō xīn de tài guì le. — Máy cũ vẫn dùng được, hơn nữa máy mới quá đắt.


再说 bổ sung lý do giá cao, phân biệt với nghĩa bàn sau. 不 đổi thanh trước 换.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-003 · v_hsk25_1016 · 抱 · FIXED

Bài 58 · Giúp trông bé khi bé buồn ngủ

孩子困了，你能帮一下忙吗？ Háizi kùn le, nǐ néng bāng yíxià máng ma? — Bé buồn ngủ rồi, bạn giúp một chút được không?

好，我来抱他。 Hǎo, wǒ lái bào tā. — Được, để tôi bế bé.

- `new_context_vi` · Đón trẻ ở nhà → Giúp trông bé khi bé buồn ngủ

Đổi tiêu đề cho đúng hành động bế bé khi buồn ngủ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-004 · v_hsk25_1407 · 究竟 · FIXED

Bài 63 · Chờ tàu đến muộn

你怎么还在看手机？ Nǐ zěnme hái zài kàn shǒujī? — Sao bạn vẫn xem điện thoại thế?

我想查查火车究竟为什么晚点了。 Wǒ xiǎng chácha huǒchē jiūjìng wèishénme wǎndiǎn le. — Tôi muốn tra xem rốt cuộc vì sao tàu đến muộn.

- `new_context_vi` · Hỏi túi đồ bị thất lạc → Chờ tàu đến muộn
- `question_zh` · 你找到钥匙了吗？ → 你怎么还在看手机？
- `question_pinyin` · Nǐ zhǎodào yàoshi le ma? → Nǐ zěnme hái zài kàn shǒujī?
- `question_vi` · Bạn tìm được chìa khóa chưa? → Sao bạn vẫn xem điện thoại thế?
- `model_zh` · 还没，我想知道它究竟掉在哪儿了。 → 我想查查火车究竟为什么晚点了。
- `model_pinyin` · Hái méi, wǒ xiǎng zhīdào tā jiūjìng diào zài nǎr le. → Wǒ xiǎng chácha huǒchē jiūjìng wèishénme wǎndiǎn le.
- `model_vi` · Chưa, tôi muốn biết rốt cuộc nó rơi ở đâu. → Tôi muốn tra xem rốt cuộc vì sao tàu đến muộn.

Tiêu đề nói túi, câu hỏi lại nói chìa khóa. Đổi sang tìm nguyên nhân trễ tàu, tránh lặp thất lạc của bài gốc. 查查 là động từ đơn lặp lại để nói xem thử. Âm thứ hai đọc nhẹ, cùng cách ghi như 看看 và 试试.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-005 · v_hsk25_1501 · 美好 · FIXED

Bài 23 · Chia sẻ ký ức đẹp

你还记得我们一起上学的日子吗？ Nǐ hái jìde wǒmen yìqǐ shàngxué de rìzi ma? — Bạn còn nhớ những ngày chúng mình cùng đi học không?

记得，那是一段美好的回忆。 Jìde, nà shì yí duàn měihǎo de huíyì. — Nhớ, đó là một kỷ niệm đẹp.

- `question_zh` · 你还记得上次和家人旅行吗？ → 你还记得我们一起上学的日子吗？
- `question_pinyin` · Nǐ hái jìde shàng cì hé jiārén lǚxíng ma? → Nǐ hái jìde wǒmen yìqǐ shàngxué de rìzi ma?
- `question_vi` · Bạn còn nhớ chuyến du lịch với gia đình lần trước không? → Bạn còn nhớ những ngày chúng mình cùng đi học không?

Đổi sang kỷ niệm thời đi học để tách khỏi chuyến đi trong bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-006 · v_hsk25_1721 · 躺 · PASS

Bài 65 · Hỏi cách thư giãn

工作了一天，你回家想做什么？ Gōngzuò le yì tiān, nǐ huí jiā xiǎng zuò shénme? — Làm việc cả ngày, về nhà bạn muốn làm gì?

我想躺在沙发上休息一下。 Wǒ xiǎng tǎng zài shāfā shang xiūxi yíxià. — Tôi muốn nằm trên sofa nghỉ một chút.


躺在沙发上 miêu tả tư thế và vị trí tại nhà. 一下 đọc yíxià.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-007 · v_hsk25_1415 · 聚会 · PASS

Bài 31 · Hẹn gặp bạn cũ

这个周日你们有什么活动？ Zhè ge zhōurì nǐmen yǒu shénme huódòng? — Chủ nhật này các bạn có hoạt động gì?

我们几个老朋友要聚会。 Wǒmen jǐ ge lǎo péngyou yào jùhuì. — Mấy người bạn cũ chúng tôi sẽ họp mặt.


聚会 là động từ trong kế hoạch gặp bạn cũ, khác lời mời sinh nhật.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-008 · v_hsk25_1750 · 痛 · FIXED

Bài 26 · Hỏi vị trí đau

你刚才搬东西以后哪里不舒服？ Nǐ gāngcái bān dōngxi yǐhòu nǎlǐ bù shūfu? — Vừa rồi khuân đồ xong, bạn thấy khó chịu ở đâu?

我的腰有点痛。 Wǒ de yāo yǒudiǎn tòng. — Tôi hơi đau thắt lưng.

- `question_vi` · Sau khi khuân đồ vừa rồi, bạn khó chịu ở đâu? → Vừa rồi khuân đồ xong, bạn thấy khó chịu ở đâu?
- `model_zh` · 我的胳膊有点痛。 → 我的腰有点痛。
- `model_pinyin` · Wǒ de gēbo yǒudiǎn tòng. → Wǒ de yāo yǒudiǎn tòng.
- `model_vi` · Cánh tay tôi hơi đau. → Tôi hơi đau thắt lưng.

Đổi chỗ đau để tránh lặp lại cánh tay trong bài. Sửa trật tự thời gian tiếng Việt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-009 · v_hsk25_1381 · 接着 · PASS

Bài 28 · Hỏi bước tiếp theo khi nấu

菜洗好了，下一步做什么？ Cài xǐhǎo le, xià yí bù zuò shénme? — Rau rửa xong rồi, bước tiếp theo làm gì?

接着把菜切好。 Jiēzhe bǎ cài qiēhǎo. — Tiếp theo cắt rau cho xong.


接着 nối bước thái rau sau khi rửa, 下一步 đọc xià yí bù.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-010 · v_hsk25_1322 · 激动 · PASS

Bài 15 · Chia sẻ tin trúng tuyển

你收到录取通知的时候是什么感觉？ Nǐ shōudào lùqǔ tōngzhī de shíhou shì shénme gǎnjué? — Khi nhận thông báo trúng tuyển, bạn cảm thấy thế nào?

我特别激动。 Wǒ tèbié jīdòng. — Tôi vô cùng xúc động.


激动 diễn tả sự xúc động khi trúng tuyển, không dịch máy móc thành kích động.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-011 · v_hsk25_1539 · 女性 · FIXED

Bài 61 · Hỏi đối tượng của đợt khám sức khỏe

这次体检是给哪些员工安排的？ Zhè cì tǐjiǎn shì gěi nǎxiē yuángōng ānpái de? — Đợt khám sức khỏe này được bố trí cho những nhân viên nào?

这次体检只面向女性员工。 Zhè cì tǐjiǎn zhǐ miànxiàng nǚxìng yuángōng. — Đợt khám này chỉ dành cho nhân viên nữ.

- `new_context_vi` · Hỏi đối tượng buổi khám sức khỏe giả định → Hỏi đối tượng của đợt khám sức khỏe
- `usage_note_vi` · 女性 cách gọi trung tính, tương đối trang trọng; đây là tình huống giả định. → 女性员工 là nhân viên nữ, cách gọi tương đối trang trọng trong thông báo.

只面向女性员工 giữ giới hạn đối tượng. Rút gọn ghi chú để hợp lời thông báo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-012 · v_hsk25_1109 · 错过 · FIXED

Bài 49 · Đến rạp sau giờ chiếu

你怎么没看懂这个故事？ Nǐ zěnme méi kàndǒng zhè ge gùshi? — Sao bạn lại không hiểu câu chuyện này?

我来晚了，错过了电影的开头。 Wǒ lái wǎn le, cuòguò le diànyǐng de kāitóu. — Tôi đến muộn nên bỏ lỡ phần đầu phim.

- `new_context_vi` · Hỏi vì sao đổi chuyến → Đến rạp sau giờ chiếu
- `question_zh` · 你怎么坐了下一班车？ → 你怎么没看懂这个故事？
- `question_pinyin` · Nǐ zěnme zuò le xià yì bān chē? → Nǐ zěnme méi kàndǒng zhè ge gùshi?
- `question_vi` · Sao bạn lại đi chuyến sau? → Sao bạn lại không hiểu câu chuyện này?
- `model_zh` · 我刚才错过了第一班车。 → 我来晚了，错过了电影的开头。
- `model_pinyin` · Wǒ gāngcái cuòguò le dì yī bān chē. → Wǒ lái wǎn le, cuòguò le diànyǐng de kāitóu.
- `model_vi` · Tôi vừa lỡ chuyến đầu tiên. → Tôi đến muộn nên bỏ lỡ phần đầu phim.

Thay việc lỡ xe bằng bỏ lỡ phần đầu phim. 错过 khác 差点儿错过 ở bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-013 · v_hsk25_1020 · 背 · FIXED

Bài 49 · Nhờ bạn mang túi khi leo núi

爬山太累了，你能帮我拿一下包吗？ Páshān tài lèi le, nǐ néng bāng wǒ ná yíxià bāo ma? — Leo núi mệt quá, bạn cầm túi hộ tôi một lát được không?

可以，我帮你背一会儿。 Kěyǐ, wǒ bāng nǐ bēi yíhuìr. — Được, tôi đeo hộ bạn một lúc.

- `question_zh` · 我的背包太重了，你能帮忙吗？ → 爬山太累了，你能帮我拿一下包吗？
- `question_pinyin` · Wǒ de bèibāo tài zhòng le, nǐ néng bāngmáng ma? → Páshān tài lèi le, nǐ néng bāng wǒ ná yíxià bāo ma?
- `question_vi` · Ba lô của tôi nặng quá, bạn giúp được không? → Leo núi mệt quá, bạn cầm túi hộ tôi một lát được không?
- `new_context_vi` · Chuẩn bị đi leo núi → Nhờ bạn mang túi khi leo núi

Bỏ chữ đích khỏi câu hỏi để nghe và phản xạ bằng động từ 背 bēi. Giữ biến điệu ở 一会儿.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-014 · v_hsk25_1787 · 吸 · FIXED

Bài 64 · Hỏi cách uống nước dừa

你怎么喝椰子里的水？ Nǐ zěnme hē yēzi lǐ de shuǐ? — Bạn uống nước trong quả dừa bằng cách nào?

我用吸管把水吸出来。 Wǒ yòng xīguǎn bǎ shuǐ xī chūlai. — Tôi dùng ống hút để hút nước ra.

- `new_context_vi` · Tận hưởng không khí ngoài trời → Hỏi cách uống nước dừa
- `question_zh` · 你为什么喜欢早上去山上散步？ → 你怎么喝椰子里的水？
- `question_pinyin` · Nǐ wèishénme xǐhuan zǎoshang qù shān shang sànbù? → Nǐ zěnme hē yēzi lǐ de shuǐ?
- `question_vi` · Vì sao bạn thích đi dạo trên núi buổi sáng? → Bạn uống nước trong quả dừa bằng cách nào?
- `model_zh` · 我可以吸到新鲜空气。 → 我用吸管把水吸出来。
- `model_pinyin` · Wǒ kěyǐ xī dào xīnxiān kōngqì. → Wǒ yòng xīguǎn bǎ shuǐ xī chūlai.
- `model_vi` · Tôi có thể hít thở không khí trong lành. → Tôi dùng ống hút để hút nước ra.
- `usage_note_vi` · 吸 + không khí/chất lỏng; khác 吸引. → 吸 là hút. 吸管 là ống hút, còn 吸出来 là hút ra ngoài.

Tập nghĩa hút chất lỏng thay vì lặp lại hít thở trên núi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-015 · v_hsk25_1156 · 地址 · PASS

Bài 32 · Xác nhận địa chỉ giao đồ

快递员需要你提供什么信息？ Kuàidìyuán xūyào nǐ tígōng shénme xìnxī? — Nhân viên giao hàng cần bạn cung cấp thông tin gì?

需要我的收货地址。 Xūyào wǒ de shōuhuò dìzhǐ. — Cần địa chỉ nhận hàng của tôi.


收货地址 trả lời cụ thể thông tin cần thiết khi giao hàng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-016 · v_hsk25_1679 · 收拾 · PASS

Bài 33 · Dọn phòng đón khách

客人一会儿就来了，你打算先做什么？ Kèrén yíhuìr jiù lái le, nǐ dǎsuàn xiān zuò shénme? — Khách lát nữa tới, bạn định làm gì trước?

我先收拾一下客厅。 Wǒ xiān shōushi yíxià kètīng. — Tôi dọn phòng khách trước.


收拾客厅 đúng ngữ cảnh đón khách. 拾 là âm nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-017 · v_hsk25_1963 · 周围 · PASS

Bài 45 · Hỏi tiện ích quanh nhà

你住的地方买东西方便吗？ Nǐ zhù de dìfang mǎi dōngxi fāngbiàn ma? — Chỗ bạn ở mua đồ tiện không?

方便，周围有好几家超市。 Fāngbiàn, zhōuwéi yǒu hǎo jǐ jiā chāoshì. — Tiện, xung quanh có mấy siêu thị.


周围 chỉ phạm vi quanh nhà. Có nhiều siêu thị giải thích vì sao tiện.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-018 · v_hsk25_1002 · 爱情 · FIXED

Bài 58 · Trò chuyện về nội dung phim

这部电影讲的是友情吗？ Zhè bù diànyǐng jiǎng de shì yǒuqíng ma? — Bộ phim này nói về tình bạn à?

不是，讲的是两个人的爱情故事。 Bú shì, jiǎng de shì liǎng ge rén de àiqíng gùshi. — Không, phim kể chuyện tình của hai người.

- `new_context_vi` · Chia sẻ quan điểm tình cảm → Trò chuyện về nội dung phim
- `question_zh` · 你觉得两个人在一起最重要的是什么？ → 这部电影讲的是友情吗？
- `question_pinyin` · Nǐ juéde liǎng ge rén zài yìqǐ zuì zhòngyào de shì shénme? → Zhè bù diànyǐng jiǎng de shì yǒuqíng ma?
- `question_vi` · Bạn thấy điều gì quan trọng nhất khi hai người bên nhau? → Bộ phim này nói về tình bạn à?
- `model_zh` · 我觉得好的爱情需要互相理解。 → 不是，讲的是两个人的爱情故事。
- `model_pinyin` · Wǒ juéde hǎo de àiqíng xūyào hùxiāng lǐjiě. → Bú shì, jiǎng de shì liǎng ge rén de àiqíng gùshi.
- `model_vi` · Tôi thấy tình yêu tốt đẹp cần thấu hiểu lẫn nhau. → Không, phim kể chuyện tình của hai người.

Thay quan điểm tình cảm vốn lặp 互相理解 bằng cách xác định chủ đề phim.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-019 · v_hsk25_1989 · 尊重 · FIXED

Bài 24 · Bất đồng quan điểm

朋友的意见和你不同，你会怎么做？ Péngyou de yìjiàn hé nǐ bù tóng, nǐ huì zěnme zuò? — Nếu một người bạn có ý kiến khác bạn, bạn sẽ làm gì?

我会尊重他的想法。 Wǒ huì zūnzhòng tā de xiǎngfǎ. — Tôi sẽ tôn trọng suy nghĩ của người ấy.

- `question_vi` · Nếu bạn bè có ý kiến khác bạn, bạn sẽ làm sao? → Nếu một người bạn có ý kiến khác bạn, bạn sẽ làm gì?

Nêu rõ một người bạn để khớp đại từ 他 trong câu trả lời.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-020 · v_hsk25_1590 · 庆祝 · PASS

Bài 27 · Mừng bạn tốt nghiệp

今晚你们为什么要一起吃饭？ Jīnwǎn nǐmen wèishénme yào yìqǐ chīfàn? — Tối nay vì sao các bạn ăn cùng nhau?

我们要庆祝小李毕业。 Wǒmen yào qìngzhù Xiǎo Lǐ bìyè. — Chúng tôi muốn mừng Tiểu Lý tốt nghiệp.


庆祝小李毕业 diễn đạt đúng mục đích tích cực của bữa ăn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-021 · v_hsk25_1696 · 顺便 · PASS

Bài 11 · Nhờ mua đồ trên đường

你下班经过超市，能帮我买瓶牛奶吗？ Nǐ xiàbān jīngguò chāoshì, néng bāng wǒ mǎi píng niúnǎi ma? — Tan làm bạn đi qua siêu thị, có thể mua hộ tôi chai sữa không?

没问题，我顺便买一瓶。 Méi wèntí, wǒ shùnbiàn mǎi yì píng. — Không vấn đề, tôi tiện đường mua một chai.


顺便 gắn với việc ghé mua sữa trên đường về, giữ 一瓶 đọc yì píng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-022 · v_hsk25_1834 · 修 · FIXED

Bài 18 · Xử lý khi xe đạp hỏng

要是你的自行车坏了，你会怎么办？ Yàoshi nǐ de zìxíngchē huài le, nǐ huì zěnme bàn? — Nếu xe đạp của bạn bị hỏng, bạn sẽ làm gì?

我会把它送到店里修。 Wǒ huì bǎ tā sòng dào diàn lǐ xiū. — Tôi sẽ đưa nó đến cửa hàng sửa.

- `question_zh` · 我的自行车坏了，你会怎么办？ → 要是你的自行车坏了，你会怎么办？
- `question_pinyin` · Wǒ de zìxíngchē huài le, nǐ huì zěnme bàn? → Yàoshi nǐ de zìxíngchē huài le, nǐ huì zěnme bàn?
- `question_vi` · Xe đạp của tôi hỏng, bạn sẽ làm sao? → Nếu xe đạp của bạn bị hỏng, bạn sẽ làm gì?
- `new_context_vi` · Hẹn sửa xe đạp → Xử lý khi xe đạp hỏng

Đổi câu hỏi giả định về chủ xe để đại từ 我 nhất quán với người đưa xe đi sửa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-023 · v_hsk25_1783 · 无聊 · FIXED

Bài 60 · Giải thích lý do muốn đi dạo

你怎么突然想出去走走？ Nǐ zěnme tūrán xiǎng chūqu zǒuzou? — Sao bạn bỗng muốn ra ngoài đi dạo?

一个人在家太无聊了。 Yí ge rén zài jiā tài wúliáo le. — Ở nhà một mình chán quá.

- `new_context_vi` · Nhận xét phim → Giải thích lý do muốn đi dạo
- `question_zh` · 你觉得那部电影值得看吗？ → 你怎么突然想出去走走？
- `question_pinyin` · Nǐ juéde nà bù diànyǐng zhíde kàn ma? → Nǐ zěnme tūrán xiǎng chūqu zǒuzou?
- `question_vi` · Bạn thấy bộ phim đó đáng xem không? → Sao bạn bỗng muốn ra ngoài đi dạo?
- `model_zh` · 不太值得，我觉得有点无聊。 → 一个人在家太无聊了。
- `model_pinyin` · Bú tài zhíde, wǒ juéde yǒudiǎn wúliáo. → Yí ge rén zài jiā tài wúliáo le.
- `model_vi` · Không đáng lắm, tôi thấy hơi chán. → Ở nhà một mình chán quá.

Đổi nhận xét phim sang cảm giác ở nhà, phân biệt người thấy chán với sự vật nhàm chán.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-024 · v_hsk25_1267 · 故意 · FIXED

Bài 24 · Giải thích sơ suất

你是不是有意把我的纸弄湿了？ Nǐ shì bu shì yǒuyì bǎ wǒ de zhǐ nòng shī le? — Bạn cố tình làm ướt giấy của tôi à?

对不起，我不是故意的。 Duìbuqǐ, wǒ bú shì gùyì de. — Xin lỗi, tôi không cố ý.

- `question_pinyin` · Nǐ shì bú shì yǒuyì bǎ wǒ de zhǐ nòng shī le? → Nǐ shì bu shì yǒuyì bǎ wǒ de zhǐ nòng shī le?
- `question_vi` · Bạn có chủ ý làm ướt giấy của tôi không? → Bạn cố tình làm ướt giấy của tôi à?

不 trong câu hỏi chính phản 是不是 thường đọc nhẹ. Giữ bú shì ở câu trả lời phủ định.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-025 · v_hsk25_1290 · 好处 · FIXED

Bài 44 · Nêu ích lợi đi bộ

你为什么走路去上班，不开车？ Nǐ wèishénme zǒulù qù shàngbān, bù kāichē? — Sao bạn đi bộ đi làm mà không lái xe?

少开车对环境有好处。 Shǎo kāichē duì huánjìng yǒu hǎochù. — Hạn chế lái xe có lợi cho môi trường.

- `question_zh` · 你为什么喜欢晚饭后散步？ → 你为什么走路去上班，不开车？
- `question_pinyin` · Nǐ wèishénme xǐhuan wǎnfàn hòu sànbù? → Nǐ wèishénme zǒulù qù shàngbān, bù kāichē?
- `question_vi` · Vì sao bạn thích đi bộ sau bữa tối? → Sao bạn đi bộ đi làm mà không lái xe?
- `model_zh` · 因为适当散步对身体有好处。 → 少开车对环境有好处。
- `model_pinyin` · Yīnwèi shìdàng sànbù duì shēntǐ yǒu hǎochù. → Shǎo kāichē duì huánjìng yǒu hǎochù.
- `model_vi` · Vì đi bộ phù hợp có lợi cho sức khỏe. → Hạn chế lái xe có lợi cho môi trường.
- `usage_note_vi` · 对…有好处 nêu lợi ích; không khẳng định chữa bệnh. → 对…有好处 là có lợi cho ai hoặc điều gì.

Chuyển sang lợi ích của việc đi bộ đối với môi trường, tránh lặp 对身体有好处.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-026 · v_hsk25_1058 · 不如 · PASS

Bài 39 · So sánh hai cách ghi báo cáo

你觉得手写记录和电子记录哪个更方便？ Nǐ juéde shǒuxiě jìlù hé diànzǐ jìlù nǎ ge gèng fāngbiàn? — Bạn thấy ghi tay hay ghi điện tử tiện hơn?

对我来说，手写记录不如电子记录方便。 Duì wǒ lái shuō, shǒuxiě jìlù bùrú diànzǐ jìlù fāngbiàn. — Theo tôi, ghi tay không tiện bằng ghi điện tử.


Trật tự A 不如 B 方便 thể hiện đúng ghi tay kém tiện hơn ghi điện tử.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-027 · v_hsk25_1749 · 桶 · PASS

Bài 67 · Hỏi nơi để dụng cụ vệ sinh

你把拖把放在哪儿了？ Nǐ bǎ tuōbǎ fàng zài nǎr le? — Bạn để cây lau nhà ở đâu rồi?

我把它放在空桶里了。 Wǒ bǎ tā fàng zài kōng tǒng lǐ le. — Tôi để nó trong chiếc xô trống.


空桶 là xô rỗng, phân biệt kōng trong câu này và kòng trong 有空.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-028 · v_hsk25_1977 · 准时 · PASS

Bài 41 · Hẹn giờ giao ca

明天交接班你能按时到吗？ Míngtiān jiāojiēbān nǐ néng ànshí dào ma? — Ngày mai giao ca bạn đến đúng giờ được không?

放心，我会准时到。 Fàngxīn, wǒ huì zhǔnshí dào. — Yên tâm, tôi sẽ đến đúng giờ.


准时到 là lời cam kết đến đúng giờ giao ca. 放心 phù hợp với lời trấn an.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-029 · v_hsk25_1925 · 着火 · FIXED

Bài 38 · Thông báo tình huống giả định

演习中，你看到办公室冒烟，会怎么报告？ Yǎnxí zhōng, nǐ kàndào bàngōngshì màoyān, huì zěnme bàogào? — Trong buổi diễn tập, nếu thấy văn phòng bốc khói, bạn sẽ báo thế nào?

我会说：“办公室可能着火了！” Wǒ huì shuō: “Bàngōngshì kěnéng zháohuǒ le!” — Tôi sẽ nói “Văn phòng có thể đang cháy!”

- `question_zh` · 演习中如果看到仓库冒烟，你会怎么报告？ → 演习中，你看到办公室冒烟，会怎么报告？
- `question_pinyin` · Yǎnxí zhōng rúguǒ kàndào cāngkù màoyān, nǐ huì zěnme bàogào? → Yǎnxí zhōng, nǐ kàndào bàngōngshì màoyān, huì zěnme bàogào?
- `question_vi` · Trong diễn tập nếu thấy kho bốc khói, bạn báo thế nào? → Trong buổi diễn tập, nếu thấy văn phòng bốc khói, bạn sẽ báo thế nào?
- `model_zh` · 我会报告仓库可能着火了。 → 我会说：“办公室可能着火了！”
- `model_pinyin` · Wǒ huì bàogào cāngkù kěnéng zháohuǒ le. → Wǒ huì shuō: “Bàngōngshì kěnéng zháohuǒ le!”
- `model_vi` · Tôi sẽ báo cáo kho có thể đang cháy. → Tôi sẽ nói “Văn phòng có thể đang cháy!”

Thay kho bốc khói đã có bằng diễn tập ở văn phòng, giữ 可能 để không suy diễn từ khói thành cháy chắc chắn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-030 · v_hsk25_1374 · 教师 · PASS

Bài 40 · Giới thiệu người dạy kỹ thuật

这次质量培训是谁来讲课？ Zhè cì zhìliàng péixùn shì shéi lái jiǎngkè? — Ai giảng buổi đào tạo chất lượng lần này?

是一位有经验的职业学校教师。 Shì yí wèi yǒu jīngyàn de zhíyè xuéxiào jiàoshī. — Là một giáo viên trường nghề có kinh nghiệm.


教师 là giáo viên trường nghề, không đánh đồng mọi người hướng dẫn với giáo viên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-031 · v_hsk25_1041 · 播放 · FIXED

Bài 40 · Chuẩn bị họp trực tuyến

大家怎么检查电脑有没有声音？ Dàjiā zěnme jiǎnchá diànnǎo yǒu méiyǒu shēngyīn? — Mọi người kiểm tra xem máy tính có tiếng hay không bằng cách nào?

可以先播放一段录音。 Kěyǐ xiān bōfàng yí duàn lùyīn. — Có thể phát thử một đoạn ghi âm trước.

- `new_context_vi` · Hỏi nội dung trình chiếu → Chuẩn bị họp trực tuyến
- `question_zh` · 我们要先看什么材料？ → 大家怎么检查电脑有没有声音？
- `question_pinyin` · Wǒmen yào xiān kàn shénme cáiliào? → Dàjiā zěnme jiǎnchá diànnǎo yǒu méiyǒu shēngyīn?
- `question_vi` · Chúng ta cần xem tài liệu gì trước? → Mọi người kiểm tra xem máy tính có tiếng hay không bằng cách nào?
- `model_zh` · 老师先播放操作视频。 → 可以先播放一段录音。
- `model_pinyin` · Lǎoshī xiān bōfàng cāozuò shìpín. → Kěyǐ xiān bōfàng yí duàn lùyīn.
- `model_vi` · Giáo viên phát video thao tác trước. → Có thể phát thử một đoạn ghi âm trước.
- `usage_note_vi` · 播放 + video/âm thanh, không phải 录制. → 播放录音 là phát bản ghi âm. 录音 cũng có thể làm động từ với nghĩa ghi âm.

Thay chiếu video thao tác bằng phát bản ghi âm, tránh lặp nguyên hoạt động bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-032 · v_hsk25_1611 · 人数 · PASS

Bài 38 · Kiểm tra số người ca sáng

早班的出勤情况怎么样？ Zǎobān de chūqín qíngkuàng zěnmeyàng? — Tình hình đi làm ca sáng thế nào?

实际出勤人数是二十八人。 Shíjì chūqín rénshù shì èrshíbā rén. — Số người thực tế đi làm là 28 người.


出勤人数 cho biết số người có mặt, không nhầm với tổng biên chế.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-033 · v_hsk25_1466 · 例如 · PASS

Bài 66 · Nêu ví dụ về lỗi đóng gói

你能具体说说常见的包装问题吗？ Nǐ néng jùtǐ shuōshuo chángjiàn de bāozhuāng wèntí ma? — Bạn có thể nói cụ thể về lỗi đóng gói thường gặp không?

例如标签贴错了。 Lìrú biāoqiān tiē cuò le. — Ví dụ, nhãn bị dán sai.


例如 đưa ra một ví dụ dán sai nhãn, phù hợp hỏi về lỗi đóng gói thường gặp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-034 · v_hsk25_1238 · 高速 · FIXED

Bài 50 · Hỏi tốc độ máy đóng gói

这台包装机现在运行得快吗？ Zhè tái bāozhuāngjī xiànzài yùnxíng de kuài ma? — Máy đóng gói này hiện chạy có nhanh không?

很快，它正在高速运转。 Hěn kuài, tā zhèngzài gāosù yùnzhuǎn. — Nhanh lắm, máy đang chạy ở tốc độ cao.

- `new_context_vi` · Hỏi lộ trình đi công tác → Hỏi tốc độ máy đóng gói
- `question_zh` · 到客户公司我们应该走哪条路？ → 这台包装机现在运行得快吗？
- `question_pinyin` · Dào kèhù gōngsī wǒmen yīnggāi zǒu nǎ tiáo lù? → Zhè tái bāozhuāngjī xiànzài yùnxíng de kuài ma?
- `question_vi` · Đến công ty khách hàng chúng ta nên đi tuyến nào? → Máy đóng gói này hiện chạy có nhanh không?
- `model_zh` · 走高速比较快。 → 很快，它正在高速运转。
- `model_pinyin` · Zǒu gāosù bǐjiào kuài. → Hěn kuài, tā zhèngzài gāosù yùnzhuǎn.
- `model_vi` · Đi đường cao tốc nhanh hơn. → Nhanh lắm, máy đang chạy ở tốc độ cao.
- `usage_note_vi` · 走高速 là khẩu ngữ của 走高速公路. → 高速运转 là vận hành với tốc độ cao. Trong 走高速, 高速 lại chỉ đường cao tốc.

Đổi từ lộ trình sang tốc độ máy để chuyển nghĩa 高速 sang sản xuất.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-035 · v_hsk25_1105 · 粗 · FIXED

Bài 35 · So sánh vật liệu dạng dây

这根电线直径三毫米，那根两毫米，哪根更细？ Zhè gēn diànxiàn zhíjìng sān háomǐ, nà gēn liǎng háomǐ, nǎ gēn gèng xì? — Dây điện này có đường kính ba milimét, dây kia hai milimét. Dây nào mảnh hơn?

那根更细，这根比较粗。 Nà gēn gèng xì, zhè gēn bǐjiào cū. — Dây kia mảnh hơn, dây này to hơn.

- `question_zh` · 这两根电线哪根比较粗？ → 这根电线直径三毫米，那根两毫米，哪根更细？
- `question_pinyin` · Zhè liǎng gēn diànxiàn nǎ gēn bǐjiào cū? → Zhè gēn diànxiàn zhíjìng sān háomǐ, nà gēn liǎng háomǐ, nǎ gēn gèng xì?
- `question_vi` · Hai sợi dây điện này sợi nào to hơn? → Dây điện này có đường kính ba milimét, dây kia hai milimét. Dây nào mảnh hơn?
- `model_zh` · 左边这根比较粗。 → 那根更细，这根比较粗。
- `model_pinyin` · Zuǒbiān zhè gēn bǐjiào cū. → Nà gēn gèng xì, zhè gēn bǐjiào cū.
- `model_vi` · Sợi bên trái to hơn. → Dây kia mảnh hơn, dây này to hơn.

Tránh lộ chữ đích và đưa dữ kiện đủ để so sánh, không đòi nhìn vật mẫu ngoài màn hình.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-036 · v_hsk25_1451 · 来得及 · PASS

Bài 41 · Hỏi khả năng hoàn thành đúng hạn

今天四点前能把检查结果交上去吗？ Jīntiān sì diǎn qián néng bǎ jiǎnchá jiéguǒ jiāo shàngqu ma? — Trước bốn giờ hôm nay có thể nộp kết quả kiểm tra không?

可以，现在开始还来得及。 Kěyǐ, xiànzài kāishǐ hái láidejí. — Được, bắt đầu bây giờ vẫn kịp.


来得及 diễn đạt còn đủ thời gian để nộp kết quả, khác với đã hoàn thành.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-037 · v_hsk25_1605 · 缺少 · PASS

Bài 66 · Báo vật tư thiếu

第二组为什么还没开始生产？ Dì èr zǔ wèishénme hái méi kāishǐ shēngchǎn? — Vì sao tổ hai vẫn chưa bắt đầu sản xuất?

因为他们缺少一种材料。 Yīnwèi tāmen quēshǎo yì zhǒng cáiliào. — Vì họ thiếu một loại vật liệu.


缺少一种材料 trả lời cụ thể nguyên nhân chậm sản xuất. 一种 đọc yì zhǒng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-038 · v_hsk25_1791 · 细 · PASS

Bài 35 · Chọn dây đúng kích cỡ

这根线能穿过这个小孔吗？ Zhè gēn xiàn néng chuānguò zhè ge xiǎokǒng ma? — Sợi dây này có thể xuyên qua lỗ nhỏ này không?

能，这根线很细。 Néng, zhè gēn xiàn hěn xì. — Có thể, sợi dây này rất mảnh.


穿过小孔 gắn 细 với đường kính dây trong thao tác thực tế.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-039 · v_hsk25_1124 · 大大 · PASS

Bài 67 · Nêu lợi ích sắp xếp dụng cụ

把工具放在固定位置有什么效果？ Bǎ gōngjù fàng zài gùdìng wèizhì yǒu shénme xiàoguǒ? — Đặt dụng cụ ở vị trí cố định có tác dụng gì?

这样可以大大减少找工具的时间。 Zhèyàng kěyǐ dàdà jiǎnshǎo zhǎo gōngjù de shíjiān. — Như vậy có thể giảm đáng kể thời gian tìm dụng cụ.


大大减少 bổ nghĩa cho mức giảm thời gian tìm dụng cụ, tương ứng giảm đáng kể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-040 · v_hsk25_1117 · 打工 · FIXED

Bài 39 · Kể kinh nghiệm làm thêm

你上大学的时候有工作经验吗？ Nǐ shàng dàxué de shíhou yǒu gōngzuò jīngyàn ma? — Lúc học đại học bạn có kinh nghiệm làm việc không?

有，那时候我周末在餐厅打工。 Yǒu, nà shíhou wǒ zhōumò zài cāntīng dǎgōng. — Có, hồi đó cuối tuần tôi làm thêm ở nhà hàng.

- `model_zh` · 有，我周末在餐厅打工。 → 有，那时候我周末在餐厅打工。
- `model_pinyin` · Yǒu, wǒ zhōumò zài cāntīng dǎgōng. → Yǒu, nà shíhou wǒ zhōumò zài cāntīng dǎgōng.
- `model_vi` · Có, cuối tuần tôi làm thêm ở nhà hàng. → Có, hồi đó cuối tuần tôi làm thêm ở nhà hàng.

Làm rõ kinh nghiệm thời sinh viên trong quá khứ ở câu đáp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-041 · v_hsk25_1361 · 奖学金 · FIXED

Bài 14 · Hỏi hỗ trợ chi phí học

学校有没有给成绩好的学生提供奖励？ Xuéxiào yǒu méiyǒu gěi chéngjì hǎo de xuéshēng tígōng jiǎnglì? — Trường có thưởng cho học sinh đạt thành tích tốt không?

有，成绩优秀的学生能拿到奖学金。 Yǒu, chéngjì yōuxiù de xuéshēng néng nádào jiǎngxuéjīn. — Có, học sinh có thành tích xuất sắc có thể nhận học bổng.

- `model_zh` · 有，他们可以申请奖学金。 → 有，成绩优秀的学生能拿到奖学金。
- `model_pinyin` · Yǒu, tāmen kěyǐ shēnqǐng jiǎngxuéjīn. → Yǒu, chéngjì yōuxiù de xuéshēng néng nádào jiǎngxuéjīn.
- `model_vi` · Có, họ có thể xin học bổng. → Có, học sinh có thành tích xuất sắc có thể nhận học bổng.
- `usage_note_vi` · 申请奖学金 xin học bổng. → 拿到奖学金 là nhận được học bổng. 申请奖学金 mới chỉ là nộp đơn xin.

Thay thủ tục xin học bổng bằng phần thưởng thực tế để khớp câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-042 · v_hsk25_1880 · 用于 · PASS

Bài 69 · Hỏi mục đích ứng dụng

这个软件的主要用途是什么？ Zhè ge ruǎnjiàn de zhǔyào yòngtú shì shénme? — Công dụng chính của phần mềm này là gì?

它主要用于记录学习进度。 Tā zhǔyào yòngyú jìlù xuéxí jìndù. — Nó chủ yếu dùng để ghi lại tiến độ học tập.


主要用于记录 nêu chính xác công dụng phần mềm theo lối giới thiệu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-043 · v_hsk25_1690 · 暑假 · FIXED

Bài 52 · Hỏi kế hoạch nghỉ hè

今年夏天学校放假后，你打算去哪儿玩？ Jīnnián xiàtiān xuéxiào fàngjià hòu, nǐ dǎsuàn qù nǎr wán? — Hè năm nay khi trường cho nghỉ, bạn định đi đâu chơi?

这个暑假我想去海边玩。 Zhè ge shǔjià wǒ xiǎng qù hǎibiān wán. — Kỳ nghỉ hè này tôi muốn đến biển chơi.

- `question_zh` · 放暑假以后你准备去哪儿？ → 今年夏天学校放假后，你打算去哪儿玩？
- `question_pinyin` · Fàng shǔjià yǐhòu nǐ zhǔnbèi qù nǎr? → Jīnnián xiàtiān xuéxiào fàngjià hòu, nǐ dǎsuàn qù nǎr wán?
- `question_vi` · Khi được nghỉ hè bạn định đi đâu? → Hè năm nay khi trường cho nghỉ, bạn định đi đâu chơi?

Bỏ 暑假 trong câu hỏi. Gợi đủ thời điểm để tự chọn từ ở đáp án.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-044 · v_hsk25_1779 · 文字 · PASS

Bài 20 · Hỏi định dạng tài liệu

这份介绍有图也有声音吗？ Zhè fèn jièshào yǒu tú yě yǒu shēngyīn ma? — Bài giới thiệu này có hình và âm thanh không?

没有，现在只有文字。 Méiyǒu, xiànzài zhǐ yǒu wénzì. — Không, hiện giờ chỉ có chữ viết.


只有文字 loại trừ cả hình và tiếng, phù hợp với câu hỏi có hai thành phần.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-045 · v_hsk25_1837 · 学费 · FIXED

Bài 14 · Hỏi tiền khóa học

在报名之前你最关心哪项费用？ Zài bàomíng zhīqián nǐ zuì guānxīn nǎ xiàng fèiyòng? — Trước khi đăng ký bạn quan tâm khoản phí nào nhất?

我最关心一学期的学费。 Wǒ zuì guānxīn yì xuéqī de xuéfèi. — Tôi quan tâm nhất đến học phí của một học kỳ.

- `question_pinyin` · Zài bàomíng zhīqián nǐ zuì guānxīn nǎ xiàng fèiyong? → Zài bàomíng zhīqián nǐ zuì guānxīn nǎ xiàng fèiyòng?
- `model_vi` · Tôi quan tâm nhất học phí một học kỳ. → Tôi quan tâm nhất đến học phí của một học kỳ.

Dùng cách đọc đầy đủ fèiyòng trong câu hỏi và bổ sung giới từ ở bản dịch.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-046 · v_hsk25_1253 · 功课 · PASS

Bài 51 · Hỏi bài về nhà

你今天放学后为什么还不出去玩？ Nǐ jīntiān fàngxué hòu wèishénme hái bù chūqu wán? — Hôm nay tan học sao bạn chưa ra ngoài chơi?

因为我还没完成功课。 Yīnwèi wǒ hái méi wánchéng gōngkè. — Vì tôi chưa làm xong bài vở.


还没完成功课 giải thích vì sao chưa ra chơi, bảo toàn phủ định.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-047 · v_hsk25_1104 · 从中 · FIXED

Bài 54 · Kể ích lợi bài đọc

你读完这篇文章最大的收获是什么？ Nǐ dú wán zhè piān wénzhāng zuì dà de shōuhuò shì shénme? — Điều quan trọng nhất bạn học được sau khi đọc bài này là gì?

我从中学会了一种新的学习方法。 Wǒ cóngzhōng xuéhuì le yì zhǒng xīn de xuéxí fāngfǎ. — Từ bài đó tôi học được một phương pháp học mới.

- `question_vi` · Đọc xong bài này, thu hoạch lớn nhất của bạn là gì? → Điều quan trọng nhất bạn học được sau khi đọc bài này là gì?

Chuyển cách nói thu hoạch sang cách hỏi tự nhiên hơn trong tiếng Việt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-048 · v_hsk25_1168 · 读者 · FIXED

Bài 20 · Đọc phản hồi sách

这本书为什么这么受欢迎？ Zhè běn shū wèishénme zhème shòu huānyíng? — Vì sao cuốn sách này được yêu thích như vậy?

很多读者觉得它的故事很有趣。 Hěn duō dúzhě juéde tā de gùshi hěn yǒuqù. — Nhiều độc giả thấy câu chuyện trong sách rất thú vị.

- `model_vi` · Nhiều độc giả thấy câu chuyện của nó rất thú vị. → Nhiều độc giả thấy câu chuyện trong sách rất thú vị.

Bỏ đại từ sở hữu cứng nhắc, giữ rõ chủ thể nhận xét là độc giả.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-049 · v_hsk25_1922 · 增长 · FIXED

Bài 30 · Nhận xét số liệu bán hàng giả định

去年卖了三百件，今年卖了四百件，销量有什么变化？ Qùnián mài le sānbǎi jiàn, jīnnián mài le sìbǎi jiàn, xiāoliàng yǒu shénme biànhuà? — Năm ngoái bán được 300 sản phẩm, năm nay bán được 400. Lượng bán thay đổi thế nào?

今年的销量有所增长。 Jīnnián de xiāoliàng yǒusuǒ zēngzhǎng. — Lượng bán năm nay đã tăng lên.

- `new_context_vi` · Nhận xét bảng thống kê giả định → Nhận xét số liệu bán hàng giả định
- `question_zh` · 从这张表可以看出什么变化？ → 去年卖了三百件，今年卖了四百件，销量有什么变化？
- `question_pinyin` · Cóng zhè zhāng biǎo kěyǐ kànchū shénme biànhuà? → Qùnián mài le sānbǎi jiàn, jīnnián mài le sìbǎi jiàn, xiāoliàng yǒu shénme biànhuà?
- `question_vi` · Từ bảng này có thể thấy thay đổi gì? → Năm ngoái bán được 300 sản phẩm, năm nay bán được 400. Lượng bán thay đổi thế nào?
- `model_zh` · 今年的销售额有所增长。 → 今年的销量有所增长。
- `model_pinyin` · Jīnnián de xiāoshòu'é yǒusuǒ zēngzhǎng. → Jīnnián de xiāoliàng yǒusuǒ zēngzhǎng.
- `model_vi` · Doanh số năm nay có tăng lên. → Lượng bán năm nay đã tăng lên.

Không có bảng đi kèm nên đưa số liệu giả định vào câu hỏi để người học tự suy ra chiều tăng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B06-050 · v_hsk25_1145 · 得意 · FIXED

Bài 54 · Nhận xét thái độ sau khi giải bài

小李做出了那道难题，表情怎么样？ Xiǎo Lǐ zuòchū le nà dào nántí, biǎoqíng zěnmeyàng? — Tiểu Lý giải được bài khó ấy, vẻ mặt cậu ấy thế nào?

他得意地笑了。 Tā déyì de xiào le. — Cậu ấy mỉm cười đắc ý.

- `new_context_vi` · Nhận xét thái độ nhận giải → Nhận xét thái độ sau khi giải bài
- `question_zh` · 小李获奖以后表现得怎么样？ → 小李做出了那道难题，表情怎么样？
- `question_pinyin` · Xiǎo Lǐ huòjiǎng yǐhòu biǎoxiàn de zěnmeyàng? → Xiǎo Lǐ zuòchū le nà dào nántí, biǎoqíng zěnmeyàng?
- `question_vi` · Sau khi được giải, Tiểu Lý thể hiện thế nào? → Tiểu Lý giải được bài khó ấy, vẻ mặt cậu ấy thế nào?
- `model_zh` · 他有点得意，到处跟朋友说。 → 他得意地笑了。
- `model_pinyin` · Tā yǒudiǎn déyì, dàochù gēn péngyou shuō. → Tā déyì de xiào le.
- `model_vi` · Anh ấy hơi đắc ý, kể khắp nơi với bạn bè. → Cậu ấy mỉm cười đắc ý.

Thay nhận giải bằng giải được bài khó, diễn đạt thái độ đắc ý qua nét mặt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 07 · 50 mục

### D02-B07-001 · v_hsk25_1588 · 轻松 · PASS

Bài 26 · Hỏi cảm nhận sau nghỉ ngơi

你休息了两天，现在感觉怎么样？ Nǐ xiūxi le liǎng tiān, xiànzài gǎnjué zěnmeyàng? — Bạn nghỉ hai ngày rồi, bây giờ cảm thấy thế nào?

比前几天轻松多了。 Bǐ qián jǐ tiān qīngsōng duō le. — Thoải mái hơn mấy ngày trước nhiều.


轻松多了 kết hợp với 比 để nói trạng thái đã cải thiện sau khi nghỉ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-002 · v_hsk25_1409 · 举 · PASS

Bài 49 · Hỏi cách xin phát biểu

在课堂上想回答问题，该怎么做？ Zài kètáng shang xiǎng huídá wèntí, gāi zěnme zuò? — Trong lớp muốn trả lời câu hỏi thì nên làm gì?

先举手。 Xiān jǔshǒu. — Giơ tay trước.


举手 là hành động xin phát biểu, khác hiệu lệnh của nhân viên bán vé.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-003 · v_hsk25_1493 · 落 · FIXED

Bài 76 · Ngắm cảnh lúc chiều tối

天怎么这么快就黑了？ Tiān zěnme zhème kuài jiù hēi le? — Sao trời tối nhanh thế?

太阳已经落山了。 Tàiyáng yǐjīng luòshān le. — Mặt trời đã lặn rồi.

- `new_context_vi` · Hỏi vì sao sân đầy lá → Ngắm cảnh lúc chiều tối
- `question_zh` · 院子里怎么有这么多叶子？ → 天怎么这么快就黑了？
- `question_pinyin` · Yuànzi lǐ zěnme yǒu zhème duō yèzi? → Tiān zěnme zhème kuài jiù hēi le?
- `question_vi` · Sao trong sân có nhiều lá thế? → Sao trời tối nhanh thế?
- `model_zh` · 昨晚风大，树叶都落下来了。 → 太阳已经落山了。
- `model_pinyin` · Zuówǎn fēng dà, shùyè dōu luò xiàlai le. → Tàiyáng yǐjīng luòshān le.
- `model_vi` · Gió tối qua mạnh, lá cây đều rụng xuống. → Mặt trời đã lặn rồi.
- `usage_note_vi` · 落 luò là rơi/rụng; không dùng âm là trong ngữ cảnh này. → 太阳落山 nghĩa là mặt trời lặn. 落 đọc luò trong cách nói này.

Tránh lặp hình ảnh lá rụng, mở rộng 落 luò sang mặt trời lặn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-004 · v_hsk25_1178 · 队长 · PASS

Bài 15 · Hỏi ai tổ chức tập luyện

明天的足球训练由谁负责？ Míngtiān de zúqiú xùnliàn yóu shéi fùzé? — Buổi tập bóng đá ngày mai do ai phụ trách?

队长负责安排。 Duìzhǎng fùzé ānpái. — Đội trưởng phụ trách sắp xếp.


队长 dùng đúng với người tổ chức tập luyện, 长 đọc zhǎng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-005 · v_hsk25_1488 · 旅馆 · PASS

Bài 23 · Hỏi nơi nghỉ qua đêm

我们明天到那个小镇以后住哪儿？ Wǒmen míngtiān dào nà ge xiǎozhèn yǐhòu zhù nǎr? — Ngày mai đến thị trấn đó chúng ta ở đâu?

我已经在一家旅馆订好房间了。 Wǒ yǐjīng zài yì jiā lǚguǎn dìnghǎo fángjiān le. — Tôi đã đặt xong phòng ở một nhà nghỉ.


订好房间 cho biết đã có chỗ ở tại nhà nghỉ, 一家 đọc yì jiā.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-006 · v_hsk25_1228 · 赶快 · PASS

Bài 49 · Nhắc bạn sắp lỡ xe

车快开了，我们现在怎么办？ Chē kuài kāi le, wǒmen xiànzài zěnme bàn? — Xe sắp chạy rồi, giờ chúng ta làm sao?

赶快上车吧。 Gǎnkuài shàng chē ba. — Mau lên xe thôi.


赶快上车 là lời giục trực tiếp khi xe sắp khởi hành.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-007 · v_hsk25_1631 · 伤心 · PASS

Bài 24 · Hỏi thăm bạn đang buồn

你今天怎么不太想说话？ Nǐ jīntiān zěnme bú tài xiǎng shuōhuà? — Hôm nay sao bạn không muốn nói chuyện lắm?

我的朋友要搬走了，我有点伤心。 Wǒ de péngyou yào bānzǒu le, wǒ yǒudiǎn shāngxīn. — Bạn tôi sắp chuyển đi, tôi hơi buồn.


Sắp chia tay bạn giải thích nỗi buồn. 不太 đọc bú tài.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-008 · v_hsk25_1979 · 仔细 · FIXED

Bài 33 · Nhắc kiểm tra hàng mua

买这件衣服前要注意什么？ Mǎi zhè jiàn yīfu qián yào zhùyì shénme? — Trước khi mua món đồ này cần chú ý gì?

要仔细检查有没有破的地方。 Yào zǐxì jiǎnchá yǒu méiyǒu pò de dìfang. — Cần kiểm tra kỹ xem có chỗ nào rách không.

- `question_vi` · Trước khi mua chiếc áo này cần chú ý gì? → Trước khi mua món đồ này cần chú ý gì?

仔细 miêu tả hành động kiểm tra đồ trước khi mua. Dịch 衣服 khái quát hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-009 · v_hsk25_1583 · 巧克力 · FIXED

Bài 31 · Hỏi sở thích ăn đồ ngọt

她喜欢什么甜食？ Tā xǐhuan shénme tiánshí? — Cô ấy thích đồ ngọt nào?

她最喜欢巧克力。 Tā zuì xǐhuan qiǎokèlì. — Cô ấy thích sô-cô-la nhất.

- `new_context_vi` · Hỏi loại quà ngọt → Hỏi sở thích ăn đồ ngọt

Câu hỏi nói sở thích, không đề cập tặng quà. Sửa tên tình huống.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-010 · v_hsk25_1449 · 辣 · FIXED

Bài 8 · Dặn quán ăn vị nhẹ

这碗面你要什么口味？ Zhè wǎn miàn nǐ yào shénme kǒuwèi? — Bát mì này bạn muốn vị gì?

微辣就行，别放太多辣椒。 Wēilà jiù xíng, bié fàng tài duō làjiāo. — Hơi cay là được, đừng cho nhiều ớt quá.

- `model_zh` · 不要太辣，我不太能吃辣。 → 微辣就行，别放太多辣椒。
- `model_pinyin` · Bú yào tài là, wǒ bú tài néng chī là. → Wēilà jiù xíng, bié fàng tài duō làjiāo.
- `model_vi` · Đừng cay quá, tôi không ăn cay được lắm. → Hơi cay là được, đừng cho nhiều ớt quá.
- `usage_note_vi` · 辣 là vị cay, khác 咸 mặn. → 微辣 là hơi cay, dùng khi chọn mức cay của món ăn.

Tránh lặp nguyên cụm 不太能吃辣 ở bài gốc và thêm lời dặn cụ thể khi gọi món.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-011 · v_hsk25_1483 · 流 · PASS

Bài 23 · Mô tả vòi nước chưa khóa

厨房里怎么有水声？ Chúfáng lǐ zěnme yǒu shuǐshēng? — Sao trong bếp có tiếng nước?

水龙头没关好，水还在流。 Shuǐlóngtóu méi guānhǎo, shuǐ hái zài liú. — Vòi chưa khóa kỹ, nước vẫn chảy.


还在流 diễn tả nước tiếp tục chảy do vòi chưa khóa kỹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-012 · v_hsk25_1066 · 厕所 · PASS

Bài 45 · Tìm nhà vệ sinh

请问，这里有洗手间吗？ Qǐngwèn, zhèlǐ yǒu xǐshǒujiān ma? — Xin hỏi ở đây có nhà vệ sinh không?

有，厕所在二楼。 Yǒu, cèsuǒ zài èr lóu. — Có, nhà vệ sinh ở tầng hai.


洗手间 ở câu hỏi lịch sự và 厕所 khi chỉ đường cùng quy chiếu nhà vệ sinh.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-013 · v_hsk25_1421 · 烤 · PASS

Bài 16 · Hỏi món làm bằng lò

这些土豆是怎么做的？ Zhèxiē tǔdòu shì zěnme zuò de? — Những củ khoai tây này được làm thế nào?

是用烤箱烤的。 Shì yòng kǎoxiāng kǎo de. — Được nướng bằng lò nướng.


用烤箱烤的 nêu rõ cả phương tiện và cách chế biến khoai tây.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-014 · v_hsk25_1872 · 引起 · PASS

Bài 68 · Hỏi lý do hàng xóm phải họp

小区的居民为什么要开会？ Xiǎoqū de jūmín wèishénme yào kāihuì? — Vì sao cư dân khu phố cần họp?

停车问题引起了大家的不满。 Tíngchē wèntí yǐnqǐ le dàjiā de bùmǎn. — Vấn đề đỗ xe gây bất mãn cho mọi người.


引起了大家的不满 trình bày nguyên nhân cuộc họp bằng phản ứng của cư dân.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-015 · v_hsk25_1633 · 稍 · FIXED

Bài 47 · Nhờ điều chỉnh âm lượng

音乐声太大了吗？ Yīnyuè shēng tài dà le ma? — Nhạc có to quá không?

有点儿大，请稍等一下，我来调。 Yǒudiǎnr dà, qǐng shāo děng yíxià, wǒ lái tiáo. — Hơi to, bạn đợi một chút để tôi chỉnh.

- `new_context_vi` · Nhận xét giá hàng → Nhờ điều chỉnh âm lượng
- `question_zh` · 你觉得这家店的价格怎么样？ → 音乐声太大了吗？
- `question_pinyin` · Nǐ juéde zhè jiā diàn de jiàgé zěnmeyàng? → Yīnyuè shēng tài dà le ma?
- `question_vi` · Bạn thấy giá ở cửa hàng này thế nào? → Nhạc có to quá không?
- `model_zh` · 价格稍高，我们再比较一下吧。 → 有点儿大，请稍等一下，我来调。
- `model_pinyin` · Jiàgé shāo gāo, wǒmen zài bǐjiào yíxià ba. → Yǒudiǎnr dà, qǐng shāo děng yíxià, wǒ lái tiáo.
- `model_vi` · Giá hơi cao, chúng ta so sánh thêm nhé. → Hơi to, bạn đợi một chút để tôi chỉnh.
- `usage_note_vi` · 稍 + tính từ/động từ, thường trang trọng hơn 有点儿. → 请稍等 là lời mời đợi một lát, thường dùng khi giao tiếp lịch sự.

Thay nhận xét giá cao giống bài gốc bằng lời đề nghị điều chỉnh âm lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-016 · v_hsk25_1388 · 仅 · FIXED

Bài 27 · Hiểu thông báo giới hạn mua

如果每人最多能买两件，通知上可以怎么写？ Rúguǒ měi rén zuìduō néng mǎi liǎng jiàn, tōngzhī shang kěyǐ zěnme xiě? — Nếu mỗi người được mua tối đa hai món thì có thể viết thông báo thế nào?

每人仅限购买两件。 Měi rén jǐn xiàn gòumǎi liǎng jiàn. — Mỗi người chỉ được phép mua tối đa hai món.

- `question_zh` · 这张促销海报说每人可以买多少？ → 如果每人最多能买两件，通知上可以怎么写？
- `question_pinyin` · Zhè zhāng cùxiāo hǎibào shuō měi rén kěyǐ mǎi duōshao? → Rúguǒ měi rén zuìduō néng mǎi liǎng jiàn, tōngzhī shang kěyǐ zěnme xiě?
- `question_vi` · Áp phích khuyến mại nói mỗi người được mua bao nhiêu? → Nếu mỗi người được mua tối đa hai món thì có thể viết thông báo thế nào?
- `model_zh` · 每人仅限买两件。 → 每人仅限购买两件。
- `model_pinyin` · Měi rén jǐn xiàn mǎi liǎng jiàn. → Měi rén jǐn xiàn gòumǎi liǎng jiàn.
- `model_vi` · Mỗi người chỉ được mua tối đa hai món. → Mỗi người chỉ được phép mua tối đa hai món.

Cung cấp giới hạn mua trong lời hỏi để có cơ sở diễn đạt lại, không yêu cầu xem áp phích bên ngoài.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-017 · v_hsk25_1937 · 正式 · PASS

Bài 28 · Xác nhận ngày chuyển nhà

你打算哪天搬进新家？ Nǐ dǎsuàn nǎ tiān bān jìn xīn jiā? — Bạn định ngày nào chuyển vào nhà mới?

我们下周一正式搬进去。 Wǒmen xià zhōuyī zhèngshì bān jìnqù. — Chúng tôi sẽ chính thức chuyển vào thứ hai tuần sau.


正式 bổ nghĩa việc chuyển vào ở, 周一 giữ âm yī ở ngày trong tuần.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-018 · v_hsk25_1600 · 全都 · PASS

Bài 48 · Kiểm đồ trước khi ra ngoài

出门前，你的证件都带齐了吗？ Chūmén qián, nǐ de zhèngjiàn dōu dài qí le ma? — Trước khi đi, bạn đã mang đủ giấy tờ chưa?

全都带齐了。 Quándōu dài qí le. — Mang đủ hết rồi.


带齐 đi cùng 全都 để nhấn mạnh không còn thiếu giấy tờ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-019 · v_hsk25_1740 · 停车 · FIXED

Bài 18 · Nhờ tài xế cho xuống xe

你想在哪儿下车？ Nǐ xiǎng zài nǎr xià chē? — Bạn muốn xuống xe ở đâu?

请在前面的路口停车。 Qǐng zài qiánmiàn de lùkǒu tíngchē. — Làm ơn dừng xe ở giao lộ phía trước.

- `new_context_vi` · Hỏi chỗ đỗ xe → Nhờ tài xế cho xuống xe
- `question_zh` · 医院门口可以把车停下来吗？ → 你想在哪儿下车？
- `question_pinyin` · Yīyuàn ménkǒu kěyǐ bǎ chē tíng xiàlai ma? → Nǐ xiǎng zài nǎr xià chē?
- `question_vi` · Có thể dừng xe trước cổng bệnh viện không? → Bạn muốn xuống xe ở đâu?
- `model_zh` · 要看标志，这里写着禁止停车。 → 请在前面的路口停车。
- `model_pinyin` · Yào kàn biāozhì, zhèlǐ xiězhe jìnzhǐ tíngchē. → Qǐng zài qiánmiàn de lùkǒu tíngchē.
- `model_vi` · Phải xem biển báo, ở đây ghi cấm đỗ xe. → Làm ơn dừng xe ở giao lộ phía trước.
- `usage_note_vi` · 停车 có thể chỉ dừng hoặc đỗ, theo biển báo/ngữ cảnh. → 停车 ở đây là dừng xe để khách xuống. Khi nói về chỗ để xe, từ này còn có nghĩa là đỗ xe.

Đổi từ biển cấm sang yêu cầu dừng xe, tránh lẫn hai ý dừng và đỗ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-020 · v_hsk25_1966 · 祝贺 · PASS

Bài 31 · Chúc bạn nhận giải

小王拿到了奖，我们应该说什么？ Xiǎo Wáng ná dào le jiǎng, wǒmen yīnggāi shuō shénme? — Tiểu Vương đã nhận giải, chúng ta nên nói gì?

可以说：“祝贺你获奖！” Kěyǐ shuō: “Zhùhè nǐ huòjiǎng!” — Có thể nói: “Chúc mừng bạn đạt giải!”


祝贺你获奖 là lời chúc trực tiếp phù hợp với thành tích cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-021 · v_hsk25_1995 · 作品 · FIXED

Bài 17 · Hỏi về tác giả truyện

这篇小说是谁写的？ Zhè piān xiǎoshuō shì shéi xiě de? — Truyện này do ai viết?

这是我姐姐的第一部作品。 Zhè shì wǒ jiějie de dì yī bù zuòpǐn. — Đây là tác phẩm đầu tay của chị tôi.

- `new_context_vi` · Hỏi tranh trong triển lãm → Hỏi về tác giả truyện
- `question_zh` · 这次展览主要展出了什么？ → 这篇小说是谁写的？
- `question_pinyin` · Zhè cì zhǎnlǎn zhǔyào zhǎnchū le shénme? → Zhè piān xiǎoshuō shì shéi xiě de?
- `question_vi` · Triển lãm lần này chủ yếu trưng bày gì? → Truyện này do ai viết?
- `model_zh` · 展出了几位年轻画家的作品。 → 这是我姐姐的第一部作品。
- `model_pinyin` · Zhǎnchū le jǐ wèi niánqīng huàjiā de zuòpǐn. → Zhè shì wǒ jiějie de dì yī bù zuòpǐn.
- `model_vi` · Trưng bày tác phẩm của vài họa sĩ trẻ. → Đây là tác phẩm đầu tay của chị tôi.

Thay bối cảnh triển lãm bằng hỏi về tác giả của truyện.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-022 · v_hsk25_1722 · 趟 · FIXED

Bài 3 · Hỏi số lần đi bưu điện

你今天去了几次邮局？ Nǐ jīntiān qù le jǐ cì yóujú? — Hôm nay bạn đi bưu điện mấy lần?

我去了一趟邮局。 Wǒ qù le yí tàng yóujú. — Tôi đi bưu điện một lần.

- `new_context_vi` · Hỏi số chuyến tàu → Hỏi số lần đi bưu điện
- `question_zh` · 晚上去那个城市还有几班车？ → 你今天去了几次邮局？
- `question_pinyin` · Wǎnshang qù nà ge chéngshì hái yǒu jǐ bān chē? → Nǐ jīntiān qù le jǐ cì yóujú?
- `question_vi` · Buổi tối còn mấy chuyến xe đến thành phố đó? → Hôm nay bạn đi bưu điện mấy lần?
- `model_zh` · 还有两趟车。 → 我去了一趟邮局。
- `model_pinyin` · Hái yǒu liǎng tàng chē. → Wǒ qù le yí tàng yóujú.
- `model_vi` · Còn hai chuyến xe. → Tôi đi bưu điện một lần.
- `usage_note_vi` · 趟 lượng từ cho chuyến đi. → 去了一趟邮局 diễn tả một chuyến đi bưu điện. 趟 đứng sau số đếm.

Tránh lặp số chuyến xe đã có, tập 趟 với số lần đi tới một nơi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-023 · v_hsk25_1445 · 困 · FIXED

Bài 72 · Buồn ngủ sau bữa trưa

你怎么一直打哈欠？ Nǐ zěnme yìzhí dǎ hāqian? — Sao bạn cứ ngáp mãi thế?

吃完午饭，我有点儿困。 Chī wán wǔfàn, wǒ yǒudiǎnr kùn. — Ăn trưa xong tôi hơi buồn ngủ.

- `new_context_vi` · Hỏi trước giờ đi ngủ → Buồn ngủ sau bữa trưa
- `model_zh` · 我有点困，想早点睡。 → 吃完午饭，我有点儿困。
- `model_pinyin` · Wǒ yǒudiǎn kùn, xiǎng zǎodiǎn shuì. → Chī wán wǔfàn, wǒ yǒudiǎnr kùn.
- `model_vi` · Tôi hơi buồn ngủ, muốn ngủ sớm. → Ăn trưa xong tôi hơi buồn ngủ.

Đổi sang cơn buồn ngủ ban ngày thay vì tiếp tục dùng ý muốn đi ngủ sớm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-024 · v_hsk25_1833 · 熊 · FIXED

Bài 57 · Hỏi quà cho em gái

你给妹妹买了什么玩具？ Nǐ gěi mèimei mǎi le shénme wánjù? — Bạn mua đồ chơi gì cho em gái?

我给她买了一只玩具熊。 Wǒ gěi tā mǎi le yì zhī wánjùxióng. — Tôi mua cho em ấy một con gấu đồ chơi.

- `new_context_vi` · Kể buổi đi sở thú → Hỏi quà cho em gái
- `question_zh` · 孩子在动物园最想看什么？ → 你给妹妹买了什么玩具？
- `question_pinyin` · Háizi zài dòngwùyuán zuì xiǎng kàn shénme? → Nǐ gěi mèimei mǎi le shénme wánjù?
- `question_vi` · Bé ở sở thú muốn xem gì nhất? → Bạn mua đồ chơi gì cho em gái?
- `model_zh` · 他最想看熊。 → 我给她买了一只玩具熊。
- `model_pinyin` · Tā zuì xiǎng kàn xióng. → Wǒ gěi tā mǎi le yì zhī wánjùxióng.
- `model_vi` · Bé muốn xem gấu nhất. → Tôi mua cho em ấy một con gấu đồ chơi.
- `usage_note_vi` · 熊 danh từ con gấu. → 玩具熊 là gấu đồ chơi. 一只 là cách đếm một con.

Đổi sở thú thành tình huống tặng đồ chơi, dùng 熊 trong tên gấu bông.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-025 · v_hsk25_1946 · 值 · FIXED

Bài 73 · Ước tính giá xe đạp cũ

这辆旧自行车大概能卖多少钱？ Zhè liàng jiù zìxíngchē dàgài néng mài duōshao qián? — Chiếc xe đạp cũ này bán được khoảng bao nhiêu tiền?

我觉得还值两百块钱。 Wǒ juéde hái zhí liǎngbǎi kuài qián. — Tôi nghĩ nó vẫn đáng giá hai trăm tệ.

- `new_context_vi` · Hỏi có đáng tiền không → Ước tính giá xe đạp cũ
- `question_zh` · 你觉得这双鞋买得划算吗？ → 这辆旧自行车大概能卖多少钱？
- `question_pinyin` · Nǐ juéde zhè shuāng xié mǎi de huásuàn ma? → Zhè liàng jiù zìxíngchē dàgài néng mài duōshao qián?
- `question_vi` · Bạn thấy mua đôi giày này có hời không? → Chiếc xe đạp cũ này bán được khoảng bao nhiêu tiền?
- `model_zh` · 我觉得值这个价钱。 → 我觉得还值两百块钱。
- `model_pinyin` · Wǒ juéde zhí zhè ge jiàqián. → Wǒ juéde hái zhí liǎngbǎi kuài qián.
- `model_vi` · Tôi thấy đáng với mức giá này. → Tôi nghĩ nó vẫn đáng giá hai trăm tệ.

Đổi ví dụ sang định giá xe cũ, giữ 值 đi trực tiếp với số tiền.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-026 · v_hsk25_1148 · 等到 · PASS

Bài 22 · Hỏi khi nào đưa hàng vào kho

这批产品现在能入库吗？ Zhè pī chǎnpǐn xiànzài néng rùkù ma? — Lô sản phẩm này giờ có thể nhập kho không?

要等到检查完成以后才能入库。 Yào děngdào jiǎnchá wánchéng yǐhòu cái néng rùkù. — Phải đợi đến khi kiểm tra xong mới nhập kho.


等到…才… diễn tả điều kiện phải hoàn tất trước khi nhập kho.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-027 · v_hsk25_1318 · 获取 · FIXED

Bài 37 · Tìm thông tin bản vẽ

新员工怎么查到最新的产品图纸？ Xīn yuángōng zěnme chádào zuìxīn de chǎnpǐn túzhǐ? — Nhân viên mới tìm bản vẽ sản phẩm mới nhất bằng cách nào?

可以从系统里获取最新的图纸。 Kěyǐ cóng xìtǒng lǐ huòqǔ zuìxīn de túzhǐ. — Có thể lấy bản vẽ mới nhất từ hệ thống.

- `question_zh` · 新员工怎样查到正确的产品图纸？ → 新员工怎么查到最新的产品图纸？
- `question_pinyin` · Xīn yuángōng zěnyàng chá dào zhèngquè de chǎnpǐn túzhǐ? → Xīn yuángōng zěnme chádào zuìxīn de chǎnpǐn túzhǐ?
- `question_vi` · Nhân viên mới tra bản vẽ sản phẩm đúng bằng cách nào? → Nhân viên mới tìm bản vẽ sản phẩm mới nhất bằng cách nào?

获取 dùng đúng với bản vẽ trên hệ thống. Hỏi bản mới nhất để tránh suy ra mới nhất chắc chắn đúng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-028 · v_hsk25_1181 · 多数 · FIXED

Bài 66 · Tổng hợp đăng ký ca làm

十个人里有八个人选早班，大家更喜欢哪个班？ Shí ge rén lǐ yǒu bā ge rén xuǎn zǎobān, dàjiā gèng xǐhuan nǎ ge bān? — Trong mười người có tám người chọn ca sáng. Mọi người thích ca nào hơn?

多数人更喜欢早班。 Duōshù rén gèng xǐhuan zǎobān. — Đa số thích ca sáng hơn.

- `new_context_vi` · Báo kết quả biểu quyết tổ → Tổng hợp đăng ký ca làm
- `question_zh` · 大家支持新的排班方案吗？ → 十个人里有八个人选早班，大家更喜欢哪个班？
- `question_pinyin` · Dàjiā zhīchí xīn de páibān fāng'àn ma? → Shí ge rén lǐ yǒu bā ge rén xuǎn zǎobān, dàjiā gèng xǐhuan nǎ ge bān?
- `question_vi` · Mọi người có ủng hộ phương án xếp ca mới không? → Trong mười người có tám người chọn ca sáng. Mọi người thích ca nào hơn?
- `model_zh` · 多数同事表示支持。 → 多数人更喜欢早班。
- `model_pinyin` · Duōshù tóngshì biǎoshì zhīchí. → Duōshù rén gèng xǐhuan zǎobān.
- `model_vi` · Đa số đồng nghiệp bày tỏ ủng hộ. → Đa số thích ca sáng hơn.

Thay ý biểu quyết đã có bằng suy luận số đông từ số liệu đăng ký ca làm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-029 · v_hsk25_1756 · 推迟 · PASS

Bài 50 · Xác nhận giờ họp thay đổi

原定上午的会议为什么还没开始？ Yuándìng shàngwǔ de huìyì wèishénme hái méi kāishǐ? — Vì sao cuộc họp dự kiến buổi sáng vẫn chưa bắt đầu?

会议推迟到下午了。 Huìyì tuīchí dào xiàwǔ le. — Cuộc họp dời tới buổi chiều rồi.


推迟到下午 xác định đúng hướng lùi lịch họp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-030 · v_hsk25_1343 · 加油站 · PASS

Bài 50 · Chuẩn bị nhiên liệu đi công tác

车快没油了，我们去哪儿加油？ Chē kuài méi yóu le, wǒmen qù nǎr jiāyóu? — Xe sắp hết xăng, chúng ta đổ xăng ở đâu?

前面有一家加油站。 Qiánmiàn yǒu yì jiā jiāyóuzhàn. — Phía trước có một trạm xăng.


加油站 trả lời địa điểm cần đến khi sắp hết xăng, khác mục đích nghỉ chân.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-031 · v_hsk25_1165 · 东部 · FIXED

Bài 50 · Hỏi vị trí nhà máy mới

这家公司的新工厂在哪个地区？ Zhè jiā gōngsī de xīn gōngchǎng zài nǎ ge dìqū? — Nhà máy mới của công ty này ở khu vực nào?

在我们省的东部。 Zài wǒmen shěng de dōngbù. — Ở phía đông tỉnh chúng tôi.

- `new_context_vi` · Hỏi nơi chi nhánh giả định → Hỏi vị trí nhà máy mới
- `model_zh` · 在中国东部的一座城市。 → 在我们省的东部。
- `model_pinyin` · Zài Zhōngguó dōngbù de yí zuò chéngshì. → Zài wǒmen shěng de dōngbù.
- `model_vi` · Ở một thành phố thuộc miền đông Trung Quốc. → Ở phía đông tỉnh chúng tôi.

Sửa chi nhánh thành nhà máy, chuyển địa bàn từ câu nguồn sang một vùng trong tỉnh.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-032 · v_hsk25_1336 · 加快 · FIXED

Bài 34 · Báo kế hoạch tiến độ

客户催我们交货，接下来怎么安排？ Kèhù cuī wǒmen jiāohuò, jiēxiàlai zěnme ānpái? — Khách đang giục giao hàng, tiếp theo chúng ta sắp xếp thế nào?

在保证质量的前提下加快进度。 Zài bǎozhèng zhìliàng de qiántí xià jiākuài jìndù. — Đẩy nhanh tiến độ với điều kiện bảo đảm chất lượng.

- `question_zh` · 客户催这批订单，接下来怎么安排？ → 客户催我们交货，接下来怎么安排？
- `question_pinyin` · Kèhù cuī zhè pī dìngdān, jiēxiàlai zěnme ānpái? → Kèhù cuī wǒmen jiāohuò, jiēxiàlai zěnme ānpái?
- `question_vi` · Khách thúc lô đơn này, tiếp theo sắp xếp thế nào? → Khách đang giục giao hàng, tiếp theo chúng ta sắp xếp thế nào?

Diễn đạt rõ việc khách thúc giao hàng, giữ điều kiện bảo đảm chất lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-033 · v_hsk25_1088 · 出差 · PASS

Bài 50 · Hỏi lịch công tác

你下周还在办公室吗？ Nǐ xià zhōu hái zài bàngōngshì ma? — Tuần sau bạn còn ở văn phòng không?

不在，我要去河内出差。 Bú zài, wǒ yào qù Hénèi chūchāi. — Không, tôi phải đi công tác Hà Nội.


不在 phủ định có mặt tại văn phòng. Hénèi là địa điểm chuyến công tác, 差 đọc chāi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-034 · v_hsk25_1513 · 末 · FIXED

Bài 75 · Hỏi hạn nộp báo cáo

这份报告什么时候交？ Zhè fèn bàogào shénme shíhou jiāo? — Khi nào nộp báo cáo này?

我们打算在月末交。 Wǒmen dǎsuàn zài yuèmò jiāo. — Chúng tôi định nộp vào cuối tháng.

- `new_context_vi` · Hỏi lịch kiểm kê → Hỏi hạn nộp báo cáo
- `question_zh` · 我们这个月哪天统计库存？ → 这份报告什么时候交？
- `question_pinyin` · Wǒmen zhè ge yuè nǎ tiān tǒngjì kùcún? → Zhè fèn bàogào shénme shíhou jiāo?
- `question_vi` · Tháng này chúng ta thống kê tồn kho ngày nào? → Khi nào nộp báo cáo này?
- `model_zh` · 这个月末统计库存。 → 我们打算在月末交。
- `model_pinyin` · Zhè ge yuè mò tǒngjì kùcún. → Wǒmen dǎsuàn zài yuèmò jiāo.
- `model_vi` · Thống kê tồn kho cuối tháng này. → Chúng tôi định nộp vào cuối tháng.

Thay kiểm kê cuối tháng bằng nộp báo cáo, tránh câu hỏi ngày cụ thể chỉ nhận đáp án khoảng thời gian.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-035 · v_hsk25_1637 · 少数 · FIXED

Bài 66 · Hỏi số sản phẩm cần làm lại

这批产品需要返工的多吗？ Zhè pī chǎnpǐn xūyào fǎngōng de duō ma? — Lô này có nhiều sản phẩm phải làm lại không?

不多，只有少数产品需要返工。 Bù duō, zhǐ yǒu shǎoshù chǎnpǐn xūyào fǎngōng. — Không nhiều, chỉ một số ít sản phẩm cần làm lại.

- `question_zh` · 这批产品有很多不合格的吗？ → 这批产品需要返工的多吗？
- `question_pinyin` · Zhè pī chǎnpǐn yǒu hěn duō bù hégé de ma? → Zhè pī chǎnpǐn xūyào fǎngōng de duō ma?
- `question_vi` · Lô sản phẩm này có nhiều cái không đạt không? → Lô này có nhiều sản phẩm phải làm lại không?
- `model_zh` · 没有，只有少数产品需要返工。 → 不多，只有少数产品需要返工。
- `model_pinyin` · Méiyǒu, zhǐ yǒu shǎoshù chǎnpǐn xūyào fǎngōng. → Bù duō, zhǐ yǒu shǎoshù chǎnpǐn xūyào fǎngōng.
- `model_vi` · Không, chỉ một số ít sản phẩm cần làm lại. → Không nhiều, chỉ một số ít sản phẩm cần làm lại.
- `new_context_vi` · Hỏi số lỗi khi kiểm tra → Hỏi số sản phẩm cần làm lại

Không đánh đồng sản phẩm không đạt với sản phẩm cần làm lại. Hỏi và đáp cùng tiêu chí.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-036 · v_hsk25_1010 · 办公 · FIXED

Bài 22 · Hỏi nơi làm việc tạm

你们的房间正在装修，今天在哪儿工作？ Nǐmen de fángjiān zhèngzài zhuāngxiū, jīntiān zài nǎr gōngzuò? — Phòng của các bạn đang sửa sang, hôm nay các bạn làm việc ở đâu?

我们暂时在会议室办公。 Wǒmen zànshí zài huìyìshì bàngōng. — Tạm thời chúng tôi làm việc ở phòng họp.

- `question_zh` · 今天办公室在维修，你们在哪儿工作？ → 你们的房间正在装修，今天在哪儿工作？
- `question_pinyin` · Jīntiān bàngōngshì zài wéixiū, nǐmen zài nǎr gōngzuò? → Nǐmen de fángjiān zhèngzài zhuāngxiū, jīntiān zài nǎr gōngzuò?
- `question_vi` · Hôm nay văn phòng đang sửa, các bạn làm việc ở đâu? → Phòng của các bạn đang sửa sang, hôm nay các bạn làm việc ở đâu?

Đổi 办公室 trong câu hỏi để người học tự nhớ 办公 và phân biệt nơi chốn với hành động.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-037 · v_hsk25_1659 · 时间表 · PASS

Bài 41 · Xác nhận lịch kiểm tra

下午的检查几点开始？ Xiàwǔ de jiǎnchá jǐ diǎn kāishǐ? — Buổi kiểm tra chiều bắt đầu mấy giờ?

时间表上写的是两点。 Shíjiānbiǎo shang xiě de shì liǎng diǎn. — Thời gian biểu ghi là hai giờ.


时间表上写的是两点 dẫn giờ có trong lịch để trả lời câu hỏi về buổi chiều.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-038 · v_hsk25_1376 · 教学 · PASS

Bài 40 · Hỏi phương pháp đào tạo

新员工培训时为什么要结合实际操作？ Xīn yuángōng péixùn shí wèishénme yào jiéhé shíjì cāozuò? — Vì sao đào tạo nhân viên mới cần kết hợp thao tác thực tế?

这种教学方法能让大家更容易理解。 Zhè zhǒng jiàoxué fāngfǎ néng ràng dàjiā gèng róngyì lǐjiě. — Phương pháp dạy này giúp mọi người dễ hiểu hơn.


教学方法 nêu tác dụng của dạy kết hợp thực hành, tránh nhầm với người dạy.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-039 · v_hsk25_1119 · 打印 · FIXED

Bài 22 · Nhờ in báo cáo trước cuộc họp

开会前能帮我准备五份纸质报告吗？ Kāihuì qián néng bāng wǒ zhǔnbèi wǔ fèn zhǐzhì bàogào ma? — Trước cuộc họp có thể chuẩn bị giúp tôi năm bản báo cáo giấy không?

可以，我现在就打印。 Kěyǐ, wǒ xiànzài jiù dǎyìn. — Được, tôi in ngay bây giờ.

- `new_context_vi` · Nhờ in biểu mẫu → Nhờ in báo cáo trước cuộc họp

Người học nhờ in báo cáo, không phải biểu mẫu. Đồng bộ tên tình huống.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-040 · v_hsk25_1867 · 以内 · FIXED

Bài 41 · Hỏi giới hạn độ dài báo cáo

这份报告最多能写几页？ Zhè fèn bàogào zuìduō néng xiě jǐ yè? — Báo cáo này được viết tối đa mấy trang?

请控制在三页以内。 Qǐng kòngzhì zài sān yè yǐnèi. — Xin giới hạn trong ba trang.

- `new_context_vi` · Hỏi thời gian nộp biểu mẫu → Hỏi giới hạn độ dài báo cáo
- `question_zh` · 这张表最迟什么时候交给负责人？ → 这份报告最多能写几页？
- `question_pinyin` · Zhè zhāng biǎo zuì chí shénme shíhou jiāo gěi fùzérén? → Zhè fèn bàogào zuìduō néng xiě jǐ yè?
- `question_vi` · Biểu này muộn nhất lúc nào nộp cho người phụ trách? → Báo cáo này được viết tối đa mấy trang?
- `model_zh` · 请在一个小时以内交上来。 → 请控制在三页以内。
- `model_pinyin` · Qǐng zài yí ge xiǎoshí yǐnèi jiāo shànglai. → Qǐng kòngzhì zài sān yè yǐnèi.
- `model_vi` · Xin nộp trong vòng một giờ. → Xin giới hạn trong ba trang.

Đổi từ thời gian hoàn thành trong một giờ sang giới hạn độ dài báo cáo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-041 · v_hsk25_1757 · 推出 · FIXED

Bài 69 · Hỏi tính năng mới

这个学习软件最近有什么新功能？ Zhè ge xuéxí ruǎnjiàn zuìjìn yǒu shénme xīn gōngnéng? — Phần mềm học này gần đây có chức năng mới nào?

它推出了一个口语练习功能。 Tā tuīchū le yí ge kǒuyǔ liànxí gōngnéng. — Phần mềm vừa ra mắt tính năng luyện nói.

- `model_vi` · Nó đã ra mắt một chức năng luyện khẩu ngữ. → Phần mềm vừa ra mắt tính năng luyện nói.

推出 với tính năng mới đúng ngữ cảnh. Dịch khẩu ngữ là luyện nói cho tự nhiên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-042 · v_hsk25_1635 · 少见 · FIXED

Bài 71 · Gặp chữ khó trong bài đọc

你为什么要查这个字？ Nǐ wèishénme yào chá zhè ge zì? — Sao bạn lại tra chữ này?

因为这个字很少见，我不知道怎么读。 Yīnwèi zhè ge zì hěn shǎojiàn, wǒ bù zhīdào zěnme dú. — Vì chữ này hiếm gặp, tôi không biết đọc thế nào.

- `new_context_vi` · Hỏi hiện vật hiếm → Gặp chữ khó trong bài đọc
- `question_zh` · 为什么这件展品这么特别？ → 你为什么要查这个字？
- `question_pinyin` · Wèishénme zhè jiàn zhǎnpǐn zhème tèbié? → Nǐ wèishénme yào chá zhè ge zì?
- `question_vi` · Vì sao hiện vật này đặc biệt như vậy? → Sao bạn lại tra chữ này?
- `model_zh` · 因为这样的东西现在很少见。 → 因为这个字很少见，我不知道怎么读。
- `model_pinyin` · Yīnwèi zhèyàng de dōngxi xiànzài hěn shǎojiàn. → Yīnwèi zhè ge zì hěn shǎojiàn, wǒ bù zhīdào zěnme dú.
- `model_vi` · Vì những đồ như vậy bây giờ rất hiếm thấy. → Vì chữ này hiếm gặp, tôi không biết đọc thế nào.

Tách khỏi ví dụ hiện vật trong bảo tàng bằng tình huống gặp chữ ít dùng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-043 · v_hsk25_1624 · 入学 · FIXED

Bài 51 · Chuẩn bị hồ sơ cho sinh viên mới

新生什么时候要交照片？ Xīnshēng shénme shíhou yào jiāo zhàopiàn? — Khi nào sinh viên mới phải nộp ảnh?

入学前就要交。 Rùxué qián jiù yào jiāo. — Phải nộp trước khi nhập học.

- `new_context_vi` · Hỏi lịch nhập học → Chuẩn bị hồ sơ cho sinh viên mới
- `question_zh` · 新学期你们什么时候开始上课？ → 新生什么时候要交照片？
- `question_pinyin` · Xīn xuéqī nǐmen shénme shíhou kāishǐ shàngkè? → Xīnshēng shénme shíhou yào jiāo zhàopiàn?
- `question_vi` · Học kỳ mới khi nào các bạn bắt đầu lên lớp? → Khi nào sinh viên mới phải nộp ảnh?
- `model_zh` · 九月入学以后就开始上课。 → 入学前就要交。
- `model_pinyin` · Jiǔ yuè rùxué yǐhòu jiù kāishǐ shàngkè. → Rùxué qián jiù yào jiāo.
- `model_vi` · Sau khi nhập học tháng chín thì bắt đầu lên lớp. → Phải nộp trước khi nhập học.

Thay tháng chín đã có bằng phản xạ về thủ tục trước ngày nhập học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-044 · v_hsk25_1030 · 毕业生 · FIXED

Bài 14 · Hỏi đối tượng tuyển dụng

这个岗位欢迎没有工作经验的人吗？ Zhè ge gǎngwèi huānyíng méiyǒu gōngzuò jīngyàn de rén ma? — Vị trí này có chào đón người chưa có kinh nghiệm làm việc không?

欢迎，特别欢迎今年的毕业生。 Huānyíng, tèbié huānyíng jīnnián de bìyèshēng. — Có, đặc biệt hoan nghênh những người tốt nghiệp năm nay.

- `model_zh` · 欢迎，尤其欢迎应届毕业生。 → 欢迎，特别欢迎今年的毕业生。
- `model_pinyin` · Huānyíng, yóuqí huānyíng yìngjiè bìyèshēng. → Huānyíng, tèbié huānyíng jīnnián de bìyèshēng.
- `model_vi` · Có, đặc biệt chào đón người mới tốt nghiệp. → Có, đặc biệt hoan nghênh những người tốt nghiệp năm nay.
- `usage_note_vi` · 应届毕业生 người mới tốt nghiệp trong kỳ/năm hiện tại. → 毕业生 chỉ người đã tốt nghiệp. 今年的毕业生 là những người tốt nghiệp năm nay.

Đổi sang cách diễn đạt đơn giản để nêu rõ đối tượng tốt nghiệp năm nay.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-045 · v_hsk25_1847 · 研究生 · FIXED

Bài 14 · Hỏi đối tượng được đặt phòng tự học

哪些学生可以预约这间自习室？ Nǎxiē xuéshēng kěyǐ yùyuē zhè jiān zìxíshì? — Những sinh viên nào có thể đặt trước phòng tự học này?

这间自习室只对研究生开放。 Zhè jiān zìxíshì zhǐ duì yánjiūshēng kāifàng. — Phòng tự học này chỉ dành cho học viên sau đại học.

- `new_context_vi` · Hỏi nhóm sinh viên chia sẻ → Hỏi đối tượng được đặt phòng tự học
- `question_zh` · 这次学习经验交流会请了哪些学生？ → 哪些学生可以预约这间自习室？
- `question_pinyin` · Zhè cì xuéxí jīngyàn jiāoliúhuì qǐng le nǎxiē xuéshēng? → Nǎxiē xuéshēng kěyǐ yùyuē zhè jiān zìxíshì?
- `question_vi` · Buổi giao lưu kinh nghiệm học lần này mời những sinh viên nào? → Những sinh viên nào có thể đặt trước phòng tự học này?
- `model_zh` · 请了几位研究生。 → 这间自习室只对研究生开放。
- `model_pinyin` · Qǐng le jǐ wèi yánjiūshēng. → Zhè jiān zìxíshì zhǐ duì yánjiūshēng kāifàng.
- `model_vi` · Mời vài học viên sau đại học. → Phòng tự học này chỉ dành cho học viên sau đại học.

Đổi từ chia sẻ kinh nghiệm học sang điều kiện đăng ký phòng tự học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-046 · v_hsk25_1662 · 食堂 · FIXED

Bài 52 · Hỏi đường trong trường

学生宿舍在哪儿？ Xuéshēng sùshè zài nǎr? — Ký túc xá sinh viên ở đâu?

就在学校食堂旁边。 Jiù zài xuéxiào shítáng pángbiān. — Ngay cạnh nhà ăn của trường.

- `new_context_vi` · Hỏi chỗ ăn trưa trường → Hỏi đường trong trường
- `question_zh` · 下课以后我们去哪儿吃午饭？ → 学生宿舍在哪儿？
- `question_pinyin` · Xiàkè yǐhòu wǒmen qù nǎr chī wǔfàn? → Xuéshēng sùshè zài nǎr?
- `question_vi` · Tan học chúng ta đi đâu ăn trưa? → Ký túc xá sinh viên ở đâu?
- `model_zh` · 去学校食堂吧。 → 就在学校食堂旁边。
- `model_pinyin` · Qù xuéxiào shítáng ba. → Jiù zài xuéxiào shítáng pángbiān.
- `model_vi` · Đến căng-tin của trường nhé. → Ngay cạnh nhà ăn của trường.

Dùng nhà ăn làm mốc chỉ đường thay vì lặp bữa trưa của bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-047 · v_hsk25_1702 · 硕士 · PASS

Bài 14 · Hỏi bậc học

你本科毕业后还想继续学习吗？ Nǐ běnkē bìyè hòu hái xiǎng jìxù xuéxí ma? — Sau khi tốt nghiệp đại học bạn còn muốn học tiếp không?

想，我打算读硕士。 Xiǎng, wǒ dǎsuàn dú shuòshì. — Có, tôi định học thạc sĩ.


打算读硕士 nói ý định học cao hơn sau đại học, không suy ra đã có bằng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-048 · v_hsk25_1378 · 叫作 · FIXED

Bài 74 · Gọi tên hoạt động chuyển ngữ

把中文的意思用另一种语言表达出来，这叫什么？ Bǎ Zhōngwén de yìsi yòng lìng yì zhǒng yǔyán biǎodá chūlai, zhè jiào shénme? — Diễn đạt một nội dung tiếng Trung bằng ngôn ngữ khác thì gọi là gì?

这种活动叫作翻译。 Zhè zhǒng huódòng jiàozuò fānyì. — Hoạt động này gọi là dịch.

- `question_vi` · Diễn đạt ý của tiếng Trung bằng một ngôn ngữ khác thì gọi là gì? → Diễn đạt một nội dung tiếng Trung bằng ngôn ngữ khác thì gọi là gì?
- `new_context_vi` · Hỏi tên phương pháp → Gọi tên hoạt động chuyển ngữ

Đặt tên hoạt động rõ hơn trong tiếng Việt và tránh dịch sát chữ 中文的意思.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-049 · v_hsk25_1898 · 语法 · FIXED

Bài 7 · Phân loại lỗi trong bài viết

句子里的词都写对了，可是顺序错了，这是什么问题？ Jùzi lǐ de cí dōu xiě duì le, kěshì shùnxù cuò le, zhè shì shénme wèntí? — Các từ trong câu đều viết đúng nhưng thứ tự lại sai. Đây là lỗi gì?

这是语法问题。 Zhè shì yǔfǎ wèntí. — Đây là lỗi ngữ pháp.

- `new_context_vi` · Hỏi phần tiếng Trung còn yếu → Phân loại lỗi trong bài viết
- `question_zh` · 你现在学习汉语最大的困难是什么？ → 句子里的词都写对了，可是顺序错了，这是什么问题？
- `question_pinyin` · Nǐ xiànzài xuéxí Hànyǔ zuì dà de kùnnan shì shénme? → Jùzi lǐ de cí dōu xiě duì le, kěshì shùnxù cuò le, zhè shì shénme wèntí?
- `question_vi` · Khó khăn lớn nhất của bạn khi học tiếng Trung hiện nay là gì? → Các từ trong câu đều viết đúng nhưng thứ tự lại sai. Đây là lỗi gì?
- `model_zh` · 我对语法还不太熟悉。 → 这是语法问题。
- `model_pinyin` · Wǒ duì yǔfǎ hái bú tài shúxī. → Zhè shì yǔfǎ wèntí.
- `model_vi` · Tôi vẫn chưa thật quen với ngữ pháp. → Đây là lỗi ngữ pháp.

Thay kể khó khăn ngữ pháp đã có bằng yêu cầu nhận diện lỗi trật tự từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B07-050 · v_hsk25_1998 · 作文 · PASS

Bài 20 · Hỏi bài viết được giao

老师今天布置了什么写作任务？ Lǎoshī jīntiān bùzhì le shénme xiězuò rènwu? — Hôm nay giáo viên giao nhiệm vụ viết gì?

让我们写一篇作文。 Ràng wǒmen xiě yì piān zuòwén. — Yêu cầu chúng tôi viết một bài văn.


一篇作文 có lượng từ phù hợp, nhiệm vụ được giao khác mô tả năng lực tự viết.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 08 · 50 mục

### D02-B08-001 · v_hsk25_1221 · 干杯 · PASS

Bài 31 · Mừng bạn bắt đầu công việc mới

小李找到工作了，我们怎么庆祝？ Xiǎo Lǐ zhǎodào gōngzuò le, wǒmen zěnme qìngzhù? — Tiểu Lý tìm được việc rồi, chúng ta mừng thế nào?

大家一起干杯吧！ Dàjiā yìqǐ gānbēi ba! — Mọi người cùng nâng ly nhé!


干杯 đọc gānbēi, phù hợp lời mời nâng ly khi bạn tìm được việc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-002 · v_hsk25_1870 · 艺术 · FIXED

Bài 17 · Hỏi lý do thường đến bảo tàng mỹ thuật

你为什么常去美术馆？ Nǐ wèishénme cháng qù měishùguǎn? — Vì sao bạn thường đến bảo tàng mỹ thuật?

因为我喜欢艺术。 Yīnwèi wǒ xǐhuan yìshù. — Vì tôi yêu thích nghệ thuật.

- `new_context_vi` · Hỏi môn nghệ thuật yêu thích → Hỏi lý do thường đến bảo tàng mỹ thuật

Câu hỏi tìm lý do đến bảo tàng, không hỏi môn nào. Sửa tiêu đề.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-003 · v_hsk25_1085 · 迟 · FIXED

Bài 49 · Hỏi lý do đến muộn

你怎么没按约定时间到？ Nǐ zěnme méi àn yuēdìng shíjiān dào? — Sao bạn không đến đúng giờ đã hẹn?

我出门太迟了。 Wǒ chūmén tài chí le. — Tôi ra khỏi nhà quá muộn.

- `new_context_vi` · Hỏi lý do lỡ buổi hẹn → Hỏi lý do đến muộn

Đến muộn chưa chắc đã lỡ cả buổi hẹn. Giữ nghĩa 迟.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-004 · v_hsk25_1808 · 响 · FIXED

Bài 72 · Nghe tiếng chuông báo thức

你刚才听到什么声音了？ Nǐ gāngcái tīngdào shénme shēngyīn le? — Bạn vừa nghe thấy tiếng gì?

好像是闹钟响了。 Hǎoxiàng shì nàozhōng xiǎng le. — Hình như đồng hồ báo thức vừa reo.

- `new_context_vi` · Nghe tiếng chuông cửa → Nghe tiếng chuông báo thức
- `model_zh` · 好像门铃响了。 → 好像是闹钟响了。
- `model_pinyin` · Hǎoxiàng ménlíng xiǎng le. → Hǎoxiàng shì nàozhōng xiǎng le.
- `model_vi` · Hình như chuông cửa reo rồi. → Hình như đồng hồ báo thức vừa reo.
- `usage_note_vi` · 响 là phát ra âm thanh, 门铃响 reo chuông. → 闹钟响了 nghĩa là đồng hồ báo thức đã reo. 响 diễn tả phát ra âm thanh.

Thay chuông cửa của bài gốc bằng đồng hồ báo thức.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-005 · v_hsk25_1650 · 省 · PASS

Bài 47 · Tính tiền mua theo nhóm

我们一起买这几样东西有什么好处？ Wǒmen yìqǐ mǎi zhè jǐ yàng dōngxi yǒu shénme hǎochù? — Chúng ta cùng mua mấy món này có lợi gì?

可以省一点儿运费。 Kěyǐ shěng yìdiǎnr yùnfèi. — Có thể tiết kiệm một chút phí vận chuyển.


省运费 nêu lợi ích cụ thể khi mua chung, 一点儿 giữ biến điệu và âm cuốn lưỡi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-006 · v_hsk25_1026 · 笨 · FIXED

Bài 46 · Động viên bạn thao tác sai

我又记错了密码，你会不会笑我？ Wǒ yòu jì cuò le mìmǎ, nǐ huì bu huì xiào wǒ? — Tôi lại nhớ sai mật khẩu, bạn có cười tôi không?

不会，这不说明你笨。 Bú huì, zhè bù shuōmíng nǐ bèn. — Không, điều đó không có nghĩa bạn ngốc.

- `question_pinyin` · Wǒ yòu jì cuò le mìmǎ, nǐ huì bú huì xiào wǒ? → Wǒ yòu jì cuò le mìmǎ, nǐ huì bu huì xiào wǒ?

Trong 会不会 nối liền, 不 thường đọc nhẹ. Giữ bú huì khi phủ định trực tiếp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-007 · v_hsk25_1243 · 歌手 · PASS

Bài 17 · Hỏi người biểu diễn

刚才是谁唱的那首歌？ Gāngcái shì shéi chàng de nà shǒu gē? — Ai vừa hát bài đó vậy?

是一位越南歌手。 Shì yí wèi Yuènán gēshǒu. — Là một ca sĩ Việt Nam.


一位越南歌手 nêu nghề nghiệp và quốc tịch người hát, dùng lượng từ lịch sự.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-008 · v_hsk25_1064 · 餐厅 · FIXED

Bài 31 · Hỏi vị trí phòng ăn

你家平时在哪儿吃饭？ Nǐ jiā píngshí zài nǎr chīfàn? — Gia đình bạn thường ăn ở đâu?

在厨房旁边的餐厅里。 Zài chúfáng pángbiān de cāntīng lǐ. — Trong phòng ăn cạnh bếp.

- `new_context_vi` · Hẹn ăn tối → Hỏi vị trí phòng ăn
- `question_zh` · 今天下班后我们去哪儿吃饭？ → 你家平时在哪儿吃饭？
- `question_pinyin` · Jīntiān xiàbān hòu wǒmen qù nǎr chīfàn? → Nǐ jiā píngshí zài nǎr chīfàn?
- `question_vi` · Tan làm hôm nay chúng ta ăn ở đâu? → Gia đình bạn thường ăn ở đâu?
- `model_zh` · 去楼下那家餐厅吧。 → 在厨房旁边的餐厅里。
- `model_pinyin` · Qù lóuxià nà jiā cāntīng ba. → Zài chúfáng pángbiān de cāntīng lǐ.
- `model_vi` · Đến nhà hàng dưới tầng nhé. → Trong phòng ăn cạnh bếp.
- `usage_note_vi` · 餐厅 là nhà hàng/phòng ăn; 一家餐厅. → 餐厅 trong nhà là phòng ăn. Từ này cũng có nghĩa là nhà hàng.

Chuyển từ ăn tối ở nhà hàng sang tìm phòng ăn trong nhà.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-009 · v_hsk25_1027 · 鼻子 · FIXED

Bài 42 · Nhận xét nét giống nhau trong gia đình

孩子长得像谁？ Háizi zhǎng de xiàng shéi? — Đứa bé trông giống ai?

眼睛像妈妈，鼻子像爸爸。 Yǎnjing xiàng māma, bízi xiàng bàba. — Mắt giống mẹ, mũi giống bố.

- `new_context_vi` · Mô tả một triệu chứng → Nhận xét nét giống nhau trong gia đình
- `question_zh` · 你最近感冒有什么症状？ → 孩子长得像谁？
- `question_pinyin` · Nǐ zuìjìn gǎnmào yǒu shénme zhèngzhuàng? → Háizi zhǎng de xiàng shéi?
- `question_vi` · Gần đây bạn bị cảm có triệu chứng gì? → Đứa bé trông giống ai?
- `model_zh` · 鼻子不通，晚上睡不好。 → 眼睛像妈妈，鼻子像爸爸。
- `model_pinyin` · Bízi bù tōng, wǎnshang shuì bù hǎo. → Yǎnjing xiàng māma, bízi xiàng bàba.
- `model_vi` · Mũi bị nghẹt, tối ngủ không ngon. → Mắt giống mẹ, mũi giống bố.
- `usage_note_vi` · 鼻子不通 mũi nghẹt; không tự chẩn đoán. → 鼻子 là mũi. 子 đọc nhẹ. 像 dùng để nói giống ai.

Chuyển từ nghẹt mũi ban đêm sang tả ngoại hình, tránh lặp nội dung gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-010 · v_hsk25_1096 · 窗户 · PASS

Bài 33 · Hỏi nguồn gió trong phòng

房间里怎么这么冷？ Fángjiān lǐ zěnme zhème lěng? — Sao trong phòng lạnh thế?

窗户还没关。 Chuānghu hái méi guān. — Cửa sổ vẫn chưa đóng.


还没关 giải thích nguồn lạnh trong phòng, không lặp ý cửa hỏng. 户 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-011 · v_hsk25_1300 · 护士 · PASS

Bài 42 · Hỏi người hỗ trợ khám

到了医院，谁先帮你量体温？ Dào le yīyuàn, shéi xiān bāng nǐ liáng tǐwēn? — Đến bệnh viện, ai đo thân nhiệt cho bạn trước?

是一位护士。 Shì yí wèi hùshi. — Là một y tá.


护士 chỉ người đo thân nhiệt. 量 là động từ, đọc liáng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-012 · v_hsk25_1297 · 后悔 · FIXED

Bài 24 · Tiếc vì chần chừ mua vé

现在票都卖完了，你有什么感受？ Xiànzài piào dōu màiwán le, nǐ yǒu shénme gǎnshòu? — Giờ vé bán hết rồi, bạn thấy thế nào?

我很后悔没早点儿买票。 Wǒ hěn hòuhuǐ méi zǎodiǎnr mǎi piào. — Tôi rất tiếc vì đã không mua vé sớm hơn.

- `new_context_vi` · Hỏi cảm xúc về sơ suất → Tiếc vì chần chừ mua vé
- `question_zh` · 你昨天那么说，现在感觉怎么样？ → 现在票都卖完了，你有什么感受？
- `question_pinyin` · Nǐ zuótiān nàme shuō, xiànzài gǎnjué zěnmeyàng? → Xiànzài piào dōu màiwán le, nǐ yǒu shénme gǎnshòu?
- `question_vi` · Hôm qua bạn nói như vậy, giờ cảm thấy thế nào? → Giờ vé bán hết rồi, bạn thấy thế nào?
- `model_zh` · 我很后悔，想向他道歉。 → 我很后悔没早点儿买票。
- `model_pinyin` · Wǒ hěn hòuhuǐ, xiǎng xiàng tā dàoqiàn. → Wǒ hěn hòuhuǐ méi zǎodiǎnr mǎi piào.
- `model_vi` · Tôi rất hối hận, muốn xin lỗi anh ấy. → Tôi rất tiếc vì đã không mua vé sớm hơn.
- `usage_note_vi` · 后悔 là hối hận về việc đã làm. → 后悔没… dùng khi nuối tiếc vì đã không làm điều gì.

Chuyển từ hối hận vì lời nói sang tiếc vì không mua vé sớm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-013 · v_hsk25_1390 · 仅仅 · FIXED

Bài 73 · Kể một chuyến đi ngắn

你在上海待了很久吗？ Nǐ zài Shànghǎi dāi le hěn jiǔ ma? — Bạn ở Thượng Hải lâu lắm à?

没有，我仅仅待了两天。 Méiyǒu, wǒ jǐnjǐn dāi le liǎng tiān. — Không, tôi chỉ ở đó hai ngày.

- `new_context_vi` · Giải thích nhu cầu mua thiết bị → Kể một chuyến đi ngắn
- `question_zh` · 你需要买这么贵的电脑吗？ → 你在上海待了很久吗？
- `question_pinyin` · Nǐ xūyào mǎi zhème guì de diànnǎo ma? → Nǐ zài Shànghǎi dāi le hěn jiǔ ma?
- `question_vi` · Bạn cần mua máy tính đắt như vậy không? → Bạn ở Thượng Hải lâu lắm à?
- `model_zh` · 不需要，我仅仅用它来写文件。 → 没有，我仅仅待了两天。
- `model_pinyin` · Bù xūyào, wǒ jǐnjǐn yòng tā lái xiě wénjiàn. → Méiyǒu, wǒ jǐnjǐn dāi le liǎng tiān.
- `model_vi` · Không cần, tôi chỉ dùng nó để viết tài liệu. → Không, tôi chỉ ở đó hai ngày.

Chuyển sang giới hạn thời lượng, tránh lặp nhu cầu mua máy tính.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-014 · v_hsk25_1728 · 提到 · PASS

Bài 60 · Nhắc nội dung cuộc trò chuyện

刚才老师说了什么重要的事？ Gāngcái lǎoshī shuō le shénme zhòngyào de shì? — Vừa rồi giáo viên nói chuyện gì quan trọng?

他提到了下周的考试。 Tā tídào le xià zhōu de kǎoshì. — Thầy nhắc đến kỳ thi tuần sau.


提到了下周的考试 nêu chủ đề thầy vừa nhắc đến, không hàm ý đã giải thích chi tiết.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-015 · v_hsk25_1184 · 儿童 · FIXED

Bài 25 · Giới thiệu giá vé giả định

大人买票要二十块，小朋友只要十块，怎么介绍这个优惠？ Dàren mǎi piào yào èrshí kuài, xiǎopéngyou zhǐ yào shí kuài, zěnme jièshào zhè ge yōuhuì? — Vé người lớn hai mươi tệ, trẻ em chỉ mười tệ. Giới thiệu ưu đãi này thế nào?

儿童票半价。 Értóngpiào bànjià. — Vé trẻ em được giảm một nửa.

- `question_zh` · 按这张票价表，小朋友要买全票吗？ → 大人买票要二十块，小朋友只要十块，怎么介绍这个优惠？
- `question_pinyin` · Àn zhè zhāng piàojiàbiǎo, xiǎopéngyou yào mǎi quánpiào ma? → Dàren mǎi piào yào èrshí kuài, xiǎopéngyou zhǐ yào shí kuài, zěnme jièshào zhè ge yōuhuì?
- `question_vi` · Theo bảng giá vé này, trẻ em phải mua vé toàn giá sao? → Vé người lớn hai mươi tệ, trẻ em chỉ mười tệ. Giới thiệu ưu đãi này thế nào?
- `model_zh` · 不用，表上说儿童票半价。 → 儿童票半价。
- `model_pinyin` · Bú yòng, biǎo shang shuō értóng piào bànjià. → Értóngpiào bànjià.
- `model_vi` · Không cần, bảng ghi vé trẻ em nửa giá. → Vé trẻ em được giảm một nửa.
- `new_context_vi` · Hỏi quy định vé công viên → Giới thiệu giá vé giả định

Thêm giá giả định để suy ra nửa giá ngay từ câu hỏi, không dựa vào bảng không hiển thị. Đối chiếu mục từ 大人 trong catalog và CVDICT. Khi so sánh vé người lớn với trẻ em, dùng dạng khẩu ngữ dàren với âm 人 nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-016 · v_hsk25_1986 · 租 · FIXED

Bài 45 · Đề xuất cách đi chơi trong công viên

公园这么大，我们怎么逛？ Gōngyuán zhème dà, wǒmen zěnme guàng? — Công viên rộng thế này, chúng ta đi tham quan bằng cách nào?

我们租两辆自行车吧。 Wǒmen zū liǎng liàng zìxíngchē ba. — Chúng ta thuê hai chiếc xe đạp nhé.

- `new_context_vi` · Tìm chỗ ở gần công ty → Đề xuất cách đi chơi trong công viên
- `question_zh` · 你为什么想搬到公司附近？ → 公园这么大，我们怎么逛？
- `question_pinyin` · Nǐ wèishénme xiǎng bān dào gōngsī fùjìn? → Gōngyuán zhème dà, wǒmen zěnme guàng?
- `question_vi` · Vì sao bạn muốn chuyển đến gần công ty? → Công viên rộng thế này, chúng ta đi tham quan bằng cách nào?
- `model_zh` · 我想在附近租一间房，方便上班。 → 我们租两辆自行车吧。
- `model_pinyin` · Wǒ xiǎng zài fùjìn zū yì jiān fáng, fāngbiàn shàngbān. → Wǒmen zū liǎng liàng zìxíngchē ba.
- `model_vi` · Tôi muốn thuê một phòng gần đó để đi làm thuận tiện. → Chúng ta thuê hai chiếc xe đạp nhé.

Chuyển từ thuê phòng gần công ty sang thuê xe ở công viên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-017 · v_hsk25_1116 · 打败 · PASS

Bài 15 · Kể kết quả thi đấu

决赛中你们的球队表现怎么样？ Juésài zhōng nǐmen de qiúduì biǎoxiàn zěnmeyàng? — Trong trận chung kết đội bạn thể hiện thế nào?

我们打败了上届冠军。 Wǒmen dǎbài le shàng jiè guànjūn. — Chúng tôi đánh bại nhà vô địch kỳ trước.


打败了上届冠军 xác định rõ người nói thuộc đội thắng và đối thủ là nhà vô địch kỳ trước.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-018 · v_hsk25_1454 · 浪漫 · FIXED

Bài 58 · Hỏi kế hoạch kỷ niệm

结婚纪念日你们想怎么过？ Jiéhūn jìniànrì nǐmen xiǎng zěnme guò? — Hai bạn muốn kỷ niệm ngày cưới thế nào?

我们想过一个浪漫的晚上。 Wǒmen xiǎng guò yí ge làngmàn de wǎnshang. — Chúng tôi muốn trải qua một buổi tối lãng mạn.

- `question_vi` · Các bạn muốn trải qua ngày kỷ niệm cưới thế nào? → Hai bạn muốn kỷ niệm ngày cưới thế nào?

Dịch 过 trong câu hỏi kỷ niệm ngày cưới tự nhiên hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-019 · v_hsk25_1717 · 态度 · PASS

Bài 24 · Nhận xét cách phục vụ

你对这家店的服务满意吗？ Nǐ duì zhè jiā diàn de fúwù mǎnyì ma? — Bạn có hài lòng với dịch vụ cửa hàng này không?

满意，工作人员的态度很好。 Mǎnyì, gōngzuò rényuán de tàidù hěn hǎo. — Hài lòng, thái độ nhân viên rất tốt.


服务满意 và 态度很好 tạo cặp đánh giá dịch vụ có căn cứ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-020 · v_hsk25_1918 · 早餐 · FIXED

Bài 44 · Hỏi dịch vụ đi kèm phòng khách sạn

房费里包括哪一餐？ Fángfèi lǐ bāokuò nǎ yì cān? — Giá phòng bao gồm bữa ăn nào?

只包括早餐。 Zhǐ bāokuò zǎocān. — Chỉ bao gồm bữa sáng.

- `new_context_vi` · Hỏi bữa ăn đầu ngày → Hỏi dịch vụ đi kèm phòng khách sạn
- `question_zh` · 你每天早上都会吃东西吗？ → 房费里包括哪一餐？
- `question_pinyin` · Nǐ měitiān zǎoshang dōu huì chī dōngxi ma? → Fángfèi lǐ bāokuò nǎ yì cān?
- `question_vi` · Mỗi sáng bạn đều ăn gì đó không? → Giá phòng bao gồm bữa ăn nào?
- `model_zh` · 会，我每天都吃早餐。 → 只包括早餐。
- `model_pinyin` · Huì, wǒ měitiān dōu chī zǎocān. → Zhǐ bāokuò zǎocān.
- `model_vi` · Có, tôi ăn sáng mỗi ngày. → Chỉ bao gồm bữa sáng.

Đổi thói quen ăn sáng sang câu hỏi về dịch vụ của khách sạn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-021 · v_hsk25_1045 · 不断 · PASS

Bài 42 · Hỏi vì sao mất ngủ

昨晚你怎么一直睡不着？ Zuówǎn nǐ zěnme yìzhí shuì bu zháo? — Tối qua sao bạn cứ không ngủ được?

外面不断传来汽车的声音。 Wàimiàn búduàn chuánlái qìchē de shēngyīn. — Bên ngoài liên tục vọng tới tiếng ô tô.


不断 với tiếng xe cho biết âm thanh lặp lại. 不 trong 睡不着 đọc nhẹ, còn 不断 đọc búduàn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-022 · v_hsk25_1309 · 回忆 · PASS

Bài 19 · Kể về kỷ niệm

你最难忘的是大学里的哪段时光？ Nǐ zuì nánwàng de shì dàxué lǐ de nǎ duàn shíguāng? — Khoảng thời gian đại học nào bạn nhớ nhất?

和室友一起旅行，是一段美好的回忆。 Hé shìyǒu yìqǐ lǚxíng, shì yí duàn měihǎo de huíyì. — Du lịch cùng bạn cùng phòng là một kỷ niệm đẹp.


Chuyến đi cùng bạn cùng phòng là một ký ức đại học cụ thể. 一段 đọc yí duàn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-023 · v_hsk25_1474 · 亮 · PASS

Bài 45 · Hỏi ánh sáng trong phòng

晚上在这间房里看书方便吗？ Wǎnshang zài zhè jiān fáng lǐ kànshū fāngbiàn ma? — Buổi tối đọc sách ở phòng này có tiện không?

方便，这盏灯很亮。 Fāngbiàn, zhè zhǎn dēng hěn liàng. — Tiện, ngọn đèn này rất sáng.


亮 miêu tả đèn chiếu sáng, liên hệ việc đọc sách buổi tối.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-024 · v_hsk25_1551 · 皮肤 · FIXED

Bài 68 · Chia sẻ cảm nhận vào mùa đông

冬天一到，你有什么感觉？ Dōngtiān yí dào, nǐ yǒu shénme gǎnjué? — Cứ đến mùa đông, bạn thấy thế nào?

我的皮肤有点干。 Wǒ de pífū yǒudiǎn gān. — Da tôi hơi khô.

- `question_zh` · 你用那种洗面奶感觉怎么样？ → 冬天一到，你有什么感觉？
- `question_pinyin` · Nǐ yòng nà zhǒng xǐmiànnǎi gǎnjué zěnmeyàng? → Dōngtiān yí dào, nǐ yǒu shénme gǎnjué?
- `question_vi` · Bạn cảm thấy thế nào khi dùng loại sữa rửa mặt đó? → Cứ đến mùa đông, bạn thấy thế nào?
- `new_context_vi` · Hỏi cảm giác da → Chia sẻ cảm nhận vào mùa đông

Thay phản ứng sau rửa mặt bằng cảm giác da vào mùa đông.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-025 · v_hsk25_1594 · 区别 · FIXED

Bài 68 · So sánh hai mặt hàng

这两种水杯哪里不一样？ Zhè liǎng zhǒng shuǐbēi nǎlǐ bù yíyàng? — Hai loại cốc này khác nhau ở đâu?

最大的区别在于材料。 Zuì dà de qūbié zàiyú cáiliào. — Khác biệt lớn nhất nằm ở chất liệu.

- `model_zh` · 最大的区别是材料不一样。 → 最大的区别在于材料。
- `model_pinyin` · Zuì dà de qūbié shì cáiliào bù yíyàng. → Zuì dà de qūbié zàiyú cáiliào.
- `model_vi` · Điểm khác biệt lớn nhất là chất liệu không giống nhau. → Khác biệt lớn nhất nằm ở chất liệu.

区别 là danh từ chỉ khác biệt về chất liệu. Rút gọn ý bị lặp trong đáp án.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-026 · v_hsk25_1578 · 前后 · FIXED

Bài 41 · Báo giờ người phụ trách đến xưởng

负责人今天大约几点到厂？ Fùzérén jīntiān dàyuē jǐ diǎn dào chǎng? — Người phụ trách hôm nay khoảng mấy giờ đến xưởng?

八点前后到。 Bā diǎn qiánhòu dào. — Đến khoảng tám giờ.

- `new_context_vi` · Báo thời điểm giao ca → Báo giờ người phụ trách đến xưởng

Không có thông tin giao ca trong lời hỏi, tên mới phản ánh đúng mốc ước tính.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-027 · v_hsk25_1213 · 复印 · FIXED

Bài 22 · Nhờ sao chụp hồ sơ

只有一份纸质文件，开会时每人都要一份，怎么办？ Zhǐ yǒu yí fèn zhǐzhì wénjiàn, kāihuì shí měi rén dōu yào yí fèn, zěnme bàn? — Chỉ có một bản giấy mà lúc họp mỗi người cần một bản, làm sao đây?

我去复印几份。 Wǒ qù fùyìn jǐ fèn. — Tôi đi photocopy vài bản.

- `question_zh` · 会前每个人要一份这个文件，怎么办？ → 只有一份纸质文件，开会时每人都要一份，怎么办？
- `question_pinyin` · Huì qián měi ge rén yào yí fèn zhè ge wénjiàn, zěnme bàn? → Zhǐ yǒu yí fèn zhǐzhì wénjiàn, kāihuì shí měi rén dōu yào yí fèn, zěnme bàn?
- `question_vi` · Trước họp mỗi người cần một bản tài liệu này, làm thế nào? → Chỉ có một bản giấy mà lúc họp mỗi người cần một bản, làm sao đây?

Nêu rõ chỉ có một bản giấy để phù hợp động tác sao chụp thay vì in tệp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-028 · v_hsk25_1152 · 低于 · FIXED

Bài 35 · Đọc kết quả so chuẩn giả định

标准值是十毫米，实际测得九毫米，结果怎么样？ Biāozhǔn zhí shì shí háomǐ, shíjì cè dé jiǔ háomǐ, jiéguǒ zěnmeyàng? — Giá trị chuẩn là mười milimét, thực tế đo được chín milimét. Kết quả thế nào?

测量结果低于标准值。 Cèliáng jiéguǒ dīyú biāozhǔn zhí. — Kết quả đo thấp hơn giá trị chuẩn.

- `question_zh` · 这个尺寸和标准值相比怎么样？ → 标准值是十毫米，实际测得九毫米，结果怎么样？
- `question_pinyin` · Zhè ge chǐcùn hé biāozhǔn zhí xiāngbǐ zěnmeyàng? → Biāozhǔn zhí shì shí háomǐ, shíjì cè dé jiǔ háomǐ, jiéguǒ zěnmeyàng?
- `question_vi` · Kích thước này so với giá trị tiêu chuẩn thế nào? → Giá trị chuẩn là mười milimét, thực tế đo được chín milimét. Kết quả thế nào?
- `model_zh` · 它低于标准值。 → 测量结果低于标准值。
- `model_pinyin` · Tā dīyú biāozhǔn zhí. → Cèliáng jiéguǒ dīyú biāozhǔn zhí.
- `model_vi` · Nó thấp hơn giá trị tiêu chuẩn. → Kết quả đo thấp hơn giá trị chuẩn.

Thêm hai số đo giả định để suy ra quan hệ thấp hơn mà không suy đoán đạt hay trượt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-029 · v_hsk25_1157 · 点名 · FIXED

Bài 38 · Hướng dẫn nhân viên mới dự tập huấn

培训开始前，听到自己的名字要说什么？ Péixùn kāishǐ qián, tīngdào zìjǐ de míngzi yào shuō shénme? — Trước khi tập huấn, nghe tên mình thì phải nói gì?

老师点名时，要回答“到”。 Lǎoshī diǎnmíng shí, yào huídá “dào”. — Khi giáo viên điểm danh, cần đáp “Có mặt”.

- `new_context_vi` · Kiểm tra danh sách nhân sự → Hướng dẫn nhân viên mới dự tập huấn
- `question_zh` · 开早会以前组长先做什么？ → 培训开始前，听到自己的名字要说什么？
- `question_pinyin` · Kāi zǎohuì yǐqián zǔzhǎng xiān zuò shénme? → Péixùn kāishǐ qián, tīngdào zìjǐ de míngzi yào shuō shénme?
- `question_vi` · Trước họp đầu ca, tổ trưởng làm gì trước? → Trước khi tập huấn, nghe tên mình thì phải nói gì?
- `model_zh` · 先点名，确认出勤人数。 → 老师点名时，要回答“到”。
- `model_pinyin` · Xiān diǎnmíng, quèrèn chūqín rénshù. → Lǎoshī diǎnmíng shí, yào huídá “dào”.
- `model_vi` · Điểm danh trước, xác nhận số người đi làm. → Khi giáo viên điểm danh, cần đáp “Có mặt”.

Chuyển từ điểm danh đếm người sang xác nhận có mặt khi nghe tên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-030 · v_hsk25_1923 · 招聘 · PASS

Bài 6 · Hỏi tin tuyển dụng

你在哪儿看到这份工作的信息？ Nǐ zài nǎr kàndào zhè fèn gōngzuò de xìnxī? — Bạn thấy thông tin công việc này ở đâu?

我在公司的招聘网站上看到的。 Wǒ zài gōngsī de zhāopìn wǎngzhàn shang kàndào de. — Tôi thấy trên trang tuyển dụng của công ty.


招聘网站 là trang phía doanh nghiệp dùng để tuyển người, khác góc nhìn ứng viên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-031 · v_hsk25_1239 · 高温 · FIXED

Bài 36 · Mô tả điều kiện môi trường giả định

今天为什么把室外的工作时间改了？ Jīntiān wèishénme bǎ shìwài de gōngzuò shíjiān gǎi le? — Vì sao hôm nay đổi thời gian làm việc ngoài trời?

因为今天有高温天气。 Yīnwèi jīntiān yǒu gāowēn tiānqì. — Vì hôm nay trời nóng bức.

- `model_vi` · Vì hôm nay có thời tiết nhiệt độ cao. → Vì hôm nay trời nóng bức.

Thay bản dịch bám từng chữ bằng cách nói thông dụng về nắng nóng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-032 · v_hsk25_1384 · 节约 · FIXED

Bài 37 · Giải thích việc in hai mặt

为什么建议大家双面打印？ Wèishénme jiànyì dàjiā shuāngmiàn dǎyìn? — Vì sao lại khuyên mọi người in hai mặt?

这样可以节约用纸。 Zhèyàng kěyǐ jiéyuē yòngzhǐ. — Làm vậy có thể tiết kiệm giấy.

- `new_context_vi` · Giải thích lợi ích cải tiến → Giải thích việc in hai mặt
- `question_zh` · 把常用工具放在手边有什么好处？ → 为什么建议大家双面打印？
- `question_pinyin` · Bǎ chángyòng gōngjù fàng zài shǒubiān yǒu shénme hǎochù? → Wèishénme jiànyì dàjiā shuāngmiàn dǎyìn?
- `question_vi` · Đặt dụng cụ thường dùng trong tầm tay có lợi gì? → Vì sao lại khuyên mọi người in hai mặt?
- `model_zh` · 可以节约找工具的时间。 → 这样可以节约用纸。
- `model_pinyin` · Kěyǐ jiéyuē zhǎo gōngjù de shíjiān. → Zhèyàng kěyǐ jiéyuē yòngzhǐ.
- `model_vi` · Có thể tiết kiệm thời gian tìm dụng cụ. → Làm vậy có thể tiết kiệm giấy.

Đổi tiết kiệm thời gian thành tiết kiệm giấy in, tránh lặp cách sắp xếp dụng cụ ở bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-033 · v_hsk25_1701 · 说明书 · PASS

Bài 22 · Nhờ tài liệu thiết bị

我第一次使用这台设备，先看什么？ Wǒ dì yī cì shǐyòng zhè tái shèbèi, xiān kàn shénme? — Lần đầu tôi sử dụng thiết bị này, nên xem gì trước?

先看设备的说明书。 Xiān kàn shèbèi de shuōmíngshū. — Xem sách hướng dẫn thiết bị trước.


说明书 chỉ tài liệu cần tìm khi lần đầu tiếp xúc thiết bị.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-034 · v_hsk25_1876 · 应聘 · PASS

Bài 6 · Tự giới thiệu khi phỏng vấn

你这次来面试哪个岗位？ Nǐ zhè cì lái miànshì nǎ ge gǎngwèi? — Lần này bạn đến phỏng vấn vị trí nào?

我来应聘质量检验员。 Wǒ lái yìngpìn zhìliàng jiǎnyànyuán. — Tôi đến ứng tuyển nhân viên kiểm tra chất lượng.


应聘 từ phía người đang dự tuyển, thay vị trí biên dịch bằng kiểm tra chất lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-035 · v_hsk25_1120 · 打印机 · FIXED

Bài 22 · Tìm thiết bị trong văn phòng

我想把这份报告印出来，应该去哪儿？ Wǒ xiǎng bǎ zhè fèn bàogào yìn chūlai, yīnggāi qù nǎr? — Tôi muốn in báo cáo này, nên đến đâu?

走廊尽头有一台打印机。 Zǒuláng jìntóu yǒu yì tái dǎyìnjī. — Cuối hành lang có một máy in.

- `new_context_vi` · Báo thiết bị văn phòng hỏng → Tìm thiết bị trong văn phòng
- `question_zh` · 今天的文件为什么还没打印出来？ → 我想把这份报告印出来，应该去哪儿？
- `question_pinyin` · Jīntiān de wénjiàn wèishénme hái méi dǎyìn chūlai? → Wǒ xiǎng bǎ zhè fèn bàogào yìn chūlai, yīnggāi qù nǎr?
- `question_vi` · Vì sao tài liệu hôm nay vẫn chưa in ra? → Tôi muốn in báo cáo này, nên đến đâu?
- `model_zh` · 因为打印机坏了。 → 走廊尽头有一台打印机。
- `model_pinyin` · Yīnwèi dǎyìnjī huài le. → Zǒuláng jìntóu yǒu yì tái dǎyìnjī.
- `model_vi` · Vì máy in hỏng rồi. → Cuối hành lang có một máy in.

Thay lỗi máy in giống bài gốc bằng câu hỏi vị trí thiết bị.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-036 · v_hsk25_1106 · 粗心 · PASS

Bài 35 · Tự rút kinh nghiệm khi kiểm đếm

数量为什么写错了？ Shùliàng wèishénme xiě cuò le? — Sao số lượng bị ghi sai?

是我太粗心，没有再核对一次。 Shì wǒ tài cūxīn, méiyǒu zài héduì yí cì. — Là do tôi quá bất cẩn, chưa đối chiếu lại một lần nữa.


粗心 là nguyên nhân ghi sai số lượng. Giữ đúng phủ định 没有 và yí cì.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-037 · v_hsk25_1856 · 养成 · FIXED

Bài 40 · Nhắc thói quen tại bàn làm việc

怎样才能避免用完工具就找不到？ Zěnyàng cái néng bìmiǎn yòng wán gōngjù jiù zhǎo bu dào? — Làm sao để tránh dùng xong rồi không tìm thấy dụng cụ?

要养成用完就归位的习惯。 Yào yǎngchéng yòng wán jiù guīwèi de xíguàn. — Cần hình thành thói quen dùng xong trả về chỗ cũ.

- `question_pinyin` · Zěnyàng cái néng bìmiǎn yòng wán gōngjù jiù zhǎo bú dào? → Zěnyàng cái néng bìmiǎn yòng wán gōngjù jiù zhǎo bu dào?

不 trong bổ ngữ khả năng 找不到 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-038 · v_hsk25_1031 · 便于 · PASS

Bài 37 · Hỏi mục đích đánh nhãn

为什么要在箱子上贴上编号？ Wèishénme yào zài xiāngzi shang tiē shàng biānhào? — Vì sao cần dán số hiệu lên thùng?

这样便于查找和核对。 Zhèyàng biànyú cházhǎo hé héduì. — Như vậy thuận tiện cho việc tìm kiếm và đối chiếu.


便于查找和核对 nêu hai lợi ích cụ thể của việc dán mã.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-039 · v_hsk25_1675 · 试题 · FIXED

Bài 40 · Hỏi bài kiểm tra sau đào tạo

培训后的测验你还有几道题没做完？ Péixùn hòu de cèyàn nǐ hái yǒu jǐ dào tí méi zuò wán? — Trong bài kiểm tra sau tập huấn bạn còn mấy câu chưa làm xong?

我还剩两道试题没做完。 Wǒ hái shèng liǎng dào shìtí méi zuò wán. — Tôi còn hai câu kiểm tra chưa làm xong.

- `question_zh` · 培训后的测验你做到了哪一步？ → 培训后的测验你还有几道题没做完？
- `question_pinyin` · Péixùn hòu de cèyàn nǐ zuò dào le nǎ yí bù? → Péixùn hòu de cèyàn nǐ hái yǒu jǐ dào tí méi zuò wán?
- `question_vi` · Bài kiểm tra sau đào tạo bạn đã làm đến đâu? → Trong bài kiểm tra sau tập huấn bạn còn mấy câu chưa làm xong?
- `usage_note_vi` · 一道试题 một câu/đề kiểm tra cụ thể. → 一道试题 là một câu hỏi trong đề kiểm tra, dùng lượng từ 道.

Hỏi số câu còn lại thay vì hỏi bước nào, 一道试题 là một câu hỏi trong đề.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-040 · v_hsk25_1234 · 干活儿 · PASS

Bài 34 · Báo trạng thái ca làm

大家休息完了吗？ Dàjiā xiūxi wán le ma? — Mọi người nghỉ xong chưa?

休息完了，准备继续干活儿。 Xiūxi wán le, zhǔnbèi jìxù gànhuór. — Nghỉ xong rồi, chuẩn bị làm việc tiếp.


继续干活儿 là tiếp tục làm sau giờ nghỉ. 干 đọc gàn còn 活儿 nhập vần huór.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-041 · v_hsk25_1566 · 期中 · FIXED

Bài 51 · Hỏi kỳ thi giữa học kỳ

这个学期第一次大考试是什么时候？ Zhè ge xuéqī dì yī cì dà kǎoshì shì shénme shíhou? — Kỳ thi lớn đầu tiên của học kỳ này là khi nào?

第一次是下个月的期中考试。 Dì yī cì shì xià ge yuè de qīzhōng kǎoshì. — Kỳ thi đầu tiên là kỳ thi giữa kỳ vào tháng sau.

- `model_zh` · 我们下个月有期中考试。 → 第一次是下个月的期中考试。
- `model_pinyin` · Wǒmen xià ge yuè yǒu qīzhōng kǎoshì. → Dì yī cì shì xià ge yuè de qīzhōng kǎoshì.
- `model_vi` · Tháng sau chúng tôi có thi giữa kỳ. → Kỳ thi đầu tiên là kỳ thi giữa kỳ vào tháng sau.

Làm rõ kỳ thi đầu tiên chứ không mặc định kỳ giữa kỳ là kỳ đầu tiên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-042 · v_hsk25_1484 · 流利 · FIXED

Bài 20 · Nhận xét phần đọc thành tiếng

你觉得小王刚才读得怎么样？ Nǐ juéde Xiǎo Wáng gāngcái dú de zěnmeyàng? — Bạn thấy vừa rồi Tiểu Vương đọc thế nào?

他读得很流利。 Tā dú de hěn liúlì. — Cậu ấy đọc rất trôi chảy.

- `new_context_vi` · Nhận xét khả năng nói → Nhận xét phần đọc thành tiếng
- `question_zh` · 你现在能用汉语聊天到什么程度？ → 你觉得小王刚才读得怎么样？
- `question_pinyin` · Nǐ xiànzài néng yòng Hànyǔ liáotiān dào shénme chéngdù? → Nǐ juéde Xiǎo Wáng gāngcái dú de zěnmeyàng?
- `question_vi` · Bây giờ bạn có thể trò chuyện tiếng Trung đến mức nào? → Bạn thấy vừa rồi Tiểu Vương đọc thế nào?
- `model_zh` · 我能简单交流，还不太流利。 → 他读得很流利。
- `model_pinyin` · Wǒ néng jiǎndān jiāoliú, hái bú tài liúlì. → Tā dú de hěn liúlì.
- `model_vi` · Tôi có thể giao tiếp đơn giản, vẫn chưa lưu loát lắm. → Cậu ấy đọc rất trôi chảy.
- `usage_note_vi` · 流利 thường nói về ngôn ngữ nói/viết trôi chảy. → 读得很流利 diễn tả đọc trôi chảy. 得 nối động từ với phần nhận xét.

Chuyển mức lưu loát từ giao tiếp sang đọc thành tiếng. Đặt 得 ngay sau động từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-043 · v_hsk25_1237 · 高考 · FIXED

Bài 51 · Hỏi ý nghĩa kỳ thi

你知道中国的大学入学考试通常叫什么吗？ Nǐ zhīdào Zhōngguó de dàxué rùxué kǎoshì tōngcháng jiào shénme ma? — Bạn biết kỳ thi vào đại học của Trung Quốc thường gọi là gì không?

通常叫高考。 Tōngcháng jiào gāokǎo. — Thường gọi là gāokǎo, kỳ thi tuyển sinh đại học.

- `model_vi` · Thường gọi là kỳ thi tuyển sinh đại học (gaokao). → Thường gọi là gāokǎo, kỳ thi tuyển sinh đại học.

高考 được đưa vào tình huống gọi tên kỳ thi. Giữ dấu thanh trong phần phiên âm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-044 · v_hsk25_1984 · 自学 · FIXED

Bài 20 · Hỏi phương thức học

没有老师的时候你怎么学汉语？ Méiyǒu lǎoshī de shíhou nǐ zěnme xué Hànyǔ? — Lúc không có giáo viên bạn học tiếng Trung thế nào?

我用教材和音频自学。 Wǒ yòng jiàocái hé yīnpín zìxué. — Tôi tự học bằng giáo trình và các bản ghi âm.

- `model_vi` · Tôi dùng giáo trình và âm thanh để tự học. → Tôi tự học bằng giáo trình và các bản ghi âm.

Cụ thể hóa phương tiện học 音频 là bản ghi âm trong tiếng Việt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-045 · v_hsk25_1982 · 自习 · PASS

Bài 20 · Hỏi việc học sau lớp

今天晚饭后你还去学校吗？ Jīntiān wǎnfàn hòu nǐ hái qù xuéxiào ma? — Hôm nay ăn tối xong bạn còn đến trường không?

去，我要到教室上晚自习。 Qù, wǒ yào dào jiàoshì shàng wǎnzìxí. — Có, tôi đến lớp tự học buổi tối.


晚自习 chỉ buổi tự học buổi tối, khác 自学 nói về phương thức học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-046 · v_hsk25_1411 · 举例 · PASS

Bài 20 · Xin giải thích ngữ pháp bằng ví dụ

这个语法点我还不太明白，怎么办？ Zhè ge yǔfǎ diǎn wǒ hái bú tài míngbai, zěnme bàn? — Điểm ngữ pháp này tôi vẫn chưa hiểu lắm, làm sao đây?

我来举例说明一下。 Wǒ lái jǔlì shuōmíng yíxià. — Để tôi nêu ví dụ giải thích một chút.


举例说明 là cách minh họa điểm ngữ pháp bằng ví dụ, 一下 đọc yíxià.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-047 · v_hsk25_1655 · 师生 · FIXED

Bài 52 · Hỏi ai tham gia hoạt động

明天学校的活动向谁开放？ Míngtiān xuéxiào de huódòng xiàng shéi kāifàng? — Hoạt động của trường ngày mai mở cho ai?

向全校师生开放。 Xiàng quánxiào shīshēng kāifàng. — Dành cho toàn thể thầy trò trong trường.

- `model_vi` · Mở cho toàn bộ giáo viên và học sinh/sinh viên của trường. → Dành cho toàn thể thầy trò trong trường.

Dịch gọn 师生 thành thầy trò, không cần liệt kê các cấp học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-048 · v_hsk25_1024 · 本科 · FIXED

Bài 14 · Hỏi giai đoạn học hiện tại

你已经开始读研究生了吗？ Nǐ yǐjīng kāishǐ dú yánjiūshēng le ma? — Bạn đã bắt đầu học sau đại học chưa?

还没有，我还在读本科。 Hái méiyǒu, wǒ hái zài dú běnkē. — Chưa, tôi vẫn đang học bậc đại học.

- `question_zh` · 你现在是研究生还是大学生？ → 你已经开始读研究生了吗？
- `question_pinyin` · Nǐ xiànzài shì yánjiūshēng háishi dàxuéshēng? → Nǐ yǐjīng kāishǐ dú yánjiūshēng le ma?
- `question_vi` · Hiện bạn là học viên sau đại học hay sinh viên đại học? → Bạn đã bắt đầu học sau đại học chưa?
- `model_zh` · 我还在读本科。 → 还没有，我还在读本科。
- `model_pinyin` · Wǒ hái zài dú běnkē. → Hái méiyǒu, wǒ hái zài dú běnkē.
- `model_vi` · Tôi vẫn đang học bậc đại học. → Chưa, tôi vẫn đang học bậc đại học.

Tránh đặt 研究生 và 大学生 thành hai nhóm loại trừ nhau. Dùng câu hỏi có thể trả lời bằng bậc học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-049 · v_hsk25_1285 · 寒假 · PASS

Bài 52 · Hỏi kỳ nghỉ mùa đông

冬天学校放假的那段时间你有什么计划？ Dōngtiān xuéxiào fàngjià de nà duàn shíjiān nǐ yǒu shénme jìhuà? — Trong khoảng thời gian trường nghỉ mùa đông, bạn có kế hoạch gì?

寒假我打算回老家。 Hánjià wǒ dǎsuàn huí lǎojiā. — Kỳ nghỉ đông tôi định về quê.


寒假 gắn với kế hoạch về quê vào kỳ nghỉ đông, phân biệt 暑假.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B08-050 · v_hsk25_1028 · 笔试 · PASS

Bài 14 · Hỏi dạng đánh giá

这次考试先考口语还是先考书面内容？ Zhè cì kǎoshì xiān kǎo kǒuyǔ háishi xiān kǎo shūmiàn nèiróng? — Kỳ thi này thi khẩu ngữ trước hay nội dung viết trước?

先进行笔试。 Xiān jìnxíng bǐshì. — Thi viết trước.


笔试 nêu đúng phần thi viết diễn ra trước. 还是 đọc háishi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 09 · 50 mục

### D02-B09-001 · v_hsk25_1199 · 费 · PASS

Bài 45 · Hỏi tiền giữ xe ở chung cư

在这里停车要交钱吗？ Zài zhèlǐ tíngchē yào jiāo qián ma? — Đỗ xe ở đây có phải trả tiền không?

要交停车费。 Yào jiāo tíngchēfèi. — Phải trả phí đỗ xe.


停车费 là khoản phí đỗ xe, đúng cấu trúc 交…费.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-002 · v_hsk25_1855 · 阳光 · PASS

Bài 4 · Chọn nơi ngồi ngoài trời

你想坐在树下还是那边的长椅上？ Nǐ xiǎng zuò zài shù xià háishi nàbiān de chángyǐ shàng? — Bạn muốn ngồi dưới gốc cây hay trên ghế dài đằng kia?

坐在长椅上吧，那儿有阳光。 Zuò zài chángyǐ shàng ba, nàr yǒu yángguāng. — Ngồi trên ghế dài đi, chỗ đó có ánh nắng.


阳光 mang nghĩa đen là ánh nắng, giải thích lựa chọn ghế dài.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-003 · v_hsk25_1786 · 误会 · PASS

Bài 24 · Giải thích vì sao không đến hẹn

你昨天怎么没来？ Nǐ zuótiān zěnme méi lái? — Sao hôm qua bạn không đến?

是个误会，我以为我们今天见面。 Shì ge wùhuì, wǒ yǐwéi wǒmen jīntiān jiànmiàn. — Là do hiểu lầm, tôi tưởng hôm nay chúng ta mới gặp.


误会 là danh từ, 我以为 giải thích cụ thể vì sao người nói không đến đúng hẹn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-004 · v_hsk25_1581 · 桥 · PASS

Bài 23 · Chỉ đường qua sông

怎么去河对面的市场？ Zěnme qù hé duìmiàn de shìchǎng? — Đi chợ bên kia sông thế nào?

过了那座桥就是市场。 Guò le nà zuò qiáo jiù shì shìchǎng. — Qua cây cầu kia là tới chợ.


过了那座桥 miêu tả mốc chỉ đường, lượng từ 座 đúng với cầu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-005 · v_hsk25_1171 · 肚子 · FIXED

Bài 42 · Giải thích lý do ăn nhanh

你今天怎么吃得这么快？ Nǐ jīntiān zěnme chī de zhème kuài? — Sao hôm nay bạn ăn nhanh thế?

我肚子太饿了。 Wǒ dùzi tài è le. — Tôi đói bụng quá.

- `new_context_vi` · Bạn hỏi sức khỏe → Giải thích lý do ăn nhanh
- `question_zh` · 你怎么不吃饭了？ → 你今天怎么吃得这么快？
- `question_pinyin` · Nǐ zěnme bù chīfàn le? → Nǐ jīntiān zěnme chī de zhème kuài?
- `question_vi` · Sao bạn không ăn cơm nữa? → Sao hôm nay bạn ăn nhanh thế?
- `model_zh` · 我肚子有点儿疼。 → 我肚子太饿了。
- `model_pinyin` · Wǒ dùzi yǒudiǎnr téng. → Wǒ dùzi tài è le.
- `model_vi` · Tôi hơi đau bụng. → Tôi đói bụng quá.
- `usage_note_vi` · 肚子 colloquial, không nhất thiết chỉ dạ dày. → 肚子 là cách nói thông dụng chỉ bụng. 子 đọc nhẹ.

Thay thuật ngữ tiếng Anh, chuyển từ hỏi đau bụng sang giải thích cảm giác đói.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-006 · v_hsk25_1038 · 饼干 · FIXED

Bài 31 · Chọn đồ ăn nhẹ

路上饿了怎么办？ Lùshang è le zěnme bàn? — Dọc đường đói thì làm sao?

我带了两包饼干。 Wǒ dài le liǎng bāo bǐnggān. — Tôi mang hai gói bánh quy.

- `qa_indirect` · False → True

Nêu đồ ăn mang theo là câu đáp gián tiếp hợp lý cho nỗi lo đói dọc đường.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-007 · v_hsk25_1931 · 证 · FIXED

Bài 70 · Hỏi giấy tờ lái xe

你会开车，为什么不自己开？ Nǐ huì kāichē, wèishénme bú zìjǐ kāi? — Bạn biết lái xe, sao không tự lái?

我还没拿到驾驶证。 Wǒ hái méi nádào jiàshǐzhèng. — Tôi vẫn chưa lấy được bằng lái xe.

- `question_pinyin` · Nǐ huì kāichē, wèishénme bù zìjǐ kāi? → Nǐ huì kāichē, wèishénme bú zìjǐ kāi?

还没拿到驾驶证 giữ ý chưa nhận được giấy phép, không nhầm với chưa biết lái xe. 不 trước 自 có thanh bốn chuyển thành bú trong lời nói. Dạng từ điển là bù.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-008 · v_hsk25_1207 · 幅 · FIXED

Bài 17 · Chọn quà tân gia

朋友搬新家，你想送什么？ Péngyou bān xīn jiā, nǐ xiǎng sòng shénme? — Một người bạn chuyển đến nhà mới, bạn định tặng gì?

我想送他一幅画。 Wǒ xiǎng sòng tā yì fú huà. — Tôi muốn tặng anh ấy một bức tranh.

- `question_vi` · Bạn bè chuyển nhà mới, bạn định tặng gì? → Một người bạn chuyển đến nhà mới, bạn định tặng gì?

Dùng một người bạn để khớp với đại từ 他 khi chọn quà tân gia.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-009 · v_hsk25_1720 · 汤 · FIXED

Bài 8 · Chọn món cho ngày lạnh

天气这么冷，你想吃点什么？ Tiānqì zhème lěng, nǐ xiǎng chī diǎn shénme? — Trời lạnh thế này bạn muốn ăn gì?

我想喝一碗热汤。 Wǒ xiǎng hē yì wǎn rè tāng. — Tôi muốn ăn một bát canh nóng.

- `new_context_vi` · Gọi món tại quán → Chọn món cho ngày lạnh
- `question_zh` · 吃饭时你还想喝点什么？ → 天气这么冷，你想吃点什么？
- `question_pinyin` · Chīfàn shí nǐ hái xiǎng hē diǎn shénme? → Tiānqì zhème lěng, nǐ xiǎng chī diǎn shénme?
- `question_vi` · Khi ăn cơm bạn còn muốn uống món gì? → Trời lạnh thế này bạn muốn ăn gì?
- `model_vi` · Tôi muốn uống một bát canh nóng. → Tôi muốn ăn một bát canh nóng.

Dùng ăn canh theo tiếng Việt tự nhiên và tránh lặp tình huống gọi món ở quán.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-010 · v_hsk25_1802 · 香 · FIXED

Bài 16 · Nhận xét bó hoa mới mua

你喜欢这束花吗？ Nǐ xǐhuan zhè shù huā ma? — Bạn có thích bó hoa này không?

喜欢，这些花真香。 Xǐhuan, zhèxiē huā zhēn xiāng. — Thích, hoa thơm thật.

- `new_context_vi` · Khen món vừa nấu → Nhận xét bó hoa mới mua
- `question_zh` · 你觉得我做的鱼怎么样？ → 你喜欢这束花吗？
- `question_pinyin` · Nǐ juéde wǒ zuò de yú zěnmeyàng? → Nǐ xǐhuan zhè shù huā ma?
- `question_vi` · Bạn thấy món cá tôi làm thế nào? → Bạn có thích bó hoa này không?
- `model_zh` · 真香，我想再吃一点。 → 喜欢，这些花真香。
- `model_pinyin` · Zhēn xiāng, wǒ xiǎng zài chī yìdiǎn. → Xǐhuan, zhèxiē huā zhēn xiāng.
- `model_vi` · Thơm thật, tôi muốn ăn thêm một chút. → Thích, hoa thơm thật.
- `usage_note_vi` · 香 tả mùi thơm hoặc sự ngon miệng, không đồng nghĩa hoàn toàn 好吃. → 真香 là lời khen mùi thơm. Có thể dùng cho hoa hoặc món ăn.

Dùng 香 khi tả hương hoa để khác bài gốc nói mùi vị thức ăn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-011 · v_hsk25_1850 · 演唱 · FIXED

Bài 17 · Hỏi tiết mục lễ hội

今晚的活动有什么节目？ Jīnwǎn de huódòng yǒu shénme jiémù? — Hoạt động tối nay có tiết mục gì?

有几位学生演唱中文歌曲。 Yǒu jǐ wèi xuéshēng yǎnchàng Zhōngwén gēqǔ. — Có vài học sinh biểu diễn các bài hát tiếng Trung.

- `model_pinyin` · Yǒu jǐ wèi xuésheng yǎnchàng Zhōngwén gēqǔ. → Yǒu jǐ wèi xuéshēng yǎnchàng Zhōngwén gēqǔ.

Dùng cách đọc thống nhất xuéshēng cho 学生 trong câu giới thiệu tiết mục.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-012 · v_hsk25_1255 · 公路 · PASS

Bài 18 · Chọn tuyến đi chơi

开车去那个村子方便吗？ Kāichē qù nàge cūnzi fāngbiàn ma? — Lái xe đến làng đó có tiện không?

方便，有一条公路直通村口。 Fāngbiàn, yǒu yì tiáo gōnglù zhítōng cūnkǒu. — Tiện, có một con đường chạy thẳng tới đầu làng.


公路直通村口 là lý do việc đến làng bằng xe thuận tiện, không nhầm với đường cao tốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-013 · v_hsk25_1580 · 敲 · FIXED

Bài 72 · Hỏi tiếng trống trong sân trường

操场上传来的是什么声音？ Cāochǎng shang chuánlái de shì shénme shēngyīn? — Tiếng gì vọng lại từ sân trường vậy?

有人在敲鼓。 Yǒu rén zài qiāo gǔ. — Có người đang đánh trống.

- `new_context_vi` · Nghe tiếng ngoài cửa → Hỏi tiếng trống trong sân trường
- `question_zh` · 外面是什么声音？ → 操场上传来的是什么声音？
- `question_pinyin` · Wàimian shì shénme shēngyīn? → Cāochǎng shang chuánlái de shì shénme shēngyīn?
- `question_vi` · Bên ngoài là tiếng gì? → Tiếng gì vọng lại từ sân trường vậy?
- `model_zh` · 可能是邻居在敲门。 → 有人在敲鼓。
- `model_pinyin` · Kěnéng shì línjū zài qiāo mén. → Yǒu rén zài qiāo gǔ.
- `model_vi` · Có lẽ hàng xóm đang gõ cửa. → Có người đang đánh trống.
- `usage_note_vi` · 敲门 gõ cửa; không dùng 打门 ở ngữ cảnh này. → 敲鼓 là đánh trống. Với cửa, 敲门 là gõ cửa.

Đổi gõ cửa như bài gốc sang nhịp trống, tạo kết hợp mới cho 敲.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-014 · v_hsk25_1413 · 聚 · FIXED

Bài 59 · Hẹn bạn cuối tuần

周末想不想和老朋友见面？ Zhōumò xiǎng bu xiǎng hé lǎo péngyou jiànmiàn? — Cuối tuần có muốn gặp bạn cũ không?

想，大家一起聚一聚吧。 Xiǎng, dàjiā yìqǐ jù yi jù ba. — Có chứ, mọi người cùng gặp nhau một bữa nhé!

- `model_vi` · Muốn, mọi người tụ họp một chút đi. → Có chứ, mọi người cùng gặp nhau một bữa nhé!

聚一聚 dùng khi hẹn thân mật, dịch theo cách bạn bè rủ nhau.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-015 · v_hsk25_1853 · 眼前 · FIXED

Bài 64 · Sắp xếp thứ tự ưu tiên khi bận

你事情太多，打算先做什么？ Nǐ shìqing tài duō, dǎsuàn xiān zuò shénme? — Bạn nhiều việc quá, định làm gì trước?

先把眼前的事做好。 Xiān bǎ yǎnqián de shì zuò hǎo. — Trước hết làm tốt việc trước mắt.

- `new_context_vi` · Bớt lo lắng chuyện tương lai → Sắp xếp thứ tự ưu tiên khi bận

Bỏ ý lo lắng tương lai vốn không có trong hội thoại.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-016 · v_hsk25_1289 · 航班 · PASS

Bài 13 · Hỏi chuyến bay bị hoãn

我们什么时候能飞？ Wǒmen shénme shíhou néng fēi? — Khi nào chúng ta có thể bay?

这个航班要晚一个小时起飞。 Zhège hángbān yào wǎn yí ge xiǎoshí qǐfēi. — Chuyến bay này sẽ cất cánh muộn một giờ.


晚一个小时 chỉ thời gian trễ, khác với giờ khởi hành cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-017 · v_hsk25_1154 · 底下 · PASS

Bài 65 · Tìm chìa khóa

你看见我的钥匙了吗？ Nǐ kànjiàn wǒ de yàoshi le ma? — Bạn có thấy chìa khóa của tôi không?

在沙发底下，你看看。 Zài shāfā dǐxia, nǐ kànkan. — Ở dưới ghế sofa, bạn xem thử đi.


底下 chuyển từ vị trí dưới bàn sang dưới ghế. 下 đọc nhẹ trong dǐxia.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-018 · v_hsk25_1741 · 停车场 · PASS

Bài 18 · Tìm chỗ đỗ xe

附近哪里可以停车？ Fùjìn nǎlǐ kěyǐ tíngchē? — Gần đây đỗ xe ở đâu được?

超市旁边有个停车场。 Chāoshì pángbiān yǒu ge tíngchēchǎng. — Bên cạnh siêu thị có một bãi đỗ xe.


停车场 là địa điểm gần siêu thị, không chỉ một chỗ đỗ cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-019 · v_hsk25_1994 · 做梦 · PASS

Bài 65 · Kể chuyện ngủ không ngon

昨晚睡得好吗？ Zuówǎn shuì de hǎo ma? — Đêm qua ngủ ngon không?

不太好，我一直在做梦。 Bú tài hǎo, wǒ yìzhí zài zuòmèng. — Không ngon lắm, tôi cứ nằm mơ suốt.


一直在做梦 giải thích chất lượng giấc ngủ, phủ định 不太好 đọc bú tài hǎo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-020 · v_hsk25_1241 · 胳膊 · FIXED

Bài 26 · Thử áo khoác mới

你穿这件外套合适吗？ Nǐ chuān zhè jiàn wàitào héshì ma? — Bạn mặc chiếc áo khoác này có vừa không?

袖子有点短，我的胳膊比较长。 Xiùzi yǒudiǎn duǎn, wǒ de gēbo bǐjiào cháng. — Tay áo hơi ngắn vì cánh tay tôi khá dài.

- `new_context_vi` · Nói vị trí đau sau vận động → Thử áo khoác mới
- `question_zh` · 打完球哪里不舒服？ → 你穿这件外套合适吗？
- `question_pinyin` · Dǎ wán qiú nǎlǐ bù shūfu? → Nǐ chuān zhè jiàn wàitào héshì ma?
- `question_vi` · Chơi bóng xong chỗ nào không thoải mái? → Bạn mặc chiếc áo khoác này có vừa không?
- `model_zh` · 我的右胳膊有点疼。 → 袖子有点短，我的胳膊比较长。
- `model_pinyin` · Wǒ de yòu gēbo yǒudiǎn téng. → Xiùzi yǒudiǎn duǎn, wǒ de gēbo bǐjiào cháng.
- `model_vi` · Cánh tay phải của tôi hơi đau. → Tay áo hơi ngắn vì cánh tay tôi khá dài.

Thay đau cánh tay đã có bằng mô tả độ dài tay áo khi thử đồ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-021 · v_hsk25_1628 · 森林 · FIXED

Bài 64 · Hỏi cảnh vật quanh công viên

那个公园后面有什么？ Nà ge gōngyuán hòumian yǒu shénme? — Phía sau công viên đó có gì?

公园后面有一片森林。 Gōngyuán hòumian yǒu yí piàn sēnlín. — Phía sau công viên có một khu rừng.

- `new_context_vi` · Kể nơi đi dạo → Hỏi cảnh vật quanh công viên
- `question_zh` · 那个公园除了湖还有什么？ → 那个公园后面有什么？
- `question_pinyin` · Nàge gōngyuán chúle hú hái yǒu shénme? → Nà ge gōngyuán hòumian yǒu shénme?
- `question_vi` · Công viên đó ngoài hồ còn có gì? → Phía sau công viên đó có gì?

Hỏi địa điểm phía sau công viên cho khớp câu đáp, tránh suy ra rừng thuộc công viên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-022 · v_hsk25_1852 · 眼镜 · FIXED

Bài 32 · Giải thích khi đọc sách

你怎么把书拿得这么近？ Nǐ zěnme bǎ shū ná de zhème jìn? — Sao bạn cầm sách gần thế?

我的眼镜坏了，得换一副。 Wǒ de yǎnjìng huài le, děi huàn yí fù. — Kính của tôi hỏng rồi, phải thay cặp khác.

- `question_zh` · 你为什么要去眼镜店？ → 你怎么把书拿得这么近？
- `question_pinyin` · Nǐ wèishénme yào qù yǎnjìngdiàn? → Nǐ zěnme bǎ shū ná de zhème jìn?
- `question_vi` · Sao bạn muốn đến cửa hàng kính? → Sao bạn cầm sách gần thế?
- `model_vi` · Kính tôi hỏng rồi, phải đổi một chiếc khác. → Kính của tôi hỏng rồi, phải thay cặp khác.
- `new_context_vi` · Đi mua kính → Giải thích khi đọc sách

Bỏ 眼镜 khỏi câu hỏi và giữ 得 děi chỉ cần làm gì trong đáp án.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-023 · v_hsk25_1406 · 镜子 · FIXED

Bài 33 · Hỏi vị trí gương

我在哪儿可以整理一下头发？ Wǒ zài nǎr kěyǐ zhěnglǐ yíxià tóufa? — Tôi có thể chỉnh lại tóc ở đâu?

门旁边有一面镜子。 Mén pángbiān yǒu yí miàn jìngzi. — Bên cạnh cửa có một cái gương.

- `qa_indirect` · False → True

Chỉ vị trí gương là cách trả lời gián tiếp có ích cho người muốn sửa tóc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-024 · v_hsk25_1754 · 土 · PASS

Bài 64 · Chăm cây ở ban công

这盆花怎么一直没长大？ Zhè pén huā zěnme yìzhí méi zhǎngdà? — Sao chậu hoa này mãi chưa lớn?

可能是盆里的土不够好。 Kěnéng shì pén lǐ de tǔ búgòu hǎo. — Có thể đất trong chậu không đủ tốt.


可能 giữ ý phỏng đoán, không coi đất là nguyên nhân đã được xác nhận.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-025 · v_hsk25_1441 · 苦 · PASS

Bài 46 · Nói vị cà phê

这杯咖啡喝起来怎么样？ Zhè bēi kāfēi hē qǐlai zěnmeyàng? — Tách cà phê này uống thấy thế nào?

有点苦，我想加点奶。 Yǒudiǎn kǔ, wǒ xiǎng jiā diǎn nǎi. — Hơi đắng, tôi muốn thêm chút sữa.


苦 tả vị đắng của cà phê và giải thích yêu cầu thêm sữa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-026 · v_hsk25_1569 · 起到 · FIXED

Bài 66 · Trao đổi tác dụng bảng nhắc

机器旁边贴那张图有什么用？ Jīqì pángbiān tiē nà zhāng tú yǒu shénme yòng? — Dán hình đó cạnh máy có tác dụng gì?

它能起到提醒的作用。 Tā néng qǐdào tíxǐng de zuòyòng. — Hình đó có thể giúp nhắc nhở mọi người.

- `model_vi` · Nó có thể có tác dụng nhắc nhở. → Hình đó có thể giúp nhắc nhở mọi người.

Rút gọn bản dịch để tránh lặp có thể có, giữ khả năng nhắc nhở.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-027 · v_hsk25_1189 · 翻译 · FIXED

Bài 6 · Đề nghị dịch bản hướng dẫn

这份中文说明，小王能看懂吗？ Zhè fèn Zhōngwén shuōmíng, Xiǎo Wáng néng kàndǒng ma? — Bản hướng dẫn tiếng Trung này, Tiểu Vương đọc hiểu được không?

他还看不懂，我先翻译成越南语吧。 Tā hái kàn bu dǒng, wǒ xiān fānyì chéng Yuènányǔ ba. — Anh ấy chưa đọc hiểu được, để tôi dịch sang tiếng Việt trước.

- `new_context_vi` · Yêu cầu bản dịch chỉ dẫn → Đề nghị dịch bản hướng dẫn

看不懂 có 不 nhẹ, 翻译成 xác định rõ ngôn ngữ đích. Người đáp tự đề nghị, không có ai yêu cầu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-028 · v_hsk25_1715 · 抬 · PASS

Bài 26 · Chuyển một thùng rỗng

这个空箱子怎么放到桌上？ Zhège kōng xiāngzi zěnme fàng dào zhuō shàng? — Đưa thùng rỗng này lên bàn thế nào?

我们一起把它抬上去吧。 Wǒmen yìqǐ bǎ tā tái shàngqu ba. — Chúng ta cùng nhấc nó lên nhé.


抬上去 là cùng nhấc lên vị trí cao hơn, 空 đọc kōng khi nói thùng rỗng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-029 · v_hsk25_1185 · 发出 · PASS

Bài 18 · Thông báo tiếng bất thường

刚才是哪台机器响了？ Gāngcái shì nǎ tái jīqì xiǎng le? — Vừa nãy máy nào kêu vậy?

第二台机器发出了奇怪的声音。 Dì èr tái jīqì fāchū le qíguài de shēngyīn. — Máy thứ hai phát ra tiếng lạ.


发出了奇怪的声音 báo hiện tượng quan sát được, không suy diễn nguyên nhân.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-030 · v_hsk25_1108 · 存 · PASS

Bài 28 · Lưu báo cáo trên máy tính

今天的检查记录放在哪儿了？ Jīntiān de jiǎnchá jìlù fàng zài nǎr le? — Biên bản kiểm tra hôm nay để ở đâu rồi?

我已经存到电脑里了。 Wǒ yǐjīng cún dào diànnǎo lǐ le. — Tôi đã lưu vào máy tính rồi.


存到电脑里 chuyển nghĩa từ gửi tiền sang lưu hồ sơ điện tử.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-031 · v_hsk25_1634 · 稍微 · PASS

Bài 42 · Mô tả lệch màu mẫu

这两个样品的颜色一样吗？ Zhè liǎng ge yàngpǐn de yánsè yíyàng ma? — Màu hai mẫu này giống nhau không?

不完全一样，左边的稍微深一点。 Bù wánquán yíyàng, zuǒbian de shāowēi shēn yìdiǎn. — Không hoàn toàn giống, mẫu bên trái đậm hơn một chút.


稍微深一点 giữ sắc thái lệch màu nhẹ. 一样 đọc yíyàng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-032 · v_hsk25_1820 · 辛苦 · FIXED

Bài 42 · Cảm ơn đồng nghiệp và nhận phần việc còn lại

记录我写好了，剩下的事谁来处理？ Jìlù wǒ xiěhǎo le, shèngxià de shì shéi lái chǔlǐ? — Tôi viết xong biên bản rồi, việc còn lại ai xử lý?

辛苦你了，剩下的事我来处理。 Xīnkǔ nǐ le, shèngxià de shì wǒ lái chǔlǐ. — Bạn vất vả rồi, việc còn lại để tôi xử lý.

- `question_zh` · 今天的记录我全写好了。 → 记录我写好了，剩下的事谁来处理？
- `question_pinyin` · Jīntiān de jìlù wǒ quán xiě hǎo le. → Jìlù wǒ xiěhǎo le, shèngxià de shì shéi lái chǔlǐ?
- `question_vi` · Biên bản hôm nay tôi viết xong hết rồi. → Tôi viết xong biên bản rồi, việc còn lại ai xử lý?
- `new_context_vi` · Cảm ơn đồng nghiệp ca muộn → Cảm ơn đồng nghiệp và nhận phần việc còn lại

Lời dẫn cũ là câu kể và không nói ca muộn. Đổi thành câu hỏi cần người nghe phân công tiếp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-033 · v_hsk25_1596 · 取得 · PASS

Bài 15 · Báo cáo tiến triển dự án

这个月的改善工作怎么样？ Zhège yuè de gǎishàn gōngzuò zěnmeyàng? — Công việc cải tiến tháng này thế nào?

我们取得了一些进步。 Wǒmen qǔdé le yìxiē jìnbù. — Chúng ta đã đạt được một số tiến bộ.


取得进步 diễn đạt kết quả dự án ở mức khái quát không thêm con số.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-034 · v_hsk25_1394 · 禁止 · FIXED

Bài 18 · Đọc nội quy khu vực

牌子上画着一支烟，上面有条红色的斜线，是什么意思？ Páizi shang huàzhe yì zhī yān, shàngmian yǒu tiáo hóngsè de xiéxiàn, shì shénme yìsi? — Trên biển có hình điếu thuốc bị gạch chéo màu đỏ. Biển có nghĩa gì?

这里禁止吸烟。 Zhèlǐ jìnzhǐ xīyān. — Khu vực này cấm hút thuốc.

- `question_zh` · 这张牌子是什么意思？ → 牌子上画着一支烟，上面有条红色的斜线，是什么意思？
- `question_pinyin` · Zhè zhāng páizi shì shénme yìsi? → Páizi shang huàzhe yì zhī yān, shàngmian yǒu tiáo hóngsè de xiéxiàn, shì shénme yìsi?
- `question_vi` · Biển này có nghĩa gì? → Trên biển có hình điếu thuốc bị gạch chéo màu đỏ. Biển có nghĩa gì?

Cung cấp ý nghĩa hình vẽ thay cho biển không có trên màn hình, tạo căn cứ cho câu cấm hút thuốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-035 · v_hsk25_1629 · 商量 · PASS

Bài 11 · Bàn lịch kiểm tra

明天的检查时间定了吗？ Míngtiān de jiǎnchá shíjiān dìng le ma? — Đã chốt giờ kiểm tra ngày mai chưa?

还没有，我们先商量一下吧。 Hái méiyǒu, wǒmen xiān shāngliang yíxià ba. — Chưa, chúng ta bàn bạc trước nhé.


商量一下 là đề nghị cùng bàn trước khi chốt, 量 đọc nhẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-036 · v_hsk25_1360 · 奖金 · PASS

Bài 15 · Hỏi khoản thưởng

这次工厂技能比赛除了证书，还有什么奖励？ Zhè cì gōngchǎng jìnéng bǐsài chúle zhèngshū, hái yǒu shénme jiǎnglì? — Cuộc thi tay nghề của nhà máy lần này ngoài giấy chứng nhận còn phần thưởng gì?

第一名有奖金。 Dì yī míng yǒu jiǎngjīn. — Người đứng nhất có tiền thưởng.


奖金 là tiền thưởng cho người đứng nhất, 第一名 giữ yī ở số thứ tự.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-037 · v_hsk25_1620 · 日期 · FIXED

Bài 2 · Kiểm tra nhãn đóng gói

标签上看不出产品是哪天生产的，少了什么？ Biāoqiān shang kàn bu chū chǎnpǐn shì nǎ tiān shēngchǎn de, shǎo le shénme? — Nhìn nhãn không biết sản phẩm được làm vào ngày nào. Nhãn thiếu thông tin gì?

少了生产日期。 Shǎo le shēngchǎn rìqī. — Thiếu ngày sản xuất.

- `question_zh` · 这个标签还少了什么？ → 标签上看不出产品是哪天生产的，少了什么？
- `question_pinyin` · Zhège biāoqiān hái shǎo le shénme? → Biāoqiān shang kàn bu chū chǎnpǐn shì nǎ tiān shēngchǎn de, shǎo le shénme?
- `question_vi` · Nhãn này còn thiếu gì? → Nhìn nhãn không biết sản phẩm được làm vào ngày nào. Nhãn thiếu thông tin gì?

Thêm gợi ý thông tin thời điểm làm ra sản phẩm để xác định mục còn thiếu ngay khi nghe.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-038 · v_hsk25_1134 · 单位 · FIXED

Bài 28 · Kiểm tra đơn vị trong bảng

这张表里写的五是五克还是五千克？ Zhè zhāng biǎo lǐ xiě de wǔ shì wǔ kè háishi wǔ qiānkè? — Số 5 trong bảng này là 5 gam hay 5 kilôgam?

单位是千克，不是克。 Dānwèi shì qiānkè, bú shì kè. — Đơn vị là kilôgam, không phải gam.

- `question_zh` · 表上写的是五，五什么？ → 这张表里写的五是五克还是五千克？
- `question_pinyin` · Biǎo shàng xiě de shì wǔ, wǔ shénme? → Zhè zhāng biǎo lǐ xiě de wǔ shì wǔ kè háishi wǔ qiānkè?
- `question_vi` · Trên bảng ghi số năm, năm gì? → Số 5 trong bảng này là 5 gam hay 5 kilôgam?

Làm rõ hai đơn vị có thể nhầm trong câu hỏi thay cho cụm 五什么 không đủ bối cảnh.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-039 · v_hsk25_1952 · 指出 · FIXED

Bài 18 · Nêu vấn đề trong báo cáo tại cuộc họp

你看出报告里的问题了吗？ Nǐ kànchū bàogào lǐ de wèntí le ma? — Bạn nhận ra vấn đề trong báo cáo chưa?

看出来了，我已经在会上指出了这个问题。 Kànchūlai le, wǒ yǐjīng zài huì shàng zhǐchū le zhège wèntí. — Nhận ra rồi, tôi đã chỉ ra vấn đề này trong cuộc họp.

- `new_context_vi` · Cảm ơn góp ý báo cáo → Nêu vấn đề trong báo cáo tại cuộc họp

Không có lời cảm ơn trong cặp thoại. Tiêu đề mới khớp hành động chỉ ra vấn đề.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-040 · v_hsk25_1362 · 降 · FIXED

Bài 65 · So sánh số sản phẩm không đạt

今天的不合格品比昨天多吗？ Jīntiān de bù hégé pǐn bǐ zuótiān duō ma? — Hôm nay có nhiều sản phẩm không đạt hơn hôm qua không?

没有，不合格品的数量降了一些。 Méiyǒu, bù hégé pǐn de shùliàng jiàng le yìxiē. — Không, số sản phẩm không đạt đã giảm một chút.

- `new_context_vi` · Mô tả thay đổi số lỗi → So sánh số sản phẩm không đạt
- `question_vi` · Hàng không đạt hôm nay nhiều hơn hôm qua không? → Hôm nay có nhiều sản phẩm không đạt hơn hôm qua không?
- `model_vi` · Không, số hàng không đạt đã giảm một ít. → Không, số sản phẩm không đạt đã giảm một chút.

Số sản phẩm không đạt khác số lỗi. Thống nhất cách gọi, giữ phân biệt số lượng và tỷ lệ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-041 · v_hsk25_1899 · 预习 · PASS

Bài 20 · Chuẩn bị bài trước lớp

明天要学新课，今晚你准备做什么？ Míngtiān yào xué xīn kè, jīnwǎn nǐ zhǔnbèi zuò shénme? — Ngày mai học bài mới, tối nay bạn định làm gì?

我先预习一下新课。 Wǒ xiān yùxí yíxià xīn kè. — Tôi xem trước bài mới.


预习 dùng đúng cho việc xem bài mới trước khi đến lớp. 一下 đọc yíxià.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-042 · v_hsk25_1423 · 考生 · PASS

Bài 14 · Hiểu thông báo phòng thi

考试开始前，谁需要到教室门口集合？ Kǎoshì kāishǐ qián, shéi xūyào dào jiàoshì ménkǒu jíhé? — Trước khi thi, ai cần tập trung ở cửa lớp?

所有考生都要先集合。 Suǒyǒu kǎoshēng dōu yào xiān jíhé. — Tất cả thí sinh phải tập trung trước.


所有考生 diễn đạt đầy đủ phạm vi đối tượng được yêu cầu tập trung.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-043 · v_hsk25_1799 · 线上 · FIXED

Bài 69 · Hỏi hình thức phỏng vấn

面试那天我在外地，怎么办？ Miànshì nà tiān wǒ zài wàidì, zěnme bàn? — Hôm phỏng vấn tôi ở xa, phải làm sao?

可以安排线上面试。 Kěyǐ ānpái xiànshàng miànshì. — Có thể sắp xếp phỏng vấn trực tuyến.

- `new_context_vi` · Chọn cách học từ xa → Hỏi hình thức phỏng vấn
- `question_zh` · 你离学校太远，怎么上这门课？ → 面试那天我在外地，怎么办？
- `question_pinyin` · Nǐ lí xuéxiào tài yuǎn, zěnme shàng zhè mén kè? → Miànshì nà tiān wǒ zài wàidì, zěnme bàn?
- `question_vi` · Bạn ở xa trường quá, học môn này bằng cách nào? → Hôm phỏng vấn tôi ở xa, phải làm sao?
- `model_zh` · 我可以在线上学习。 → 可以安排线上面试。
- `model_pinyin` · Wǒ kěyǐ zài xiànshàng xuéxí. → Kěyǐ ānpái xiànshàng miànshì.
- `model_vi` · Tôi có thể học trực tuyến. → Có thể sắp xếp phỏng vấn trực tuyến.
- `usage_note_vi` · 线上 đối lập 线下, thường nói 线上学习. → 线上面试 là phỏng vấn trực tuyến. 线上 đứng trước danh từ hoạt động.

Thay học trực tuyến đã có bằng phỏng vấn từ xa, giữ ý 线上.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-044 · v_hsk25_1800 · 线下 · FIXED

Bài 69 · Xác định hình thức triển lãm

这次展览在网上就能看吗？ Zhè cì zhǎnlǎn zài wǎng shang jiù néng kàn ma? — Triển lãm này chỉ cần lên mạng là xem được à?

不能，这是线下展览，得去现场。 Bù néng, zhè shì xiànxià zhǎnlǎn, děi qù xiànchǎng. — Không, triển lãm này tổ chức trực tiếp nên phải đến tận nơi.

- `new_context_vi` · Phân biệt khóa trực tiếp → Xác định hình thức triển lãm
- `question_zh` · 这次口语课可以在家上吗？ → 这次展览在网上就能看吗？
- `question_pinyin` · Zhè cì kǒuyǔ kè kěyǐ zài jiā shàng ma? → Zhè cì zhǎnlǎn zài wǎng shang jiù néng kàn ma?
- `question_vi` · Lớp khẩu ngữ lần này có thể học ở nhà không? → Triển lãm này chỉ cần lên mạng là xem được à?
- `model_zh` · 不行，这是线下的课，得去教室。 → 不能，这是线下展览，得去现场。
- `model_pinyin` · Bù xíng, zhè shì xiànxià de kè, děi qù jiàoshì. → Bù néng, zhè shì xiànxià zhǎnlǎn, děi qù xiànchǎng.
- `model_vi` · Không được, đây là lớp học trực tiếp, phải đến phòng học. → Không, triển lãm này tổ chức trực tiếp nên phải đến tận nơi.
- `usage_note_vi` · 线下 khóa trực tiếp; không nói về kết nối mạng thiết bị. → 线下展览 là triển lãm tổ chức tại địa điểm thực tế, đối lập với 线上展览.

Đổi lớp học trực tiếp sang triển lãm tổ chức tại chỗ, tránh lặp bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-045 · v_hsk25_1280 · 国际 · FIXED

Bài 70 · Hiểu tên sự kiện giao lưu

这次活动只有本地学生参加吗？ Zhè cì huódòng zhǐyǒu běndì xuéshēng cānjiā ma? — Hoạt động này chỉ có học sinh địa phương tham gia à?

不是，这是一次国际交流活动。 Bú shì, zhè shì yí cì guójì jiāoliú huódòng. — Không, đây là một hoạt động giao lưu quốc tế.

- `question_pinyin` · Zhè cì huódòng zhǐyǒu běndì xuésheng cānjiā ma? → Zhè cì huódòng zhǐyǒu běndì xuéshēng cānjiā ma?

Thống nhất 学生 đọc xuéshēng. Trả lời quốc tế có phủ định giới hạn chỉ học sinh địa phương.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-046 · v_hsk25_1081 · 诚实 · PASS

Bài 24 · Giải thích nhận xét nhân vật

你为什么相信他？ Nǐ wèishénme xiāngxìn tā? — Vì sao bạn tin anh ấy?

因为他很诚实，从不说假话。 Yīnwèi tā hěn chéngshí, cóng bù shuō jiǎhuà. — Vì anh ấy rất thành thật, không bao giờ nói dối.


从不说假话 cung cấp căn cứ cho nhận xét 诚实, giữ trọn phủ định.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-047 · v_hsk25_1142 · 到来 · PASS

Bài 58 · Mô tả sự chuyển mùa

春天快到了，你有什么感觉？ Chūntiān kuài dào le, nǐ yǒu shénme gǎnjué? — Mùa xuân sắp tới, bạn cảm thấy thế nào?

我很期待春天的到来。 Wǒ hěn qīdài chūntiān de dàolái. — Tôi rất mong mùa xuân đến.


期待春天的到来 chuyển sang sự kiện mùa xuân tới, tự nhiên với cấu trúc danh từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-048 · v_hsk25_1536 · 年龄 · PASS

Bài 25 · Hỏi thông tin đăng ký lớp

报名时除了姓名，还要填什么？ Bàomíng shí chúle xìngmíng, hái yào tián shénme? — Khi đăng ký ngoài họ tên còn phải điền gì?

还需要填年龄。 Hái xūyào tián niánlíng. — Còn cần điền tuổi.


填年龄 xác định trường thông tin cần khai khi đăng ký. 龄 đọc líng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-049 · v_hsk25_1527 · 男性 · FIXED

Bài 61 · Đọc số liệu giả định

参加调查的学生中，男生有三十人，女生有二十人，哪一方更多？ Cānjiā diàochá de xuéshēng zhōng, nánshēng yǒu sānshí rén, nǚshēng yǒu èrshí rén, nǎ yì fāng gèng duō? — Trong số học sinh tham gia khảo sát có ba mươi nam và hai mươi nữ. Nhóm nào đông hơn?

参加调查的人中，男性比较多。 Cānjiā diàochá de rén zhōng, nánxìng bǐjiào duō. — Trong những người tham gia khảo sát, nam giới nhiều hơn.

- `question_zh` · 这份调查里，男生多还是女生多？ → 参加调查的学生中，男生有三十人，女生有二十人，哪一方更多？
- `question_pinyin` · Zhè fèn diàochá lǐ, nánshēng duō háishi nǚshēng duō? → Cānjiā diàochá de xuéshēng zhōng, nánshēng yǒu sānshí rén, nǚshēng yǒu èrshí rén, nǎ yì fāng gèng duō?
- `question_vi` · Trong khảo sát này, nam hay nữ nhiều hơn? → Trong số học sinh tham gia khảo sát có ba mươi nam và hai mươi nữ. Nhóm nào đông hơn?

Cung cấp số liệu giả định ngay trong lời hỏi, xác định đối tượng học sinh và không suy rộng ngoài mẫu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B09-050 · v_hsk25_1127 · 大赛 · FIXED

Bài 15 · Hỏi về hoạt động luyện nói

下个月学校有什么活动可以锻炼口语？ Xià ge yuè xuéxiào yǒu shénme huódòng kěyǐ duànliàn kǒuyǔ? — Tháng tới ở trường có hoạt động nào để luyện nói?

学校要举办汉语演讲大赛。 Xuéxiào yào jǔbàn Hànyǔ yǎnjiǎng dàsài. — Trường sẽ tổ chức cuộc thi hùng biện tiếng Trung quy mô lớn.

- `new_context_vi` · Đọc thông báo trường → Hỏi về hoạt động luyện nói
- `question_zh` · 学校下周有什么体育活动？ → 下个月学校有什么活动可以锻炼口语？
- `question_pinyin` · Xuéxiào xià zhōu yǒu shénme tǐyù huódòng? → Xià ge yuè xuéxiào yǒu shénme huódòng kěyǐ duànliàn kǒuyǔ?
- `question_vi` · Trường tuần tới có hoạt động thể thao gì? → Tháng tới ở trường có hoạt động nào để luyện nói?
- `model_zh` · 学校要举办篮球大赛。 → 学校要举办汉语演讲大赛。
- `model_pinyin` · Xuéxiào yào jǔbàn lánqiú dàsài. → Xuéxiào yào jǔbàn Hànyǔ yǎnjiǎng dàsài.
- `model_vi` · Trường sẽ tổ chức giải bóng rổ lớn. → Trường sẽ tổ chức cuộc thi hùng biện tiếng Trung quy mô lớn.

Đổi giải thể thao của trường sang thi diễn thuyết để phân biệt ngữ cảnh gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 10 · 50 mục

### D02-B10-001 · v_hsk25_1602 · 全身 · PASS

Bài 26 · Cảm giác sau vận động

爬完山以后你觉得怎么样？ Pá wán shān yǐhòu nǐ juéde zěnmeyàng? — Leo núi xong bạn thấy thế nào?

我全身都酸疼。 Wǒ quánshēn dōu suānténg. — Tôi đau nhức khắp người.


全身都 diễn đạt cơn đau khắp người sau leo núi, khác ra mồ hôi khi tập.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-002 · v_hsk25_1235 · 钢琴 · FIXED

Bài 31 · Hỏi nhạc cụ em gái biết chơi

你妹妹会弹什么乐器？ Nǐ mèimei huì tán shénme yuèqì? — Em gái bạn biết chơi nhạc cụ gì?

她会弹钢琴。 Tā huì tán gāngqín. — Em ấy biết chơi piano.

- `new_context_vi` · Hỏi nhạc cụ yêu thích → Hỏi nhạc cụ em gái biết chơi
- `usage_note_vi` · 弹钢琴 tán; không đọc dàn. → Trong 弹钢琴 (chơi đàn piano), 弹 đọc là tán.

Câu hỏi hỏi kỹ năng chứ không hỏi sở thích. Làm rõ cách đọc 弹 khi chơi đàn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-003 · v_hsk25_1486 · 流行 · PASS

Bài 68 · Nói về kiểu quần áo

今年大家喜欢穿什么样的衣服？ Jīnnián dàjiā xǐhuan chuān shénme yàng de yīfu? — Năm nay mọi người thích mặc quần áo kiểu gì?

听说今年很流行宽松的衣服。 Tīngshuō jīnnián hěn liúxíng kuānsōng de yīfu. — Nghe nói năm nay quần áo rộng rãi rất thịnh hành.


Thời trang dùng 流行 đúng với xu hướng trong năm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-004 · v_hsk25_1170 · 度假 · FIXED

Bài 23 · Hỏi kế hoạch nghỉ phép

你打算怎么过这几天假期？ Nǐ dǎsuàn zěnme guò zhè jǐ tiān jiàqī? — Bạn định làm gì trong mấy ngày nghỉ này?

我打算去海边度假。 Wǒ dǎsuàn qù hǎibiān dùjià. — Tôi định đi nghỉ ở bờ biển.

- `question_vi` · Bạn định nghỉ mấy ngày này thế nào? → Bạn định làm gì trong mấy ngày nghỉ này?

Sửa câu hỏi Việt để diễn đạt cách tận hưởng kỳ nghỉ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-005 · v_hsk25_1365 · 降落 · PASS

Bài 13 · Đón người thân ở sân bay

你姐姐的飞机到了吗？ Nǐ jiějie de fēijī dào le ma? — Máy bay của chị bạn tới chưa?

到了，刚刚降落。 Dào le, gānggāng jiàngluò. — Tới rồi, vừa hạ cánh.


刚刚降落 trả lời được câu hỏi máy bay đã đến hay chưa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-006 · v_hsk25_1582 · 巧 · PASS

Bài 63 · Bất ngờ gặp bạn

你也住在这个小区吗？ Nǐ yě zhù zài zhège xiǎoqū ma? — Bạn cũng sống ở khu này à?

对，真巧！我就住在三号楼。 Duì, zhēn qiǎo! Wǒ jiù zhù zài sān hào lóu. — Đúng, trùng hợp thật! Tôi ở ngay tòa số ba.


真巧 diễn tả tình cờ ở cùng khu nhà, không phải sự khéo léo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-007 · v_hsk25_1251 · 功夫 · PASS

Bài 46 · Nói về luyện võ

你哥哥平时练什么运动？ Nǐ gēge píngshí liàn shénme yùndòng? — Anh trai bạn thường tập môn thể thao gì?

他在学中国功夫。 Tā zài xué Zhōngguó gōngfu. — Anh ấy đang học võ thuật Trung Quốc.


中国功夫 chỉ võ thuật, mở rộng nghĩa so với kỹ năng nấu ăn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-008 · v_hsk25_1619 · 日记 · FIXED

Bài 65 · Ghi lại kỷ niệm du lịch

旅行的时候，你怎么记录每天的经历？ Lǚxíng de shíhou, nǐ zěnme jìlù měitiān de jīnglì? — Khi đi du lịch, bạn ghi lại trải nghiệm mỗi ngày bằng cách nào?

我每天都写一篇日记。 Wǒ měitiān dōu xiě yì piān rìjì. — Ngày nào tôi cũng viết một bài nhật ký.

- `new_context_vi` · Thói quen trước khi ngủ → Ghi lại kỷ niệm du lịch
- `question_zh` · 你每天睡觉前做什么？ → 旅行的时候，你怎么记录每天的经历？
- `question_pinyin` · Nǐ měitiān shuìjiào qián zuò shénme? → Lǚxíng de shíhou, nǐ zěnme jìlù měitiān de jīnglì?
- `question_vi` · Mỗi ngày trước khi ngủ bạn làm gì? → Khi đi du lịch, bạn ghi lại trải nghiệm mỗi ngày bằng cách nào?
- `model_zh` · 我喜欢写几句日记。 → 我每天都写一篇日记。
- `model_pinyin` · Wǒ xǐhuan xiě jǐ jù rìjì. → Wǒ měitiān dōu xiě yì piān rìjì.
- `model_vi` · Tôi thích viết vài câu nhật ký. → Ngày nào tôi cũng viết một bài nhật ký.

Đổi tình huống viết trước khi ngủ vốn trùng bài gốc sang ghi lại chuyến đi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-009 · v_hsk25_1826 · 星星 · FIXED

Bài 65 · Trang trí thiệp sinh nhật

你在生日卡上画了什么？ Nǐ zài shēngrìkǎ shàng huà le shénme? — Bạn đã vẽ gì lên thiệp sinh nhật?

我画了三颗星星。 Wǒ huà le sān kē xīngxing. — Tôi vẽ ba ngôi sao.

- `new_context_vi` · Ngắm bầu trời buổi tối → Trang trí thiệp sinh nhật
- `question_zh` · 今晚的天空好看吗？ → 你在生日卡上画了什么？
- `question_pinyin` · Jīnwǎn de tiānkōng hǎokàn ma? → Nǐ zài shēngrìkǎ shàng huà le shénme?
- `question_vi` · Bầu trời tối nay đẹp không? → Bạn đã vẽ gì lên thiệp sinh nhật?
- `model_zh` · 好看，天上有很多星星。 → 我画了三颗星星。
- `model_pinyin` · Hǎokàn, tiānshang yǒu hěn duō xīngxing. → Wǒ huà le sān kē xīngxing.
- `model_vi` · Đẹp, trên trời có rất nhiều sao. → Tôi vẽ ba ngôi sao.

Đổi sang hình ngôi sao trên thiệp để tách khỏi ngắm sao buổi tối ở bài cũ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-010 · v_hsk25_1125 · 大夫 · PASS

Bài 42 · Hỏi người đã đi khám

你今天去哪儿了？ Nǐ jīntiān qù nǎr le? — Hôm nay bạn đi đâu vậy?

我去医院看大夫了。 Wǒ qù yīyuàn kàn dàifu le. — Tôi đến bệnh viện gặp bác sĩ.


看大夫 dùng dàifu đúng nghĩa đi khám, 哪儿 đọc liền.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-011 · v_hsk25_1591 · 球队 · PASS

Bài 15 · Nói đội bóng yêu thích

你最支持哪支足球队？ Nǐ zuì zhīchí nǎ zhī zúqiúduì? — Bạn ủng hộ đội bóng đá nào nhất?

我一直支持家乡的球队。 Wǒ yìzhí zhīchí jiāxiāng de qiúduì. — Tôi luôn ủng hộ đội bóng quê nhà.


支 là lượng từ cho đội bóng, trọng tâm là ủng hộ đội quê nhà.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-012 · v_hsk25_1175 · 对面 · PASS

Bài 18 · Tìm hiệu thuốc

药店离我们远吗？ Yàodiàn lí wǒmen yuǎn ma? — Hiệu thuốc cách chúng ta xa không?

不远，就在银行对面。 Bù yuǎn, jiù zài yínháng duìmiàn. — Không xa, ngay đối diện ngân hàng.


Câu phủ định ngắn rồi nêu mốc đối diện ngân hàng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-013 · v_hsk25_1552 · 脾气 · PASS

Bài 24 · Nói tính khí người quen

你觉得新邻居好相处吗？ Nǐ juéde xīn línjū hǎo xiāngchǔ ma? — Bạn thấy hàng xóm mới dễ gần không?

挺好相处的，他脾气很好。 Tǐng hǎo xiāngchǔ de, tā píqi hěn hǎo. — Khá dễ gần, tính khí anh ấy rất tốt.


脾气很好 giải thích tại sao dễ hòa hợp với hàng xóm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-014 · v_hsk25_1831 · 性格 · PASS

Bài 25 · Miêu tả tính cách bản thân

你喜欢热闹还是安静？ Nǐ xǐhuan rènao háishi ānjìng? — Bạn thích náo nhiệt hay yên tĩnh?

我性格比较安静，喜欢一个人看书。 Wǒ xìnggé bǐjiào ānjìng, xǐhuan yí ge rén kànshū. — Tính tôi khá trầm, thích đọc sách một mình.


性格比较安静 dẫn tới sở thích đọc một mình, câu đáp không cần lặp lựa chọn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-015 · v_hsk25_1693 · 树林 · PASS

Bài 19 · Chọn chỗ đi dạo

湖边有没有阴凉的地方？ Húbiān yǒu méiyǒu yīnliáng de dìfang? — Bên hồ có chỗ nào râm mát không?

有，湖边有一片小树林。 Yǒu, húbiān yǒu yí piàn xiǎo shùlín. — Có, bên hồ có một khu rừng nhỏ.


一片小树林 gợi nơi có bóng râm để trả lời câu hỏi bên hồ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-016 · v_hsk25_1424 · 棵 · FIXED

Bài 19 · Báo số cây lớp đã trồng

今天你们班在学校种了多少树？ Jīntiān nǐmen bān zài xuéxiào zhòng le duōshao shù? — Hôm nay lớp bạn trồng bao nhiêu cây ở trường?

种了三棵树。 Zhòng le sān kē shù. — Trồng ba cây.

- `new_context_vi` · Kể số cây trong sân → Báo số cây lớp đã trồng
- `question_zh` · 你家院子里种了多少棵树？ → 今天你们班在学校种了多少树？
- `question_pinyin` · Nǐ jiā yuànzi lǐ zhòng le duōshao kē shù? → Jīntiān nǐmen bān zài xuéxiào zhòng le duōshao shù?
- `question_vi` · Nhà bạn trồng bao nhiêu cây trong sân? → Hôm nay lớp bạn trồng bao nhiêu cây ở trường?

Đổi từ cây trong sân nhà sang trồng cây ở trường. Để người học tự chọn lượng từ 棵.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-017 · v_hsk25_1418 · 剧院 · PASS

Bài 17 · Hẹn đi xem biểu diễn

今晚我们在哪儿看演出？ Jīnwǎn wǒmen zài nǎr kàn yǎnchū? — Tối nay chúng ta xem biểu diễn ở đâu?

在市中心的大剧院。 Zài shì zhōngxīn de dà jùyuàn. — Ở nhà hát lớn tại trung tâm thành phố.


剧院 là địa điểm xem biểu diễn, 在 trả lời câu hỏi nơi chốn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-018 · v_hsk25_1225 · 感动 · FIXED

Bài 43 · Bày tỏ cảm xúc

收到朋友亲手做的礼物，你感觉怎么样？ Shōudào péngyou qīnshǒu zuò de lǐwù, nǐ gǎnjué zěnmeyàng? — Bạn cảm thấy thế nào khi nhận món quà do một người bạn tự tay làm?

我特别感动。 Wǒ tèbié gǎndòng. — Tôi vô cùng cảm động.

- `question_vi` · Nhận món quà bạn tự tay làm, bạn cảm thấy thế nào? → Bạn cảm thấy thế nào khi nhận món quà do một người bạn tự tay làm?
- `usage_note_vi` · 人很感动; 令人感动 làm người khác cảm động. → 我很感动 nghĩa là tôi rất cảm động. 令人感动 diễn tả điều làm người khác cảm động.

Phân biệt người tặng quà với người được hỏi trong bản dịch Việt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-019 · v_hsk25_1525 · 难受 · PASS

Bài 2 · Kể tình trạng sau đi xe

你下车后感觉怎么样？ Nǐ xiàchē hòu gǎnjué zěnmeyàng? — Xuống xe rồi bạn thấy thế nào?

我还是有点难受，想休息一下。 Wǒ háishi yǒudiǎn nánshòu, xiǎng xiūxi yíxià. — Tôi vẫn hơi khó chịu, muốn nghỉ một chút.


还是 giữ sắc thái vẫn còn khó chịu sau khi xuống xe.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-020 · v_hsk25_1712 · 孙子 · FIXED

Bài 19 · Hỏi người trong ảnh gia đình

照片上那个小男孩是谁？ Zhàopiàn shàng nàge xiǎo nánhái shì shéi? — Cậu bé trong ảnh là ai?

是我孙子，我儿子的孩子。 Shì wǒ sūnzi, wǒ érzi de háizi. — Đó là cháu trai bên nội của tôi, con của con trai tôi.

- `model_vi` · Là cháu nội trai tôi, con của con trai tôi. → Đó là cháu trai bên nội của tôi, con của con trai tôi.
- `usage_note_vi` · 孙子 thường chỉ cháu nội trai, không nhầm 外孙. → 孙子 là cháu trai bên nội. 外孙 là cháu trai bên ngoại.

Làm rõ quan hệ bên nội và sắp xếp từ tiếng Việt tự nhiên hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-021 · v_hsk25_1706 · 酸 · PASS

Bài 16 · Nếm trái cây

你买的橘子甜吗？ Nǐ mǎi de júzi tián ma? — Quýt bạn mua có ngọt không?

不太甜，还有点酸。 Bú tài tián, hái yǒudiǎn suān. — Không ngọt lắm, còn hơi chua.


不太甜 và 有点酸 cùng chỉ mức độ nhẹ, đúng vị quýt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-022 · v_hsk25_1284 · 害羞 · FIXED

Bài 25 · Ngại biểu diễn trước đám đông

你为什么不敢在大家面前唱歌？ Nǐ wèishénme bù gǎn zài dàjiā miànqián chànggē? — Sao bạn không dám hát trước mọi người?

因为我有点害羞。 Yīnwèi wǒ yǒudiǎn hàixiū. — Vì tôi hơi ngại.

- `new_context_vi` · Hỏi vì sao ngại nói → Ngại biểu diễn trước đám đông

Sửa mô tả ngại nói thành ngại hát đúng động tác trong câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-023 · v_hsk25_1465 · 力气 · FIXED

Bài 26 · Nói lý do cần nghỉ

你怎么不继续搬东西了？ Nǐ zěnme bú jìxù bān dōngxi le? — Sao bạn không chuyển đồ tiếp nữa?

我没力气了，想休息一会儿。 Wǒ méi lìqi le, xiǎng xiūxi yíhuìr. — Tôi chẳng còn sức nữa, muốn nghỉ một lát.

- `question_pinyin` · Nǐ zěnme bù jìxù bān dōngxi le? → Nǐ zěnme bú jìxù bān dōngxi le?
- `model_vi` · Tôi hết sức rồi, muốn nghỉ một lát. → Tôi chẳng còn sức nữa, muốn nghỉ một lát.
- `usage_note_vi` · 没力气 hết sức; 力气 nói sức lực. → 没力气了 là không còn sức nữa. 力气 chỉ sức lực.

不 trước 继 thanh bốn phải đọc bú. Làm rõ sắc thái cạn sức.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-024 · v_hsk25_1759 · 袜子 · PASS

Bài 21 · Mua tất

你还需要买什么衣物？ Nǐ hái xūyào mǎi shénme yīwù? — Bạn còn cần mua đồ mặc gì?

我想买两双袜子。 Wǒ xiǎng mǎi liǎng shuāng wàzi. — Tôi muốn mua hai đôi tất.


两双袜子 đúng số đôi tất cần mua và âm nhẹ zi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-025 · v_hsk25_1107 · 村 · FIXED

Bài 19 · Hỏi nơi ở của ông bà nội

你爷爷奶奶住在城里吗？ Nǐ yéye nǎinai zhù zài chéng lǐ ma? — Ông bà nội bạn sống trong thành phố à?

不，他们住在一个小村里。 Bù, tāmen zhù zài yí ge xiǎo cūn lǐ. — Không, ông bà sống trong một ngôi làng nhỏ.

- `new_context_vi` · Hỏi quê ông bà → Hỏi nơi ở của ông bà nội
- `question_vi` · Ông bà bạn sống trong thành phố à? → Ông bà nội bạn sống trong thành phố à?
- `model_vi` · Không, họ sống trong một ngôi làng nhỏ. → Không, ông bà sống trong một ngôi làng nhỏ.

Câu hỏi về nơi cư trú của ông bà nội, không hỏi quê quán.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-026 · v_hsk25_1275 · 广播 · FIXED

Bài 13 · Hỏi thông báo trong nhà máy

刚才车间里怎么突然有声音？ Gāngcái chējiān lǐ zěnme tūrán yǒu shēngyīn? — Sao vừa nãy trong xưởng đột nhiên có tiếng?

是厂里的广播，正在通知大家开会。 Shì chǎng lǐ de guǎngbō, zhèngzài tōngzhī dàjiā kāihuì. — Đó là tiếng loa của nhà máy đang thông báo cho mọi người đi họp.

- `model_zh` · 那是工厂广播，正在通知开会。 → 是厂里的广播，正在通知大家开会。
- `model_pinyin` · Nà shì gōngchǎng guǎngbō, zhèngzài tōngzhī kāihuì. → Shì chǎng lǐ de guǎngbō, zhèngzài tōngzhī dàjiā kāihuì.
- `model_vi` · Đó là loa phát thanh nhà máy, đang thông báo họp. → Đó là tiếng loa của nhà máy đang thông báo cho mọi người đi họp.

Làm rõ âm thanh phát qua loa và thông báo về cuộc họp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-027 · v_hsk25_1805 · 相互 · PASS

Bài 24 · Hợp tác giữa các nhóm

两个小组怎样才能配合好？ Liǎng ge xiǎozǔ zěnyàng cái néng pèihé hǎo? — Hai nhóm làm sao mới phối hợp tốt?

大家要相互沟通，及时说出问题。 Dàjiā yào xiānghù gōutōng, jíshí shuōchū wèntí. — Mọi người cần trao đổi với nhau, kịp thời nói rõ vấn đề.


相互沟通 khớp yêu cầu phối hợp giữa hai nhóm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-028 · v_hsk25_1661 · 食品 · PASS

Bài 8 · Kiểm tra nhãn hàng

这批商品是什么类型的？ Zhè pī shāngpǐn shì shénme lèixíng de? — Lô hàng này thuộc loại gì?

是食品，需要核对保质期。 Shì shípǐn, xūyào héduì bǎozhìqī. — Là thực phẩm, cần đối chiếu hạn sử dụng.


Phân loại 食品 dẫn tới việc kiểm hạn sử dụng trên nhãn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-029 · v_hsk25_1623 · 入口 · FIXED

Bài 76 · Chỉ lối vào khu làm việc

新员工从哪里进入办公楼？ Xīn yuángōng cóng nǎlǐ jìnrù bàngōnglóu? — Nhân viên mới vào tòa nhà văn phòng bằng lối nào?

从左边的入口进去。 Cóng zuǒbian de rùkǒu jìnqu. — Đi theo lối vào bên trái.

- `question_vi` · Nhân viên mới vào tòa văn phòng từ đâu? → Nhân viên mới vào tòa nhà văn phòng bằng lối nào?
- `model_vi` · Đi vào từ lối vào bên trái. → Đi theo lối vào bên trái.
- `usage_note_vi` · 入口 lối vào, cũng có nghĩa nhập khẩu trong một số ngữ cảnh. → 入口 là lối vào. Lối ra là 出口.

Dùng cặp từ chỉ lối đi và bỏ diễn giải về nhập khẩu dễ gây nhầm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-030 · v_hsk25_1917 · 暂停 · PASS

Bài 18 · Báo thay đổi lịch cuộc họp

会议为什么中途停下来了？ Huìyì wèishénme zhōngtú tíng xiàlai le? — Sao cuộc họp dừng giữa chừng?

大家要核对数据，所以暂停十分钟。 Dàjiā yào héduì shùjù, suǒyǐ zàntíng shí fēnzhōng. — Mọi người cần đối chiếu dữ liệu, nên tạm dừng mười phút.


暂停十分钟 chỉ thời gian ngừng ngắn để đối chiếu dữ liệu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-031 · v_hsk25_1550 · 批评 · FIXED

Bài 24 · Nhận góp ý từ cấp trên

你漏写了一项数据，主管怎么说？ Nǐ lòu xiě le yí xiàng shùjù, zhǔguǎn zěnme shuō? — Bạn ghi sót một mục dữ liệu, quản lý nói gì?

他批评了我，让我重新核对。 Tā pīpíng le wǒ, ràng wǒ chóngxīn héduì. — Anh ấy phê bình tôi, bảo tôi đối chiếu lại.

- `question_zh` · 你漏写记录以后，主管怎么说？ → 你漏写了一项数据，主管怎么说？
- `question_pinyin` · Nǐ lòu xiě jìlù yǐhòu, zhǔguǎn zěnme shuō? → Nǐ lòu xiě le yí xiàng shùjù, zhǔguǎn zěnme shuō?
- `question_vi` · Sau khi bạn ghi thiếu biên bản, quản lý nói thế nào? → Bạn ghi sót một mục dữ liệu, quản lý nói gì?

Nêu rõ bỏ sót một mục trong bản ghi, tránh dịch thành ghi thiếu cả biên bản.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-032 · v_hsk25_1358 · 将要 · FIXED

Bài 13 · Thông báo khách đến thăm

客户什么时候到工厂？ Kèhù shénme shíhou dào gōngchǎng? — Khi nào khách hàng tới nhà máy?

明天上午，客户将要来厂参观。 Míngtiān shàngwǔ, kèhù jiāngyào lái chǎng cānguān. — Sáng mai khách hàng sẽ đến tham quan nhà máy.

- `model_zh` · 客户将要在明天上午到厂参观。 → 明天上午，客户将要来厂参观。
- `model_pinyin` · Kèhù jiāngyào zài míngtiān shàngwǔ dào chǎng cānguān. → Míngtiān shàngwǔ, kèhù jiāngyào lái chǎng cānguān.
- `model_vi` · Khách hàng sẽ đến nhà máy tham quan vào sáng mai. → Sáng mai khách hàng sẽ đến tham quan nhà máy.

Đưa thời gian lên đầu câu thông báo, giữ 将要 trước hành động sắp xảy ra.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-033 · v_hsk25_1632 · 上门 · PASS

Bài 45 · Hẹn nhân viên dịch vụ

电脑坏了，需要拿去修吗？ Diànnǎo huài le, xūyào ná qù xiū ma? — Máy tính hỏng rồi, cần mang đi sửa không?

不用，维修人员会提供上门服务。 Bú yòng, wéixiū rényuán huì tígōng shàngmén fúwù. — Không cần, nhân viên sửa chữa sẽ cung cấp dịch vụ tận nơi.


上门服务 giải thích vì sao không cần tự mang máy đi sửa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-034 · v_hsk25_1705 · 塑料 · PASS

Bài 27 · Xác định vật liệu mẫu

这个白色外壳是什么材料做的？ Zhège báisè wàiké shì shénme cáiliào zuò de? — Vỏ màu trắng này làm từ vật liệu gì?

是塑料做的。 Shì sùliào zuò de. — Làm bằng nhựa.


外壳 đọc wàiké khi chỉ vỏ mẫu, 塑料做的 nêu chất liệu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-035 · v_hsk25_1547 · 牌子 · PASS

Bài 27 · Đọc biển chỉ dẫn

怎么知道哪个房间是会议室？ Zěnme zhīdào nǎge fángjiān shì huìyìshì? — Làm sao biết phòng nào là phòng họp?

门上有一块牌子，写着会议室。 Mén shàng yǒu yí kuài páizi, xiězhe huìyìshì. — Trên cửa có một tấm biển ghi phòng họp.


Ngữ cảnh tấm biển trên cửa khác nghĩa nhãn hiệu trong bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-036 · v_hsk25_1296 · 厚 · PASS

Bài 32 · So sánh mẫu vật liệu

这两块板有什么区别？ Zhè liǎng kuài bǎn yǒu shénme qūbié? — Hai tấm này có điểm gì khác nhau?

右边的板比较厚。 Yòubian de bǎn bǐjiào hòu. — Tấm bên phải dày hơn.


Có hai tấm làm mốc nên 比较厚 dịch là dày hơn đúng ý.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-037 · v_hsk25_1653 · 师傅 · FIXED

Bài 33 · Hỏi người có kinh nghiệm

我第一次填这个表，应该问谁？ Wǒ dì yī cì tián zhège biǎo, yīnggāi wèn shéi? — Lần đầu tôi điền biểu mẫu này, nên hỏi ai?

可以请教王师傅。 Kěyǐ qǐngjiào Wáng shīfu. — Bạn có thể hỏi bác thợ họ Vương.

- `model_vi` · Có thể hỏi thầy Vương (người thợ có kinh nghiệm). → Bạn có thể hỏi bác thợ họ Vương.
- `usage_note_vi` · 师傅 cách xưng hô kính trọng người thợ/kỹ thuật viên lâu năm. → Có thể gọi người thợ một cách kính trọng bằng họ kèm 师傅, như 王师傅.

Dịch 师傅 theo cách gọi người thợ, không ngụ ý là giáo viên hoặc bắt buộc lâu năm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-038 · v_hsk25_1780 · 污染 · FIXED

Bài 64 · Nêu lý do xử lý nước thải

为什么要按要求处理废水？ Wèishénme yào àn yāoqiú chǔlǐ fèishuǐ? — Vì sao phải xử lý nước thải theo yêu cầu?

因为废水可能污染环境。 Yīnwèi fèishuǐ kěnéng wūrǎn huánjìng. — Vì nước thải có thể gây ô nhiễm môi trường.

- `new_context_vi` · Giải thích việc phân loại chất thải → Nêu lý do xử lý nước thải

Mô tả đúng nội dung xử lý nước thải, không phải phân loại rác.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-039 · v_hsk25_1934 · 证件 · PASS

Bài 13 · Hỏi giấy tờ đăng ký khách

访客进厂前需要带什么？ Fǎngkè jìn chǎng qián xūyào dài shénme? — Khách đến nhà máy cần mang gì trước khi vào?

请带上有效的身份证件。 Qǐng dài shàng yǒuxiào de shēnfèn zhèngjiàn. — Vui lòng mang giấy tờ tùy thân còn hiệu lực.


有效的身份证件 là giấy tờ tùy thân còn hiệu lực trong tình huống giả định.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-040 · v_hsk25_1349 · 减 · FIXED

Bài 26 · Điều chỉnh số lượng đặt hàng

客户把订单改成九十件了，原来是一百件，怎么办？ Kèhù bǎ dìngdān gǎi chéng jiǔshí jiàn le, yuánlái shì yì bǎi jiàn, zěnme bàn? — Khách đổi đơn thành chín mươi chiếc, ban đầu là một trăm chiếc, xử lý sao?

先减掉十件，再核对订单。 Xiān jiǎndiào shí jiàn, zài héduì dìngdān. — Giảm đi mười chiếc rồi đối chiếu lại đơn hàng.

- `model_zh` · 把数量减十件，再核对订单。 → 先减掉十件，再核对订单。
- `model_pinyin` · Bǎ shùliàng jiǎn shí jiàn, zài héduì dìngdān. → Xiān jiǎndiào shí jiàn, zài héduì dìngdān.
- `model_vi` · Giảm số lượng mười chiếc rồi đối chiếu lại đơn. → Giảm đi mười chiếc rồi đối chiếu lại đơn hàng.
- `usage_note_vi` · 减 + số lượng giảm, khác 减到 + số lượng còn. → 减掉十件 là giảm đi mười chiếc. 减到十件 là giảm còn mười chiếc.

Giảm đi mười khác giảm còn mười. Nhấn mạnh phần chênh lệch trong lời đáp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-041 · v_hsk25_1894 · 有着 · PASS

Bài 76 · Nói về tài nguyên vùng đất

这个地方为什么吸引很多游客？ Zhège dìfang wèishénme xīyǐn hěn duō yóukè? — Vì sao nơi này thu hút nhiều du khách?

因为这里有着美丽的自然风景。 Yīnwèi zhèlǐ yǒuzhe měilì de zìrán fēngjǐng. — Vì nơi này có phong cảnh thiên nhiên đẹp.


有着 miêu tả nét hấp dẫn của phong cảnh theo lối trang trọng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-042 · v_hsk25_1048 · 不论 · PASS

Bài 59 · Lập kế hoạch ôn đều

你准备只在有空的时候练听力吗？ Nǐ zhǔnbèi zhǐ zài yǒu kòng de shíhou liàn tīnglì ma? — Bạn định chỉ luyện nghe lúc rảnh thôi à?

不论多忙，我都尽量每天练十分钟。 Búlùn duō máng, wǒ dōu jǐnliàng měitiān liàn shí fēnzhōng. — Dù bận thế nào, tôi vẫn cố luyện mười phút mỗi ngày.


不论…都… bác bỏ giới hạn chỉ học lúc rảnh. 尽量 đọc jǐnliàng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-043 · v_hsk25_1889 · 友好 · PASS

Bài 25 · Nhận xét buổi giao lưu

这次国际交流的气氛怎么样？ Zhè cì guójì jiāoliú de qìfēn zěnmeyàng? — Không khí buổi giao lưu quốc tế này thế nào?

气氛很友好，大家聊得很开心。 Qìfēn hěn yǒuhǎo, dàjiā liáo de hěn kāixīn. — Không khí rất thân thiện, mọi người trò chuyện vui vẻ.


友好 miêu tả bầu không khí buổi giao lưu, 气氛 đọc qìfēn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-044 · v_hsk25_1893 · 友谊 · PASS

Bài 24 · Nêu lợi ích giao lưu

学生交流活动有什么意义？ Xuésheng jiāoliú huódòng yǒu shénme yìyì? — Hoạt động giao lưu học sinh có ý nghĩa gì?

能增进不同国家学生之间的友谊。 Néng zēngjìn bùtóng guójiā xuésheng zhījiān de yǒuyì. — Có thể tăng cường tình hữu nghị giữa học sinh các nước.


增进友谊 nêu lợi ích giao lưu, khác 友好 là tính từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-045 · v_hsk25_1270 · 观看 · PASS

Bài 17 · Đọc thông báo sự kiện văn hóa

这张票可以用来做什么？ Zhè zhāng piào kěyǐ yòng lái zuò shénme? — Vé này có thể dùng để làm gì?

可以用来观看京剧演出。 Kěyǐ yòng lái guānkàn Jīngjù yǎnchū. — Có thể dùng để xem biểu diễn Kinh kịch.


Mục đích sử dụng vé thể hiện đúng động từ trang trọng 观看.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-046 · v_hsk25_1788 · 西部 · FIXED

Bài 59 · Xác định vùng trên bản đồ

这个省在全国的哪个地区？ Zhège shěng zài quánguó de nǎge dìqū? — Tỉnh này nằm ở vùng nào của đất nước?

在这个国家的西部。 Zài zhège guójiā de xībù. — Ở miền tây của quốc gia này.

- `question_zh` · 这个省在地图的哪个方向？ → 这个省在全国的哪个地区？
- `question_pinyin` · Zhège shěng zài dìtú de nǎge fāngxiàng? → Zhège shěng zài quánguó de nǎge dìqū?
- `question_vi` · Tỉnh này nằm ở hướng nào trên bản đồ? → Tỉnh này nằm ở vùng nào của đất nước?

Nêu rõ mốc là lãnh thổ một nước thay cho hướng không rõ trên bản đồ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-047 · v_hsk25_1379 · 街道 · PASS

Bài 47 · Mô tả ảnh địa điểm

照片里的城市有什么特点？ Zhàopiàn lǐ de chéngshì yǒu shénme tèdiǎn? — Thành phố trong ảnh có điểm gì đặc biệt?

街道两边都是老房子。 Jiēdào liǎng biān dōu shì lǎo fángzi. — Hai bên đường phố đều là nhà cũ.


街道两边 dùng nhà cũ làm đặc điểm trong ảnh thay cho hàng quán ở bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-048 · v_hsk25_1204 · 丰富 · PASS

Bài 44 · Nhận xét nội dung khóa học

这门课除了语法，还学些什么？ Zhè mén kè chúle yǔfǎ, hái xué xiē shénme? — Môn này ngoài ngữ pháp còn học những gì?

内容很丰富，还有听力和口语练习。 Nèiróng hěn fēngfù, hái yǒu tīnglì hé kǒuyǔ liànxí. — Nội dung phong phú, còn có bài luyện nghe và nói.


内容丰富 đi với minh họa nghe nói ngoài ngữ pháp, đủ căn cứ diễn giải.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-049 · v_hsk25_2000 · 作者 · PASS

Bài 17 · Tìm thông tin sách

想知道是谁写的这本书，该看哪里？ Xiǎng zhīdào shì shéi xiě de zhè běn shū, gāi kàn nǎlǐ? — Muốn biết ai viết cuốn sách này thì xem ở đâu?

封面上一般有作者的名字。 Fēngmiàn shàng yìbān yǒu zuòzhě de míngzi. — Bìa sách thường có tên tác giả.


作者 gắn với tên trên bìa, 一般 thể hiện thông lệ thay vì khẳng định tuyệt đối.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B10-050 · v_hsk25_1283 · 海洋 · PASS

Bài 23 · Thảo luận môi trường

为什么不能把塑料垃圾扔进海里？ Wèishénme bù néng bǎ sùliào lājī rēng jìn hǎi lǐ? — Vì sao không được ném rác nhựa xuống biển?

因为这样会污染海洋。 Yīnwèi zhèyàng huì wūrǎn hǎiyáng. — Vì làm thế sẽ gây ô nhiễm đại dương.


污染海洋 giải thích nguyên nhân tránh vứt nhựa xuống biển.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 11 · 50 mục

### D02-B11-001 · v_hsk25_1487 · 路过 · FIXED

Bài 43 · Hỏi đường về sau giờ làm

你下班时会经过超市吗？ Nǐ xiàbān shí huì jīngguò chāoshì ma? — Lúc tan làm bạn có đi qua siêu thị không?

会，我每天都路过那家超市。 Huì, wǒ měitiān dōu lùguò nà jiā chāoshì. — Có, ngày nào tôi cũng đi qua siêu thị đó.

- `new_context_vi` · Nhờ mua đồ trên đường về → Hỏi đường về sau giờ làm

Hai bên chỉ hỏi đáp đường đi qua siêu thị. Bỏ chi tiết nhờ mua đồ chưa hề nói.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-002 · v_hsk25_1352 · 健身 · FIXED

Bài 26 · Hỏi thói quen tập luyện

你下班后一般做什么？ Nǐ xiàbān hòu yìbān zuò shénme? — Tan làm bạn thường làm gì?

下班后我常去健身。 Xiàbān hòu wǒ cháng qù jiànshēn. — Tan làm tôi thường đi tập thể dục.

- `model_zh` · 我每周有三天去健身。 → 下班后我常去健身。
- `model_pinyin` · Wǒ měi zhōu yǒu sān tiān qù jiànshēn. → Xiàbān hòu wǒ cháng qù jiànshēn.
- `model_vi` · Mỗi tuần tôi đi tập thể dục ba ngày. → Tan làm tôi thường đi tập thể dục.

Câu đáp cần gắn hoạt động với thời điểm sau giờ làm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-003 · v_hsk25_1281 · 果汁 · FIXED

Bài 8 · Mời đồ uống

你想喝咖啡还是喝茶？ Nǐ xiǎng hē kāfēi háishi hē chá? — Bạn muốn uống cà phê hay trà?

有果汁吗？我想喝一杯果汁。 Yǒu guǒzhī ma? Wǒ xiǎng hē yì bēi guǒzhī. — Có nước ép trái cây không? Tôi muốn uống một cốc.

- `qa_indirect` · False → True
- `usage_note_vi` · 果汁 là nước ép trái cây, không đồng nghĩa 汽水. → 果汁 là nước ép trái cây. Có thể hỏi xem còn món khác thay vì chọn một trong hai thức uống được mời.

Đề nghị đồ uống thứ ba là một phản hồi gián tiếp hợp lệ, không ép chọn trà hay cà phê.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-004 · v_hsk25_1497 · 毛巾 · PASS

Bài 33 · Chuẩn bị đồ đi bơi

去游泳除了泳衣还要带什么？ Qù yóuyǒng chúle yǒngyī hái yào dài shénme? — Đi bơi ngoài đồ bơi còn mang gì?

记得带一条毛巾。 Jìde dài yì tiáo máojīn. — Nhớ mang một chiếc khăn lau.


一条毛巾 kết hợp đúng lượng từ cho khăn khi đi bơi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-005 · v_hsk25_1734 · 体重 · FIXED

Bài 26 · Hỏi tần suất dùng cân

你每天都用这个秤吗？ Nǐ měitiān dōu yòng zhège chèng ma? — Ngày nào bạn cũng dùng cái cân này à?

不，我偶尔称一下体重。 Bù, wǒ ǒu'ěr chēng yíxià tǐzhòng. — Không, thỉnh thoảng tôi mới cân một lần.

- `new_context_vi` · Nói mục đích cân → Hỏi tần suất dùng cân
- `question_zh` · 你每天称体重吗？ → 你每天都用这个秤吗？
- `question_pinyin` · Nǐ měitiān chēng tǐzhòng ma? → Nǐ měitiān dōu yòng zhège chèng ma?
- `question_vi` · Bạn có cân mỗi ngày không? → Ngày nào bạn cũng dùng cái cân này à?
- `usage_note_vi` · 体重 trọng lượng cơ thể; không suy ra sức khỏe chỉ từ cân nặng. → 称体重 là cân trọng lượng cơ thể. Động từ 称 đọc chēng, danh từ 秤 đọc chèng.

Điều chỉnh tiêu đề và câu hỏi để người học tự gọi tên việc cân, không lặp từ đích từ câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-006 · v_hsk25_1335 · 家具 · PASS

Bài 4 · Sắp xếp nhà mới

你的新房子还缺什么？ Nǐ de xīn fángzi hái quē shénme? — Nhà mới của bạn còn thiếu gì?

还缺几件家具，比如桌子和床。 Hái quē jǐ jiàn jiājù, bǐrú zhuōzi hé chuáng. — Còn thiếu vài món nội thất, ví dụ bàn và giường.


几件家具 có ví dụ bàn và giường cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-007 · v_hsk25_1277 · 逛 · PASS

Bài 47 · Rủ đi mua sắm

今天下午我们去哪儿玩？ Jīntiān xiàwǔ wǒmen qù nǎr wán? — Chiều nay chúng ta đi đâu chơi?

去逛逛商场吧。 Qù guàngguang shāngchǎng ba. — Đi dạo trung tâm thương mại nhé.


逛逛 dùng âm nhẹ ở động từ lặp, lời rủ không nhất thiết phải mua đồ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-008 · v_hsk25_1458 · 老是 · FIXED

Bài 56 · Nhắc thói quen để đồ

你的钥匙怎么又找不到了？ Nǐ de yàoshi zěnme yòu zhǎo bu dào le? — Sao bạn lại không tìm thấy chìa khóa rồi?

我老是忘记自己把钥匙放在哪儿了。 Wǒ lǎoshì wàngjì zìjǐ bǎ yàoshi fàng zài nǎr le. — Tôi cứ quên mình đã để chìa khóa ở đâu.

- `question_pinyin` · Nǐ de yàoshi zěnme yòu zhǎo bú dào le? → Nǐ de yàoshi zěnme yòu zhǎo bu dào le?
- `model_zh` · 我老是忘了把钥匙放在哪儿。 → 我老是忘记自己把钥匙放在哪儿了。
- `model_pinyin` · Wǒ lǎoshì wàng le bǎ yàoshi fàng zài nǎr. → Wǒ lǎoshì wàngjì zìjǐ bǎ yàoshi fàng zài nǎr le.

不 trong bổ ngữ khả năng 找不到 đọc nhẹ. Sửa câu đáp để rõ người nói quên vị trí đã để chìa khóa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-009 · v_hsk25_1751 · 头痛 · FIXED

Bài 2 · Nói triệu chứng

你今天怎么没精神？ Nǐ jīntiān zěnme méi jīngshen? — Sao hôm nay trông bạn uể oải thế?

我有点头痛，昨晚也没睡好。 Wǒ yǒudiǎn tóutòng, zuówǎn yě méi shuì hǎo. — Tôi hơi đau đầu, tối qua cũng ngủ không ngon.

- `question_vi` · Sao hôm nay bạn không có tinh thần? → Sao hôm nay trông bạn uể oải thế?

没精神 ở đây chỉ vẻ thiếu sức sống, không phải ý chí.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-010 · v_hsk25_1160 · 电视剧 · FIXED

Bài 60 · Chọn cách luyện nghe tiếng Trung

你平时怎么练习听力？ Nǐ píngshí zěnme liànxí tīnglì? — Bạn thường luyện nghe bằng cách nào?

我常看中文电视剧。 Wǒ cháng kàn Zhōngwén diànshìjù. — Tôi thường xem phim truyền hình tiếng Trung.

- `new_context_vi` · Hỏi chương trình đang xem → Chọn cách luyện nghe tiếng Trung
- `question_zh` · 你最近在看什么？ → 你平时怎么练习听力？
- `question_pinyin` · Nǐ zuìjìn zài kàn shénme? → Nǐ píngshí zěnme liànxí tīnglì?
- `question_vi` · Dạo này bạn xem gì? → Bạn thường luyện nghe bằng cách nào?
- `model_zh` · 我在看一部中文电视剧。 → 我常看中文电视剧。
- `model_pinyin` · Wǒ zài kàn yí bù Zhōngwén diànshìjù. → Wǒ cháng kàn Zhōngwén diànshìjù.
- `model_vi` · Tôi đang xem một bộ phim truyền hình tiếng Trung. → Tôi thường xem phim truyền hình tiếng Trung.

Chuyển sang chọn tài liệu luyện nghe để tách khỏi việc kể phim đang xem.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-011 · v_hsk25_1905 · 院子 · FIXED

Bài 19 · Nói chỗ trẻ chơi

孩子在哪儿玩呢？ Háizi zài nǎr wán ne? — Bọn trẻ đang chơi ở đâu vậy?

在院子里玩球呢。 Zài yuànzi lǐ wán qiú ne. — Đang chơi bóng ngoài sân.

- `question_zh` · 孩子在家里哪儿玩呢？ → 孩子在哪儿玩呢？
- `question_pinyin` · Háizi zài jiā lǐ nǎr wán ne? → Háizi zài nǎr wán ne?
- `question_vi` · Trẻ đang chơi ở đâu trong nhà vậy? → Bọn trẻ đang chơi ở đâu vậy?

Bỏ giới hạn trong nhà mâu thuẫn với câu trả lời chơi ngoài sân.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-012 · v_hsk25_1498 · 毛衣 · PASS

Bài 21 · Chọn trang phục ngày lạnh

今天这么冷，你准备穿什么？ Jīntiān zhème lěng, nǐ zhǔnbèi chuān shénme? — Hôm nay lạnh thế này, bạn định mặc gì?

我想穿那件灰色的毛衣。 Wǒ xiǎng chuān nà jiàn huīsè de máoyī. — Tôi muốn mặc chiếc áo len màu xám kia.


灰色的毛衣 xác định màu và loại áo được chọn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-013 · v_hsk25_1560 · 葡萄酒 · PASS

Bài 31 · Đọc nhãn thực đơn

菜单上这瓶红色的饮料是什么？ Càidān shàng zhè píng hóngsè de yǐnliào shì shénme? — Thức uống màu đỏ đóng chai trên thực đơn là gì?

那是葡萄酒，不是葡萄汁。 Nà shì pútaojiǔ, bú shì pútaozhī. — Đó là rượu vang nho, không phải nước ép nho.


Câu phủ định phân biệt rượu vang và nước nho, 不是 dùng biến điệu bú.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-014 · v_hsk25_1585 · 琴 · FIXED

Bài 25 · Hỏi thời gian học đàn

你弟弟学钢琴多久了？ Nǐ dìdi xué gāngqín duōjiǔ le? — Em trai bạn học piano bao lâu rồi?

一年了，他每天都花半个小时弹琴。 Yì nián le, tā měitiān dōu huā bàn ge xiǎoshí tán qín. — Một năm rồi, mỗi ngày em ấy dành nửa tiếng chơi đàn.

- `new_context_vi` · Nghe tiếng đàn → Hỏi thời gian học đàn
- `model_zh` · 一年了，他每天弹琴半个小时。 → 一年了，他每天都花半个小时弹琴。
- `model_pinyin` · Yì nián le, tā měitiān tán qín bàn ge xiǎoshí. → Yì nián le, tā měitiān dōu huā bàn ge xiǎoshí tán qín.
- `model_vi` · Một năm rồi, em ấy chơi đàn nửa tiếng mỗi ngày. → Một năm rồi, mỗi ngày em ấy dành nửa tiếng chơi đàn.

Đổi bối cảnh thành hỏi thời gian học, sửa vị trí khoảng thời gian khi nói về việc chơi đàn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-015 · v_hsk25_1674 · 市区 · PASS

Bài 4 · Hỏi vị trí khách sạn

我们订的酒店是在郊区吗？ Wǒmen dìng de jiǔdiàn shì zài jiāoqū ma? — Khách sạn mình đặt nằm ở ngoại ô à?

不是，酒店在市区。 Bú shì, jiǔdiàn zài shìqū. — Không, khách sạn ở nội thành.


市区 đối lập 郊区, không đồng nhất với trung tâm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-016 · v_hsk25_1021 · 背包 · PASS

Bài 32 · Chuẩn bị hành lý gọn

这次只去两天，你带行李箱吗？ Zhè cì zhǐ qù liǎng tiān, nǐ dài xínglixiāng ma? — Lần này chỉ đi hai ngày, bạn mang vali không?

不带，我带一个背包就够了。 Bú dài, wǒ dài yí ge bēibāo jiù gòu le. — Không, tôi mang một chiếc ba lô là đủ.


背包 thay vali cho chuyến ngắn, bēi đúng cách đọc mang trên lưng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-017 · v_hsk25_1592 · 球迷 · PASS

Bài 55 · Kể vì sao xem bóng đá

你朋友为什么每周都去看足球比赛？ Nǐ péngyou wèishénme měi zhōu dōu qù kàn zúqiú bǐsài? — Sao bạn của bạn tuần nào cũng đi xem trận bóng đá?

因为他是个球迷。 Yīnwèi tā shì ge qiúmí. — Vì anh ấy là người hâm mộ bóng đá.


球迷 nhận nghĩa cụ thể từ 足球比赛 trong câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-018 · v_hsk25_1092 · 出租 · FIXED

Bài 4 · Hỏi về biển treo trước nhà

楼下那套房子门口为什么挂着牌子？ Lóuxià nà tào fángzi ménkǒu wèishénme guàzhe páizi? — Sao trước cửa căn hộ tầng dưới lại treo biển?

房东想把那套房子出租。 Fángdōng xiǎng bǎ nà tào fángzi chūzū. — Chủ nhà muốn cho thuê căn hộ đó.

- `new_context_vi` · Tìm nhà thuê → Hỏi về biển treo trước nhà
- `question_zh` · 楼下那套空房还能租吗？ → 楼下那套房子门口为什么挂着牌子？
- `question_pinyin` · Lóuxià nà tào kōng fáng hái néng zū ma? → Lóuxià nà tào fángzi ménkǒu wèishénme guàzhe páizi?
- `question_vi` · Căn hộ trống tầng dưới còn thuê được không? → Sao trước cửa căn hộ tầng dưới lại treo biển?
- `model_zh` · 能，房东正在出租那套房子。 → 房东想把那套房子出租。
- `model_pinyin` · Néng, fángdōng zhèngzài chūzū nà tào fángzi. → Fángdōng xiǎng bǎ nà tào fángzi chūzū.
- `model_vi` · Được, chủ nhà đang cho thuê căn hộ đó. → Chủ nhà muốn cho thuê căn hộ đó.

Bỏ chữ 空 dễ gây hai cách đọc và dùng biển cho thuê để phân biệt hai vai thuê và cho thuê.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-019 · v_hsk25_1519 · 目的地 · FIXED

Bài 11 · Hỏi còn bao lâu tới nơi

我们还要坐多久的车？ Wǒmen hái yào zuò duōjiǔ de chē? — Chúng ta còn phải ngồi xe bao lâu?

还有半个小时就到目的地了。 Hái yǒu bàn ge xiǎoshí jiù dào mùdìdì le. — Còn nửa tiếng nữa là tới đích rồi.

- `model_vi` · Còn nửa tiếng là đến điểm đến rồi. → Còn nửa tiếng nữa là tới đích rồi.

Bỏ hiện tượng lặp từ đến trong tiếng Việt, giữ khoảng thời gian còn lại.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-020 · v_hsk25_1353 · 健身房 · PASS

Bài 26 · Tìm nơi tập thể dục

下雨的时候你去哪儿运动？ Xiàyǔ de shíhou nǐ qù nǎr yùndòng? — Khi trời mưa bạn đi đâu tập luyện?

我去公司附近的健身房。 Wǒ qù gōngsī fùjìn de jiànshēnfáng. — Tôi đến phòng gym gần công ty.


健身房 là nơi tập trong nhà phù hợp khi trời mưa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-021 · v_hsk25_1798 · 羡慕 · FIXED

Bài 68 · Bày tỏ sự ngưỡng mộ

看到朋友能说一口流利的中文，你怎么想？ Kàndào péngyou néng shuō yì kǒu liúlì de Zhōngwén, nǐ zěnme xiǎng? — Thấy một người bạn nói tiếng Trung lưu loát, bạn nghĩ thế nào?

我很羡慕他，也想继续努力。 Wǒ hěn xiànmù tā, yě xiǎng jìxù nǔlì. — Tôi rất ngưỡng mộ anh ấy, cũng muốn tiếp tục cố gắng.

- `question_vi` · Thấy bạn nói tiếng Trung lưu loát, bạn nghĩ sao? → Thấy một người bạn nói tiếng Trung lưu loát, bạn nghĩ thế nào?

Phân biệt 朋友 với người nghe trong câu hỏi tiếng Việt.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-022 · v_hsk25_1456 · 老家 · FIXED

Bài 19 · Hỏi kế hoạch dịp Tết

你春节要去哪儿？ Nǐ Chūnjié yào qù nǎr? — Tết bạn định đi đâu?

我要回老家看父母。 Wǒ yào huí lǎojiā kàn fùmǔ. — Tôi sẽ về quê thăm bố mẹ.

- `new_context_vi` · Hỏi quê quán → Hỏi kế hoạch dịp Tết

Đây là câu hỏi về dự định dịp Tết chứ không hỏi nguyên quán.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-023 · v_hsk25_1478 · 零钱 · PASS

Bài 27 · Thanh toán tiền mặt

我只有一张大钞，可以换开吗？ Wǒ zhǐyǒu yì zhāng dàchāo, kěyǐ huànkāi ma? — Tôi chỉ có tờ tiền mệnh giá lớn, có thể đổi lẻ không?

可以，我这里有零钱。 Kěyǐ, wǒ zhèlǐ yǒu língqián. — Được, chỗ tôi có tiền lẻ.


换开 dẫn tới dùng 零钱 để đổi tờ mệnh giá lớn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-024 · v_hsk25_1540 · 暖和 · PASS

Bài 21 · Chọn chỗ ngồi trời lạnh

坐在窗边会不会太冷？ Zuò zài chuāng biān huì bu huì tài lěng? — Ngồi cạnh cửa sổ có lạnh quá không?

有点冷，坐里面更暖和。 Yǒudiǎn lěng, zuò lǐmian gèng nuǎnhuo. — Hơi lạnh, ngồi phía trong ấm hơn.


暖和 dùng âm nhẹ huo, lời đáp so sánh vị trí ngồi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-025 · v_hsk25_1572 · 汽水 · FIXED

Bài 31 · Tìm đồ uống trong tủ lạnh

冰箱里有什么喝的？ Bīngxiāng lǐ yǒu shénme hē de? — Trong tủ lạnh có gì uống?

有汽水，也有矿泉水。 Yǒu qìshuǐ, yě yǒu kuàngquánshuǐ. — Có nước ngọt có ga, cũng có nước khoáng.

- `new_context_vi` · Chọn đồ uống không ga → Tìm đồ uống trong tủ lạnh
- `usage_note_vi` · 汽水 nước uống có ga; khác 气水 (không dùng thông thường). → 汽水 là nước ngọt có ga. 矿泉水 là nước khoáng.

Không gán yêu cầu chọn đồ không ga cho câu chỉ hỏi đồ uống sẵn có. Bỏ từ đối chiếu dễ nhầm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-026 · v_hsk25_1094 · 厨师 · PASS

Bài 46 · Hỏi người phụ trách món ăn ca

今天食堂的饭是谁做的？ Jīntiān shítáng de fàn shì shéi zuò de? — Cơm ở căng tin hôm nay do ai nấu?

是新来的厨师做的。 Shì xīn lái de chúshī zuò de. — Do đầu bếp mới đến nấu.


厨师 trả lời ai nấu qua mẫu 是…做的 ở căng tin.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-027 · v_hsk25_1012 · 办事 · FIXED

Bài 28 · Báo lịch ra ngoài làm việc

你下午还在办公室吗？ Nǐ xiàwǔ hái zài bàngōngshì ma? — Chiều bạn còn ở văn phòng không?

不在，我要出去办事。 Bú zài, wǒ yào chūqu bànshì. — Không, tôi phải ra ngoài giải quyết công việc.

- `new_context_vi` · Hỏi lịch làm thủ tục → Báo lịch ra ngoài làm việc

Nội dung thực là báo ra ngoài giải quyết công việc, không có thông tin về thủ tục.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-028 · v_hsk25_1363 · 降低 · PASS

Bài 18 · Trao đổi mục tiêu cải tiến

下个月的质量目标是什么？ Xià ge yuè de zhìliàng mùbiāo shì shénme? — Mục tiêu chất lượng tháng tới là gì?

我们希望降低不合格率。 Wǒmen xīwàng jiàngdī bù hégé lǜ. — Chúng ta mong giảm tỷ lệ không đạt.


降低不合格率 nêu chỉ số chất lượng rõ ràng, không bịa mức định lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-029 · v_hsk25_1115 · 打招呼 · PASS

Bài 25 · Gặp đồng nghiệp mới

第一次见新同事，该做什么？ Dì yī cì jiàn xīn tóngshì, gāi zuò shénme? — Lần đầu gặp đồng nghiệp mới nên làm gì?

先跟他打招呼，再做个自我介绍。 Xiān gēn tā dǎzhāohu, zài zuò ge zìwǒ jièshào. — Chào hỏi anh ấy trước, rồi tự giới thiệu.


打招呼 được dùng tự nhiên với 跟他 trước bước tự giới thiệu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-030 · v_hsk25_1034 · 表格 · PASS

Bài 2 · Hỏi chỗ ghi số liệu

检查结果要写在哪里？ Jiǎnchá jiéguǒ yào xiě zài nǎlǐ? — Kết quả kiểm tra phải ghi ở đâu?

请填在这张表格里。 Qǐng tián zài zhè zhāng biǎogé lǐ. — Vui lòng điền vào biểu mẫu này.


张 dùng cho biểu mẫu, 填在…里 nêu nơi ghi kết quả.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-031 · v_hsk25_1350 · 减轻 · PASS

Bài 10 · Bàn giảm việc nhập lặp

把两张表合成一张有什么好处？ Bǎ liǎng zhāng biǎo héchéng yì zhāng yǒu shénme hǎochu? — Gộp hai bảng thành một có lợi gì?

可以减轻大家的工作负担。 Kěyǐ jiǎnqīng dàjiā de gōngzuò fùdān. — Có thể giảm bớt gánh nặng công việc cho mọi người.


减轻 cùng 负担 nói về lợi ích của gộp hai biểu mẫu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-032 · v_hsk25_1577 · 前方 · PASS

Bài 18 · Chỉ nơi nhận hàng

收货区在哪里？ Shōuhuòqū zài nǎlǐ? — Khu nhận hàng ở đâu?

就在前方那扇门后面。 Jiù zài qiánfāng nà shàn mén hòumian. — Ngay sau cánh cửa ở phía trước.


前方 và 门后面 kết hợp hai mốc giúp định vị chính xác.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-033 · v_hsk25_1056 · 不满 · PASS

Bài 55 · Trả lời phản hồi khách

客户对这次交货有什么意见？ Kèhù duì zhè cì jiāohuò yǒu shénme yìjiàn? — Khách có ý kiến gì về lần giao hàng này?

他们对交货时间不满。 Tāmen duì jiāohuò shíjiān bùmǎn. — Họ không hài lòng về thời gian giao hàng.


对交货时间不满 nêu cụ thể điều khách không hài lòng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-034 · v_hsk25_1881 · 优点 · PASS

Bài 25 · Nêu điểm mạnh phương án

你为什么推荐这种记录方式？ Nǐ wèishénme tuījiàn zhè zhǒng jìlù fāngshì? — Vì sao bạn đề xuất cách ghi chép này?

它最大的优点是容易查找。 Tā zuì dà de yōudiǎn shì róngyì cházhǎo. — Ưu điểm lớn nhất là dễ tìm lại.


优点 là lợi ích dễ tra cứu, khác mô tả trung tính 特点.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-035 · v_hsk25_1677 · 收费 · PASS

Bài 45 · Hỏi phí vận chuyển hàng mẫu

寄样品要另外付钱吗？ Jì yàngpǐn yào lìngwài fù qián ma? — Gửi mẫu có phải trả thêm tiền không?

需要，快递公司会按重量收费。 Xūyào, kuàidì gōngsī huì àn zhòngliàng shōufèi. — Có, công ty chuyển phát sẽ thu phí theo trọng lượng.


按重量收费 minh họa căn cứ tính phí chuyển phát mẫu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-036 · v_hsk25_1716 · 抬头 · FIXED

Bài 64 · Nghe đồng nghiệp gọi khi đang làm việc

你刚才怎么突然看向我？ Nǐ gāngcái zěnme tūrán kàn xiàng wǒ? — Sao vừa nãy bạn đột nhiên nhìn về phía tôi?

我听到你叫我，就抬头看了一眼。 Wǒ tīngdào nǐ jiào wǒ, jiù táitóu kàn le yì yǎn. — Tôi nghe bạn gọi nên ngẩng đầu nhìn một cái.

- `new_context_vi` · Giao tiếp khi hướng dẫn → Nghe đồng nghiệp gọi khi đang làm việc
- `usage_note_vi` · 抬头 là ngẩng đầu, trong hóa đơn còn nghĩa tiêu đề; ở đây động tác. → 抬头 là ngẩng đầu. 抬头看了一眼 là ngẩng lên nhìn thoáng qua.

Bỏ nghĩa hóa đơn không liên quan. Xác định tình huống đồng nghiệp gọi và hành vi ngẩng đầu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-037 · v_hsk25_1725 · 特点 · FIXED

Bài 68 · Mô tả mẫu mới

这个新样品和旧样品有什么区别？ Zhège xīn yàngpǐn hé jiù yàngpǐn yǒu shénme qūbié? — Mẫu mới khác mẫu cũ ở điểm nào?

新样品的特点是体积比原来小。 Xīn yàngpǐn de tèdiǎn shì tǐjī bǐ yuánlái xiǎo. — Đặc điểm của mẫu mới là thể tích nhỏ hơn trước.

- `model_zh` · 新样品的特点是体积比较小。 → 新样品的特点是体积比原来小。
- `model_pinyin` · Xīn yàngpǐn de tèdiǎn shì tǐjī bǐjiào xiǎo. → Xīn yàngpǐn de tèdiǎn shì tǐjī bǐ yuánlái xiǎo.
- `model_vi` · Đặc điểm của mẫu mới là thể tích khá nhỏ. → Đặc điểm của mẫu mới là thể tích nhỏ hơn trước.

Thể hiện quan hệ so sánh với mẫu cũ rõ hơn ở cả hai ngôn ngữ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-038 · v_hsk25_1829 · 性别 · PASS

Bài 70 · Điền biểu mẫu tự nguyện

这份自愿填写的调查表问了哪些基本信息？ Zhè fèn zìyuàn tiánxiě de diàochábiǎo wèn le nǎxiē jīběn xìnxī? — Phiếu khảo sát tự nguyện này hỏi những thông tin cơ bản nào?

有年龄和性别，也可以选择不回答。 Yǒu niánlíng hé xìngbié, yě kěyǐ xuǎnzé bù huídá. — Có tuổi và giới tính, cũng có thể chọn không trả lời.


性别 gắn với biểu mẫu tự nguyện và cho phép bỏ qua.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-039 · v_hsk25_1443 · 快递 · FIXED

Bài 5 · Hỏi cách chuyển bản gốc hợp đồng

这份合同原件怎么送过去？ Zhè fèn hétong yuánjiàn zěnme sòng guòqu? — Bản gốc hợp đồng này gửi sang đó bằng cách nào?

我们用快递寄过去。 Wǒmen yòng kuàidì jì guòqu. — Chúng ta gửi qua chuyển phát nhanh.

- `new_context_vi` · Hỏi phương thức gửi báo cáo giấy → Hỏi cách chuyển bản gốc hợp đồng

Đổi báo cáo thành hợp đồng đúng với 合同原件.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-040 · v_hsk25_1100 · 此次 · FIXED

Bài 18 · Mở đầu báo cáo cuộc họp

这次检查主要发现了什么？ Zhè cì jiǎnchá zhǔyào fāxiàn le shénme? — Lần kiểm tra này chủ yếu phát hiện điều gì?

此次检查发现两份记录不完整。 Cǐcì jiǎnchá fāxiàn liǎng fèn jìlù bù wánzhěng. — Lần kiểm tra này phát hiện hai bản ghi thiếu thông tin.

- `model_vi` · Lần kiểm tra này phát hiện hai biên bản không đầy đủ. → Lần kiểm tra này phát hiện hai bản ghi thiếu thông tin.

记录 nêu bản ghi chung, không đủ cơ sở để thu hẹp thành biên bản.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-041 · v_hsk25_1063 · 参赛 · FIXED

Bài 15 · Đọc thông báo thi đấu

每个班可以选几名学生参加比赛？ Měi ge bān kěyǐ xuǎn jǐ míng xuésheng cānjiā bǐsài? — Mỗi lớp được chọn mấy học sinh tham gia cuộc thi?

每个班可以选两名学生参赛。 Měi ge bān kěyǐ xuǎn liǎng míng xuésheng cānsài. — Mỗi lớp có thể chọn hai học sinh dự thi.

- `question_zh` · 学校的比赛允许哪些学生参加？ → 每个班可以选几名学生参加比赛？
- `question_pinyin` · Xuéxiào de bǐsài yǔnxǔ nǎxiē xuésheng cānjiā? → Měi ge bān kěyǐ xuǎn jǐ míng xuésheng cānjiā bǐsài?
- `question_vi` · Cuộc thi ở trường cho phép những học sinh nào tham gia? → Mỗi lớp được chọn mấy học sinh tham gia cuộc thi?

Đổi trọng tâm câu hỏi sang số người mỗi lớp được chọn để đáp án đúng thông tin cần hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-042 · v_hsk25_1949 · 植物 · FIXED

Bài 64 · Nói điều học được trong vườn

去看各种花草树木，能学到什么？ Qù kàn gè zhǒng huācǎo shùmù, néng xué dào shénme? — Đi xem các loại cây cỏ, hoa lá thì có thể học được gì?

可以认识各种不同的植物。 Kěyǐ rènshi gè zhǒng bùtóng de zhíwù. — Có thể nhận biết nhiều loại thực vật khác nhau.

- `question_zh` · 参观植物园能学到什么？ → 去看各种花草树木，能学到什么？
- `question_pinyin` · Cānguān zhíwùyuán néng xué dào shénme? → Qù kàn gè zhǒng huācǎo shùmù, néng xué dào shénme?
- `question_vi` · Tham quan vườn thực vật có thể học được gì? → Đi xem các loại cây cỏ, hoa lá thì có thể học được gì?

Tránh để câu hỏi đọc sẵn từ 植物. Mô tả hoạt động tham quan bằng dấu hiệu cây và hoa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-043 · v_hsk25_1638 · 少年 · PASS

Bài 43 · Đọc giới hạn độ tuổi

这次活动主要面向哪类人？ Zhè cì huódòng zhǔyào miànxiàng nǎ lèi rén? — Hoạt động này chủ yếu dành cho nhóm người nào?

主要面向十二到十五岁的少年。 Zhǔyào miànxiàng shí'èr dào shíwǔ suì de shàonián. — Chủ yếu dành cho thiếu niên từ mười hai đến mười lăm tuổi.


少年 đọc shàonián, độ tuổi mô tả đối tượng một hoạt động cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-044 · v_hsk25_1245 · 各地 · PASS

Bài 17 · Hiểu thông báo triển lãm

这个展览的作品来自哪里？ Zhège zhǎnlǎn de zuòpǐn láizì nǎlǐ? — Các tác phẩm trong triển lãm đến từ đâu?

来自全国各地。 Láizì quánguó gèdì. — Đến từ khắp nơi trong cả nước.


全国各地 mô tả nguồn tác phẩm, khác địa điểm diễn ra triển lãm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-045 · v_hsk25_1746 · 童年 · PASS

Bài 19 · Kể kỷ niệm tuổi nhỏ

你为什么还保留这本旧相册？ Nǐ wèishénme hái bǎoliú zhè běn jiù xiàngcè? — Vì sao bạn vẫn giữ cuốn album cũ này?

它让我想起快乐的童年。 Tā ràng wǒ xiǎngqǐ kuàilè de tóngnián. — Nó khiến tôi nhớ lại tuổi thơ vui vẻ.


想起快乐的童年 diễn đạt ký ức do album gợi lên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-046 · v_hsk25_1242 · 歌声 · PASS

Bài 17 · Miêu tả biểu diễn

你觉得刚才的演唱怎么样？ Nǐ juéde gāngcái de yǎnchàng zěnmeyàng? — Bạn thấy tiết mục hát vừa rồi thế nào?

她的歌声很动听。 Tā de gēshēng hěn dòngtīng. — Giọng hát của cô ấy rất hay.


歌声 nhận xét giọng hát, 动听 phù hợp ấn tượng thính giác.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-047 · v_hsk25_1455 · 老虎 · FIXED

Bài 57 · Đoán tên con vật qua tranh

画里这只像大猫、身上有黑色条纹的动物叫什么？ Huà lǐ zhè zhī xiàng dà māo, shēnshang yǒu hēisè tiáowén de dòngwù jiào shénme? — Con vật trong tranh trông như mèo lớn, trên mình có sọc đen, tên là gì?

这是一只老虎。 Zhè shì yì zhī lǎohǔ. — Đây là một con hổ.

- `new_context_vi` · Hiểu thông tin vườn thú → Đoán tên con vật qua tranh
- `question_zh` · 动物园里什么动物看起来很有力量？ → 画里这只像大猫、身上有黑色条纹的动物叫什么？
- `question_pinyin` · Dòngwùyuán lǐ shénme dòngwù kàn qǐlai hěn yǒu lìliang? → Huà lǐ zhè zhī xiàng dà māo, shēnshang yǒu hēisè tiáowén de dòngwù jiào shénme?
- `question_vi` · Trong vườn thú động vật nào trông rất mạnh mẽ? → Con vật trong tranh trông như mèo lớn, trên mình có sọc đen, tên là gì?
- `model_zh` · 我觉得老虎看起来很有力量。 → 这是一只老虎。
- `model_pinyin` · Wǒ juéde lǎohǔ kàn qǐlai hěn yǒu lìliang. → Zhè shì yì zhī lǎohǔ.
- `model_vi` · Tôi thấy hổ trông rất mạnh mẽ. → Đây là một con hổ.
- `usage_note_vi` · 老虎 hổ, 一只老虎, câu nhận xét cá nhân. → 老虎 là hổ. Dùng lượng từ 只 khi đếm, chẳng hạn 一只老虎.

Chuyển khỏi vườn thú đã có ở bài gốc. Đưa dấu hiệu nhận diện để câu hỏi luyện hiểu thay cho đoán cảm tính.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-048 · v_hsk25_1911 · 云 · PASS

Bài 64 · Quan sát thời tiết

你看天上有什么变化？ Nǐ kàn tiānshang yǒu shénme biànhuà? — Bạn thấy trên trời có gì thay đổi?

云越来越多了。 Yún yuè lái yuè duō le. — Mây ngày càng nhiều.


越来越多 nêu biến chuyển số lượng mây theo thời gian.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-049 · v_hsk25_1526 · 难忘 · PASS

Bài 19 · Kể chuyến đi đáng nhớ

上次旅行给你留下了什么印象？ Shàng cì lǚxíng gěi nǐ liúxià le shénme yìnxiàng? — Chuyến đi lần trước để lại ấn tượng gì cho bạn?

最难忘的是那里的日出。 Zuì nánwàng de shì nàlǐ de rìchū. — Khó quên nhất là bình minh ở đó.


最难忘的是 nhấn mạnh cảnh bình minh để lại ấn tượng nhất.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B11-050 · v_hsk25_1522 · 南部 · PASS

Bài 23 · Nói phương hướng vùng trên bản đồ

这个城市在地图上的什么位置？ Zhège chéngshì zài dìtú shàng de shénme wèizhi? — Thành phố này ở vị trí nào trên bản đồ?

它在这个国家的南部。 Tā zài zhège guójiā de nánbù. — Nó ở miền nam của quốc gia này.


南部 xác định khu vực trong phạm vi một nước, 位置 đọc nhẹ zhi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 12 · 50 mục

### D02-B12-001 · v_hsk25_1310 · 会员 · FIXED

Bài 27 · Hỏi lý do xuất trình thẻ ở cửa hàng

你为什么买东西时总出示这张卡？ Nǐ wèishénme mǎi dōngxi shí zǒng chūshì zhè zhāng kǎ? — Sao bạn luôn đưa thẻ này ra khi mua đồ?

我是这家店的会员。 Wǒ shì zhè jiā diàn de huìyuán. — Tôi là hội viên của cửa hàng này.

- `new_context_vi` · Hỏi về thẻ tích điểm → Hỏi lý do xuất trình thẻ ở cửa hàng

Không suy diễn cơ chế tích điểm từ việc xuất trình thẻ hội viên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-002 · v_hsk25_1524 · 男士 · PASS

Bài 43 · Hỏi khu quần áo

请问这边卖什么衣服？ Qǐngwèn zhèbiān mài shénme yīfu? — Xin hỏi bên này bán quần áo gì?

这边是男士服装区。 Zhèbiān shì nánshì fúzhuāngqū. — Bên này là khu quần áo nam.


男士服装区 là cách ghi khu quần áo nam trên biển chỉ dẫn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-003 · v_hsk25_1452 · 懒 · PASS

Bài 56 · Nói lý do chưa nấu cơm

今天你怎么没自己做饭？ Jīntiān nǐ zěnme méi zìjǐ zuòfàn? — Hôm nay sao bạn không tự nấu cơm?

我今天有点懒，想在外面吃。 Wǒ jīntiān yǒudiǎn lǎn, xiǎng zài wàimian chī. — Hôm nay tôi hơi lười, muốn ăn ở ngoài.


有点懒 thể hiện người nói tự nhận hơi lười, khớp với ý muốn ăn ngoài.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-004 · v_hsk25_1146 · 登机 · FIXED

Bài 13 · Hỏi việc cần làm tại cửa ra máy bay

大家为什么在这里排队？ Dàjiā wèishénme zài zhèlǐ páiduì? — Vì sao mọi người xếp hàng ở đây?

他们正在排队登机。 Tāmen zhèngzài páiduì dēngjī. — Họ đang xếp hàng để lên máy bay.

- `new_context_vi` · Hỏi giờ lên máy bay → Hỏi việc cần làm tại cửa ra máy bay
- `question_zh` · 我们还有多久才能上飞机？ → 大家为什么在这里排队？
- `question_pinyin` · Wǒmen hái yǒu duōjiǔ cái néng shàng fēijī? → Dàjiā wèishénme zài zhèlǐ páiduì?
- `question_vi` · Còn bao lâu nữa chúng ta mới được lên máy bay? → Vì sao mọi người xếp hàng ở đây?
- `model_zh` · 广播说十分钟后开始登机。 → 他们正在排队登机。
- `model_pinyin` · Guǎngbō shuō shí fēnzhōng hòu kāishǐ dēngjī. → Tāmen zhèngzài páiduì dēngjī.
- `model_vi` · Loa thông báo mười phút nữa bắt đầu lên máy bay. → Họ đang xếp hàng để lên máy bay.

Đổi từ thông báo giờ lên máy bay đã gặp sang hỏi bước tiếp theo tại cửa khởi hành.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-005 · v_hsk25_1733 · 体温 · PASS

Bài 2 · Nói số đo ở phòng khám

刚才量的结果是多少？ Gāngcái liáng de jiéguǒ shì duōshao? — Kết quả đo vừa rồi là bao nhiêu?

我的体温是三十七度。 Wǒ de tǐwēn shì sānshíqī dù. — Nhiệt độ cơ thể tôi là ba mươi bảy độ.


量 đọc liáng khi đo, 体温 biểu thị thân nhiệt mà không suy diễn bệnh.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-006 · v_hsk25_1795 · 鲜花 · FIXED

Bài 31 · Chọn hoa tặng sinh nhật

朋友过生日，你打算送什么？ Péngyou guò shēngrì, nǐ dǎsuàn sòng shénme? — Sắp đến sinh nhật một người bạn, bạn định tặng gì?

我打算送她一束鲜花。 Wǒ dǎsuàn sòng tā yí shù xiānhuā. — Tôi định tặng cô ấy một bó hoa tươi.

- `question_vi` · Bạn của bạn sinh nhật, bạn định tặng gì? → Sắp đến sinh nhật một người bạn, bạn định tặng gì?

Viết lại câu hỏi tiếng Việt để tránh lặp từ bạn và dùng đúng dịp sinh nhật.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-007 · v_hsk25_1195 · 房东 · FIXED

Bài 45 · Hỏi người cần gặp để thuê nhà thêm một năm

我想再租一年，应该找谁商量？ Wǒ xiǎng zài zū yì nián, yīnggāi zhǎo shéi shāngliang? — Tôi muốn thuê thêm một năm, nên bàn với ai?

先跟房东说一下吧。 Xiān gēn fángdōng shuō yíxià ba. — Trước hết báo cho chủ nhà nhé.

- `new_context_vi` · Báo đồ hỏng trong nhà thuê → Hỏi người cần gặp để thuê nhà thêm một năm
- `question_zh` · 租的房子里水龙头坏了，找谁说？ → 我想再租一年，应该找谁商量？
- `question_pinyin` · Zū de fángzi lǐ shuǐlóngtóu huài le, zhǎo shéi shuō? → Wǒ xiǎng zài zū yì nián, yīnggāi zhǎo shéi shāngliang?
- `question_vi` · Vòi nước trong nhà thuê bị hỏng, báo cho ai? → Tôi muốn thuê thêm một năm, nên bàn với ai?

Đổi từ báo hỏng đồ từng có ở bài gốc sang việc gia hạn thuê nhà, xác định đúng vai chủ nhà.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-008 · v_hsk25_1559 · 葡萄 · FIXED

Bài 16 · Chọn trái cây

你今天买了什么水果？ Nǐ jīntiān mǎi le shénme shuǐguǒ? — Hôm nay bạn mua trái cây gì?

买了一串葡萄。 Mǎi le yí chuàn pútao. — Mua một chùm nho.

- `usage_note_vi` · 一串葡萄 một chùm nho, 桃 trong 葡萄 thường đọc nhẹ. → 一串葡萄 là một chùm nho. Trong 葡萄 (pútao), 萄 thường đọc nhẹ.

Sửa chữ chỉ âm nhẹ thành 萄 trong 葡萄. 桃 là chữ khác.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-009 · v_hsk25_1427 · 咳 · FIXED

Bài 42 · Tạm ngừng nói trong cuộc gọi

刚才打电话的时候，你怎么突然不说话了？ Gāngcái dǎ diànhuà de shíhou, nǐ zěnme tūrán bù shuōhuà le? — Lúc nãy đang nói chuyện điện thoại, sao bạn bỗng im lặng vậy?

我咳了几声，没法说话。 Wǒ ké le jǐ shēng, méi fǎ shuōhuà. — Tôi ho mấy tiếng nên không nói được.

- `new_context_vi` · Hỏi vì sao thức đêm → Tạm ngừng nói trong cuộc gọi
- `question_zh` · 昨晚你怎么一直醒着？ → 刚才打电话的时候，你怎么突然不说话了？
- `question_pinyin` · Zuówǎn nǐ zěnme yìzhí xǐngzhe? → Gāngcái dǎ diànhuà de shíhou, nǐ zěnme tūrán bù shuōhuà le?
- `question_vi` · Sao tối qua bạn cứ thức suốt? → Lúc nãy đang nói chuyện điện thoại, sao bạn bỗng im lặng vậy?
- `model_zh` · 我夜里一直咳，睡不好。 → 我咳了几声，没法说话。
- `model_pinyin` · Wǒ yèlǐ yìzhí ké, shuì bu hǎo. → Wǒ ké le jǐ shēng, méi fǎ shuōhuà.
- `model_vi` · Đêm tôi cứ ho, không ngủ ngon được. → Tôi ho mấy tiếng nên không nói được.

Đổi từ thức đêm vì ho giống bài gốc sang tạm ngừng nói khi gọi điện, giữ âm ké.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-010 · v_hsk25_1954 · 纸巾 · PASS

Bài 44 · Nhờ đưa khăn giấy

不好意思，能给我一张餐巾吗？ Bù hǎoyìsi, néng gěi wǒ yì zhāng cānjīn ma? — Xin lỗi, có thể đưa tôi một tờ khăn ăn không?

我包里有纸巾，给你一张。 Wǒ bāo lǐ yǒu zhǐjīn, gěi nǐ yì zhāng. — Trong túi tôi có khăn giấy, đưa bạn một tờ.


一张纸巾 nêu đúng lượng từ và giải quyết lời nhờ đưa khăn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-011 · v_hsk25_1707 · 酸奶 · FIXED

Bài 8 · Chọn món từ sữa cho bữa sáng

你平时最常买什么奶制品？ Nǐ píngshí zuì cháng mǎi shénme nǎizhìpǐn? — Trong các sản phẩm từ sữa, bạn hay mua loại nào nhất?

我常买酸奶，早饭的时候喝。 Wǒ cháng mǎi suānnǎi, zǎofàn de shíhou hē. — Tôi hay mua sữa chua để uống vào bữa sáng.

- `new_context_vi` · Chọn món lạnh → Chọn món từ sữa cho bữa sáng
- `question_vi` · Bạn thường mua loại sản phẩm từ sữa nào nhất? → Trong các sản phẩm từ sữa, bạn hay mua loại nào nhất?
- `model_zh` · 我常买酸奶当早餐。 → 我常买酸奶，早饭的时候喝。
- `model_pinyin` · Wǒ cháng mǎi suānnǎi dāng zǎocān. → Wǒ cháng mǎi suānnǎi, zǎofàn de shíhou hē.
- `model_vi` · Tôi thường mua sữa chua làm bữa sáng. → Tôi hay mua sữa chua để uống vào bữa sáng.
- `usage_note_vi` · 酸奶 sữa chua; 当 dāng làm. → 酸奶 là sữa chua. Trong câu này, 喝 diễn tả việc uống sữa chua.

Sửa câu hỏi và câu đáp để tránh cách đọc đa nghĩa của 当 và gắn với món thường dùng buổi sáng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-012 · v_hsk25_1403 · 景色 · PASS

Bài 23 · Kể cảnh đẹp nơi du lịch

山上怎么样，值得去吗？ Shān shàng zěnmeyàng, zhíde qù ma? — Trên núi thế nào, có đáng đi không?

很值得，山顶的景色特别美。 Hěn zhíde, shāndǐng de jǐngsè tèbié měi. — Rất đáng, phong cảnh trên đỉnh núi rất đẹp.


景色特别美 giải thích tại sao đáng lên đỉnh núi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-013 · v_hsk25_1711 · 孙女 · FIXED

Bài 19 · Hỏi về ảnh gia đình

照片里抱着娃娃的小女孩是谁？ Zhàopiàn lǐ bàozhe wáwa de xiǎo nǚhái shì shéi? — Cô bé ôm búp bê trong ảnh là ai?

是我孙女，我儿子的女儿。 Shì wǒ sūnnǚ, wǒ érzi de nǚ'ér. — Đó là cháu gái bên nội của tôi, con gái của con trai tôi.

- `model_vi` · Là cháu nội gái tôi, con gái của con trai tôi. → Đó là cháu gái bên nội của tôi, con gái của con trai tôi.
- `usage_note_vi` · 孙女 cháu nội gái; 外孙女 cháu ngoại gái. → 孙女 là cháu gái bên nội. 外孙女 là cháu gái bên ngoại.

Phân biệt cháu gái bên nội và bên ngoại bằng cách diễn đạt tự nhiên hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-014 · v_hsk25_1504 · 美食 · PASS

Bài 8 · Hỏi hoạt động khi đi chơi

你去那座城市最想做什么？ Nǐ qù nà zuò chéngshì zuì xiǎng zuò shénme? — Bạn đến thành phố đó muốn làm gì nhất?

我想尝尝当地的美食。 Wǒ xiǎng chángchang dāngdì de měishí. — Tôi muốn nếm thử các món ngon địa phương.


尝尝当地的美食 diễn đạt mong muốn khám phá ẩm thực.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-015 · v_hsk25_1609 · 热闹 · FIXED

Bài 59 · Mô tả con phố về đêm

这条街晚上怎么样？ Zhè tiáo jiē wǎnshang zěnmeyàng? — Buổi tối con phố này thế nào?

晚上有很多人出来散步，特别热闹。 Wǎnshang yǒu hěn duō rén chūlai sànbù, tèbié rènao. — Buổi tối có nhiều người ra ngoài đi dạo nên rất nhộn nhịp.

- `new_context_vi` · Mô tả khu phố cuối tuần → Mô tả con phố về đêm
- `question_vi` · Đường phố này buổi tối thế nào? → Buổi tối con phố này thế nào?
- `model_vi` · Buổi tối nhiều người ra đi dạo, rất náo nhiệt. → Buổi tối có nhiều người ra ngoài đi dạo nên rất nhộn nhịp.

Bỏ mốc cuối tuần không xuất hiện trong hỏi đáp và dùng cách gọi con phố tự nhiên hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-016 · v_hsk25_1371 · 郊区 · PASS

Bài 11 · Hỏi nơi ở của bạn

你住在市中心吗？ Nǐ zhù zài shì zhōngxīn ma? — Bạn sống ở trung tâm thành phố à?

不是，我住在郊区。 Bú shì, wǒ zhù zài jiāoqū. — Không, tôi sống ở ngoại ô.


郊区 đính chính giả định đang sống ở trung tâm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-017 · v_hsk25_1428 · 咳嗽 · FIXED

Bài 2 · Hỏi triệu chứng khi đi khám

除了嗓子疼，你还有什么不舒服？ Chúle sǎngzi téng, nǐ hái yǒu shénme bù shūfu? — Ngoài đau họng, bạn còn có triệu chứng gì nữa?

我还有点咳嗽。 Wǒ hái yǒudiǎn késou. — Tôi còn ho nhẹ nữa.

- `question_vi` · Ngoài đau họng, bạn còn khó chịu chỗ nào? → Ngoài đau họng, bạn còn có triệu chứng gì nữa?
- `model_vi` · Tôi còn hơi ho. → Tôi còn ho nhẹ nữa.

Câu hỏi hướng tới triệu chứng đi kèm thay vì vị trí đau. Dịch 咳嗽 theo trật tự tự nhiên.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-018 · v_hsk25_1576 · 签证 · PASS

Bài 13 · Nói giấy tờ cần kiểm tra trước chuyến đi

出国旅行前，除了护照还要确认什么？ Chūguó lǚxíng qián, chúle hùzhào hái yào quèrèn shénme? — Trước khi đi nước ngoài, ngoài hộ chiếu còn phải xác nhận điều gì?

还要确认是否需要签证。 Hái yào quèrèn shìfǒu xūyào qiānzhèng. — Còn phải xác nhận xem có cần thị thực không.


是否需要签证 để mở yêu cầu thị thực, tránh mặc định mọi nơi đều cần.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-019 · v_hsk25_1796 · 咸 · PASS

Bài 16 · Nếm đồ ăn

这碗汤味道怎么样？ Zhè wǎn tāng wèidào zěnmeyàng? — Bát canh này vị thế nào?

有点咸，下次少放一点盐吧。 Yǒudiǎn xián, xià cì shǎo fàng yìdiǎn yán ba. — Hơi mặn, lần sau cho ít muối hơn nhé.


咸 là tính chất vị giác, 盐 là gia vị cần giảm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-020 · v_hsk25_1794 · 鲜 · FIXED

Bài 8 · Nhận xét vị món nấm

你觉得这盘蘑菇怎么样？ Nǐ juéde zhè pán mógu zěnmeyàng? — Bạn thấy đĩa nấm này thế nào?

味道很鲜，我很喜欢。 Wèidào hěn xiān, wǒ hěn xǐhuan. — Vị rất ngọt thanh, tôi thích lắm.

- `new_context_vi` · Nhận xét vị canh → Nhận xét vị món nấm
- `question_zh` · 你觉得这碗鱼汤好喝吗？ → 你觉得这盘蘑菇怎么样？
- `question_pinyin` · Nǐ juéde zhè wǎn yútāng hǎohē ma? → Nǐ juéde zhè pán mógu zěnmeyàng?
- `question_vi` · Bạn thấy bát canh cá này ngon không? → Bạn thấy đĩa nấm này thế nào?
- `model_zh` · 好喝，味道很鲜。 → 味道很鲜，我很喜欢。
- `model_pinyin` · Hǎohē, wèidào hěn xiān. → Wèidào hěn xiān, wǒ hěn xǐhuan.
- `model_vi` · Ngon, vị rất ngọt thanh. → Vị rất ngọt thanh, tôi thích lắm.
- `usage_note_vi` · 鲜 xiān ở đây vị ngon thanh/umami; không nhầm xiǎn hiếm. → 鲜 (xiān) ở đây chỉ vị ngon ngọt tự nhiên (umami). 鲜 đọc xiǎn khi mang nghĩa hiếm.

Đổi món canh đã có trong bài sang nấm. Phân biệt vị umami và vị ngọt do đường.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-021 · v_hsk25_1489 · 旅客 · PASS

Bài 13 · Hỏi người được gọi lên xe

刚才车站广播在通知谁？ Gāngcái chēzhàn guǎngbō zài tōngzhī shéi? — Vừa nãy loa nhà ga đang thông báo cho ai?

在通知去北京的旅客准备上车。 Zài tōngzhī qù Běijīng de lǚkè zhǔnbèi shàngchē. — Đang thông báo hành khách đi Bắc Kinh chuẩn bị lên xe.


旅客 trong lời gọi ở nhà ga khác du khách đi tham quan.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-022 · v_hsk25_1841 · 牙膏 · FIXED

Bài 44 · Chuẩn bị đồ vệ sinh

旅行用的牙刷我买了，还缺什么？ Lǚxíng yòng de yáshuā wǒ mǎi le, hái quē shénme? — Tôi mua bàn chải đánh răng để đi du lịch rồi, còn thiếu gì nữa?

还缺一管牙膏。 Hái quē yì guǎn yágāo. — Còn thiếu một tuýp kem đánh răng.

- `question_vi` · Bàn chải dùng đi du lịch tôi mua rồi, còn thiếu gì? → Tôi mua bàn chải đánh răng để đi du lịch rồi, còn thiếu gì nữa?

Đổi trật tự câu tiếng Việt cho tự nhiên và giữ đúng bộ đôi bàn chải, kem đánh răng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-023 · v_hsk25_1479 · 零食 · FIXED

Bài 44 · Chuẩn bị đồ ăn nhẹ

你袋子里装了些什么？ Nǐ dàizi lǐ zhuāng le xiē shénme? — Trong túi bạn đựng gì vậy?

装了一些零食，路上饿了可以吃。 Zhuāng le yìxiē língshí, lùshang è le kěyǐ chī. — Tôi mang theo ít đồ ăn vặt để ăn nếu dọc đường thấy đói.

- `model_vi` · Đựng một ít đồ ăn vặt, dọc đường đói có thể ăn. → Tôi mang theo ít đồ ăn vặt để ăn nếu dọc đường thấy đói.
- `usage_note_vi` · 零食 ăn vặt, không phải 正餐 bữa chính. → 零食 là đồ ăn vặt. 正餐 là bữa ăn chính.

零食 là danh từ chỉ món đồ ăn vặt. Điều chỉnh tiếng Việt để diễn đạt việc chuẩn bị mang đi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-024 · v_hsk25_1460 · 理发 · PASS

Bài 61 · Hỏi lịch cắt tóc

你周六上午有安排吗？ Nǐ Zhōuliù shàngwǔ yǒu ānpái ma? — Sáng thứ bảy bạn có lịch gì không?

有，我要去理发。 Yǒu, wǒ yào qù lǐfà. — Có, tôi sẽ đi cắt tóc.


理发 đọc lǐfà, dùng làm kế hoạch sáng thứ bảy thay cho đoạn hội thoại tại tiệm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-025 · v_hsk25_1972 · 转机 · FIXED

Bài 13 · Hỏi hành trình có nối chuyến

从这里到那里有直飞的航班吗？ Cóng zhèlǐ dào nàlǐ yǒu zhífēi de hángbān ma? — Từ đây đến đó có chuyến bay thẳng không?

没有，我们得中途转机。 Méiyǒu, wǒmen děi zhōngtú zhuǎnjī. — Không, chúng ta phải đổi máy bay giữa chặng.

- `question_zh` · 从这里飞到那里有直飞的航班吗？ → 从这里到那里有直飞的航班吗？
- `question_pinyin` · Cóng zhèlǐ fēi dào nàlǐ yǒu zhífēi de hángbān ma? → Cóng zhèlǐ dào nàlǐ yǒu zhífēi de hángbān ma?
- `question_vi` · Từ đây bay đến đó có chuyến bay thẳng không? → Từ đây đến đó có chuyến bay thẳng không?
- `model_zh` · 没有，我们得在中途转机。 → 没有，我们得中途转机。
- `model_pinyin` · Méiyǒu, wǒmen děi zài zhōngtú zhuǎnjī. → Méiyǒu, wǒmen děi zhōngtú zhuǎnjī.
- `model_vi` · Không, chúng ta phải nối chuyến giữa đường. → Không, chúng ta phải đổi máy bay giữa chặng.

Gỡ lặp động từ bay và dùng câu khẩu ngữ gọn hơn. 得 biểu thị cần phải, đọc děi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-026 · v_hsk25_1101 · 此外 · FIXED

Bài 8 · Bổ sung phát hiện kiểm tra

这次检查发现了哪些问题？ Zhè cì jiǎnchá fāxiàn le nǎxiē wèntí? — Lần kiểm tra này phát hiện những vấn đề gì?

标签有问题。此外，还有一份记录没有签字。 Biāoqiān yǒu wèntí. Cǐwài, hái yǒu yí fèn jìlù méiyǒu qiānzì. — Nhãn có vấn đề. Ngoài ra, còn một bản ghi chưa có chữ ký.

- `question_zh` · 除了标签问题，还发现了其他问题吗？ → 这次检查发现了哪些问题？
- `question_pinyin` · Chúle biāoqiān wèntí, hái fāxiàn le qítā wèntí ma? → Zhè cì jiǎnchá fāxiàn le nǎxiē wèntí?
- `question_vi` · Ngoài vấn đề nhãn, còn phát hiện vấn đề khác không? → Lần kiểm tra này phát hiện những vấn đề gì?
- `model_zh` · 此外，还有一份记录没有签字。 → 标签有问题。此外，还有一份记录没有签字。
- `model_pinyin` · Cǐwài, hái yǒu yí fèn jìlù méiyǒu qiānzì. → Biāoqiān yǒu wèntí. Cǐwài, hái yǒu yí fèn jìlù méiyǒu qiānzì.
- `model_vi` · Ngoài ra còn có một biên bản chưa ký. → Nhãn có vấn đề. Ngoài ra, còn một bản ghi chưa có chữ ký.

此外 tự nhiên nhất khi nối hai ý trong cùng báo cáo. Dùng bản ghi cho 记录.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-027 · v_hsk25_1305 · 环保 · FIXED

Bài 9 · Giải thích lý do giảm bao bì dùng một lần

为什么公司想减少一次性包装？ Wèishénme gōngsī xiǎng jiǎnshǎo yícìxìng bāozhuāng? — Vì sao công ty muốn giảm bao bì dùng một lần?

为了环保，也为了减少浪费。 Wèile huánbǎo, yě wèile jiǎnshǎo làngfèi. — Để bảo vệ môi trường và giảm lãng phí.

- `new_context_vi` · Nói mục tiêu tái sử dụng bao bì → Giải thích lý do giảm bao bì dùng một lần

Giảm bao bì dùng một lần không mặc nhiên có nghĩa là tái sử dụng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-028 · v_hsk25_1904 · 院长 · FIXED

Bài 43 · Hỏi người phụ trách cuộc họp viện

今天研究院的会议由谁主持？ Jīntiān yánjiūyuàn de huìyì yóu shéi zhǔchí? — Hôm nay cuộc họp của viện nghiên cứu do ai chủ trì?

由院长主持。 Yóu yuànzhǎng zhǔchí. — Do viện trưởng chủ trì.

- `question_zh` · 研究院今天由谁主持会议？ → 今天研究院的会议由谁主持？
- `question_pinyin` · Yánjiūyuàn jīntiān yóu shéi zhǔchí huìyì? → Jīntiān yánjiūyuàn de huìyì yóu shéi zhǔchí?

Đặt cuộc họp của viện nghiên cứu làm chủ đề rõ ràng trước 由谁主持.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-029 · v_hsk25_1308 · 回信 · PASS

Bài 28 · Kiểm tra phản hồi thư khách

客户的邮件你处理了吗？ Kèhù de yóujiàn nǐ chǔlǐ le ma? — Email của khách bạn xử lý chưa?

处理了，我昨天就回信了。 Chǔlǐ le, wǒ zuótiān jiù huíxìn le. — Xử lý rồi, hôm qua tôi đã gửi thư trả lời.


昨天就回信了 nhấn mạnh đã trả lời thư từ hôm qua.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-030 · v_hsk25_1044 · 不便 · FIXED

Bài 45 · Xin đổi lịch trao đổi

现在开个短会方便吗？ Xiànzài kāi ge duǎn huì fāngbiàn ma? — Bây giờ họp ngắn có tiện không?

我现在不便开会，改到下午可以吗？ Wǒ xiànzài búbiàn kāihuì, gǎi dào xiàwǔ kěyǐ ma? — Bây giờ tôi không tiện họp, chuyển sang buổi chiều được không?

- `model_zh` · 我现在有点不便，下午再开可以吗？ → 我现在不便开会，改到下午可以吗？
- `model_pinyin` · Wǒ xiànzài yǒudiǎn búbiàn, xiàwǔ zài kāi kěyǐ ma? → Wǒ xiànzài búbiàn kāihuì, gǎi dào xiàwǔ kěyǐ ma?
- `model_vi` · Bây giờ tôi hơi bất tiện, họp vào chiều được không? → Bây giờ tôi không tiện họp, chuyển sang buổi chiều được không?

Dùng 不便 đi cùng hành động cụ thể, giúp lời đề nghị đổi giờ tự nhiên và lịch sự.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-031 · v_hsk25_1037 · 表扬 · FIXED

Bài 15 · Hỏi phản hồi từ quản lý

你主动报告了记录中的错误，主管怎么说？ Nǐ zhǔdòng bàogào le jìlù zhōng de cuòwù, zhǔguǎn zěnme shuō? — Bạn chủ động báo lỗi trong bản ghi, quản lý nói gì?

他表扬了我，说我工作很认真。 Tā biǎoyáng le wǒ, shuō wǒ gōngzuò hěn rènzhēn. — Anh ấy khen tôi, nói tôi làm việc rất nghiêm túc.

- `question_zh` · 你主动发现记录错误后，主管怎么回应的？ → 你主动报告了记录中的错误，主管怎么说？
- `question_pinyin` · Nǐ zhǔdòng fāxiàn jìlù cuòwù hòu, zhǔguǎn zěnme huíyìng de? → Nǐ zhǔdòng bàogào le jìlù zhōng de cuòwù, zhǔguǎn zěnme shuō?
- `question_vi` · Sau khi bạn chủ động phát hiện lỗi ghi chép, quản lý phản hồi ra sao? → Bạn chủ động báo lỗi trong bản ghi, quản lý nói gì?

Chủ động báo lỗi hợp với 主动 hơn tình cờ phát hiện. Chỉ rõ lỗi ở bản ghi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-032 · v_hsk25_1561 · 普遍 · PASS

Bài 48 · Mô tả hiện tượng nhiều nhóm gặp

这种记录问题是个别现象吗？ Zhè zhǒng jìlù wèntí shì gèbié xiànxiàng ma? — Vấn đề ghi chép này là hiện tượng cá biệt à?

不是，这种问题比较普遍。 Bú shì, zhè zhǒng wèntí bǐjiào pǔbiàn. — Không, vấn đề này khá phổ biến.


普遍 đối lập 个别, 比较 hạn định mức độ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-033 · v_hsk25_1910 · 月份 · PASS

Bài 70 · Hỏi số liệu tháng cần nộp

这次报告要统计哪个月的数据？ Zhè cì bàogào yào tǒngjì nǎge yuè de shùjù? — Báo cáo này cần thống kê dữ liệu tháng nào?

统计的月份是五月。 Tǒngjì de yuèfèn shì wǔyuè. — Tháng cần thống kê là tháng năm.


月份 dùng để xác định tháng báo cáo, 五月 là tháng năm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-034 · v_hsk25_1732 · 体检 · FIXED

Bài 2 · Hỏi lịch khám do cơ quan bố trí

根据人事部的通知，下周一上午有什么安排？ Gēnjù rénshìbù de tōngzhī, xià zhōuyī shàngwǔ yǒu shénme ānpái? — Theo thông báo của phòng nhân sự, sáng thứ Hai tuần tới có lịch gì?

安排员工体检。 Ānpái yuángōng tǐjiǎn. — Bố trí khám sức khỏe cho nhân viên.

- `question_zh` · 人事通知下周一上午安排什么？ → 根据人事部的通知，下周一上午有什么安排？
- `question_pinyin` · Rénshì tōngzhī xià zhōuyī shàngwǔ ānpái shénme? → Gēnjù rénshìbù de tōngzhī, xià zhōuyī shàngwǔ yǒu shénme ānpái?
- `question_vi` · Nhân sự thông báo sáng thứ hai tuần tới bố trí gì? → Theo thông báo của phòng nhân sự, sáng thứ Hai tuần tới có lịch gì?

Cải thiện cách hỏi lịch theo thông báo của phòng nhân sự.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-035 · v_hsk25_1636 · 少量 · FIXED

Bài 16 · Hỏi lượng vật liệu cho buổi làm mẫu

第一次试做要准备很多材料吗？ Dì yī cì shìzuò yào zhǔnbèi hěn duō cáiliào ma? — Lần thử làm đầu tiên có cần chuẩn bị nhiều vật liệu không?

只是做个演示，准备少量材料就行。 Zhǐ shì zuò ge yǎnshì, zhǔnbèi shǎoliàng cáiliào jiù xíng. — Chỉ làm mẫu thôi, chuẩn bị ít vật liệu là được.

- `new_context_vi` · Hỏi số lượng mẫu thử → Hỏi lượng vật liệu cho buổi làm mẫu
- `model_zh` · 这里只是演示，准备少量材料就可以了。 → 只是做个演示，准备少量材料就行。
- `model_pinyin` · Zhèlǐ zhǐ shì yǎnshì, zhǔnbèi shǎoliàng cáiliào jiù kěyǐ le. → Zhǐ shì zuò ge yǎnshì, zhǔnbèi shǎoliàng cáiliào jiù xíng.
- `model_vi` · Đây chỉ là trình diễn, chuẩn bị một ít vật liệu là được. → Chỉ làm mẫu thôi, chuẩn bị ít vật liệu là được.

Tiêu đề phải nói lượng vật liệu cần chuẩn bị, không phải số mẫu. Rút gọn lời đáp khi làm mẫu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-036 · v_hsk25_1011 · 办理 · PASS

Bài 28 · Hỏi chỗ làm thẻ nhân viên

新员工的工作证在哪儿办？ Xīn yuángōng de gōngzuòzhèng zài nǎr bàn? — Thẻ công tác của nhân viên mới làm ở đâu?

可以到人事部办理。 Kěyǐ dào rénshìbù bànlǐ. — Có thể đến phòng nhân sự làm thủ tục.


办理 chỉ hành động làm thủ tục tại bộ phận nhân sự.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-037 · v_hsk25_1240 · 高于 · FIXED

Bài 2 · Đọc số liệu so mốc

这次测得的数值是十二，参考值是十，该怎么描述？ Zhè cì cèdé de shùzhí shì shí'èr, cānkǎozhí shì shí, gāi zěnme miáoshù? — Giá trị đo được lần này là mười hai, mốc tham chiếu là mười, nên mô tả thế nào?

测量结果高于参考值。 Cèliáng jiéguǒ gāoyú cānkǎozhí. — Kết quả đo cao hơn giá trị tham chiếu.

- `question_zh` · 这次测量是十二，参考值是十，怎么描述？ → 这次测得的数值是十二，参考值是十，该怎么描述？
- `question_pinyin` · Zhè cì cèliáng shì shí'èr, cānkǎozhí shì shí, zěnme miáoshù? → Zhè cì cèdé de shùzhí shì shí'èr, cānkǎozhí shì shí, gāi zěnme miáoshù?
- `question_vi` · Lần đo này là mười hai, giá trị tham chiếu là mười, mô tả thế nào? → Giá trị đo được lần này là mười hai, mốc tham chiếu là mười, nên mô tả thế nào?

Đặt con số sau động từ đo được để so sánh với giá trị tham chiếu, không kết luận chất lượng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-038 · v_hsk25_1076 · 车位 · FIXED

Bài 18 · Hỏi chỗ đỗ xe của khách

客户开车来了，可以把车停在哪儿？ Kèhù kāichē lái le, kěyǐ bǎ chē tíng zài nǎr? — Khách lái xe đến rồi, có thể đỗ xe ở đâu?

门口还有一个车位。 Ménkǒu hái yǒu yí ge chēwèi. — Ở cổng vẫn còn một chỗ đỗ xe.

- `question_zh` · 客户开车来了，车停在哪里？ → 客户开车来了，可以把车停在哪儿？
- `question_pinyin` · Kèhù kāichē lái le, chē tíng zài nǎlǐ? → Kèhù kāichē lái le, kěyǐ bǎ chē tíng zài nǎr?
- `question_vi` · Khách lái xe đến rồi, xe đỗ ở đâu? → Khách lái xe đến rồi, có thể đỗ xe ở đâu?
- `model_zh` · 门口还有一个空车位。 → 门口还有一个车位。
- `model_pinyin` · Ménkǒu hái yǒu yí ge kōng chēwèi. → Ménkǒu hái yǒu yí ge chēwèi.
- `model_vi` · Ở cổng còn một chỗ đỗ xe trống. → Ở cổng vẫn còn một chỗ đỗ xe.

Hỏi chỗ có thể đỗ xe, tránh hiểu là đang tìm xe đã đỗ. Diễn đạt còn chỗ mà không cần 空 đa âm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-039 · v_hsk25_1414 · 聚餐 · PASS

Bài 31 · Hỏi hoạt động nhóm cuối tháng

部门月底有什么集体活动？ Bùmén yuèdǐ yǒu shénme jítǐ huódòng? — Cuối tháng bộ phận có hoạt động tập thể gì?

大家准备一起聚餐。 Dàjiā zhǔnbèi yìqǐ jùcān. — Mọi người định cùng nhau ăn một bữa.


聚餐 tả buổi ăn tập thể của bộ phận vào cuối tháng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-040 · v_hsk25_1151 · 低温 · FIXED

Bài 21 · Đọc nhãn điều kiện bảo quản

包装上写着这批货要怎么保存？ Bāozhuāng shàng xiězhe zhè pī huò yào zěnme bǎocún? — Bao bì ghi cần bảo quản lô hàng này thế nào?

写着低温保存，具体要求要看说明。 Xiězhe dīwēn bǎocún, jùtǐ yāoqiú yào kàn shuōmíng. — Ghi bảo quản ở nhiệt độ thấp, yêu cầu cụ thể phải xem hướng dẫn.

- `question_zh` · 这批货的包装上写着需要什么环境？ → 包装上写着这批货要怎么保存？
- `question_pinyin` · Zhè pī huò de bāozhuāng shàng xiězhe xūyào shénme huánjìng? → Bāozhuāng shàng xiězhe zhè pī huò yào zěnme bǎocún?
- `question_vi` · Trên bao bì lô hàng này ghi cần môi trường thế nào? → Bao bì ghi cần bảo quản lô hàng này thế nào?

Hỏi thẳng cách bảo quản ghi trên bao bì, không tự bổ sung ngưỡng nhiệt độ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-041 · v_hsk25_1587 · 青年 · PASS

Bài 25 · Đọc thông báo đối tượng tham gia

这个志愿活动主要邀请哪些人？ Zhège zhìyuàn huódòng zhǔyào yāoqǐng nǎxiē rén? — Hoạt động tình nguyện này chủ yếu mời những ai?

主要邀请青年参加。 Zhǔyào yāoqǐng qīngnián cānjiā. — Chủ yếu mời thanh niên tham gia.


青年 là nhóm người được mời, không áp giới hạn tuổi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-042 · v_hsk25_1682 · 首都 · PASS

Bài 13 · Nói kiến thức địa lý

北京在中国是什么样的城市？ Běijīng zài Zhōngguó shì shénme yàng de chéngshì? — Bắc Kinh là thành phố như thế nào ở Trung Quốc?

北京是中国的首都。 Běijīng shì Zhōngguó de shǒudū. — Bắc Kinh là thủ đô của Trung Quốc.


首都 nêu vai trò của Bắc Kinh trong câu trả lời địa lý.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-043 · v_hsk25_1230 · 感人 · FIXED

Bài 60 · Nhận xét truyện

这个故事为什么让你哭了？ Zhège gùshi wèishénme ràng nǐ kū le? — Sao câu chuyện này khiến bạn khóc?

因为结尾特别感人。 Yīnwèi jiéwěi tèbié gǎnrén. — Vì đoạn kết rất cảm động.

- `question_zh` · 这篇故事为什么让你哭了？ → 这个故事为什么让你哭了？
- `question_pinyin` · Zhè piān gùshi wèishénme ràng nǐ kū le? → Zhège gùshi wèishénme ràng nǐ kū le?
- `usage_note_vi` · 故事感人, 人感动: vật/tình tiết gây xúc động vs người cảm thấy xúc động. → 故事很感人 nghĩa là câu chuyện gây xúc động. 我很感动 diễn tả cảm xúc của người nghe.

Dùng lượng từ 个 thông dụng cho câu chuyện. Nhấn mạnh tác nhân 感人 và cảm xúc 感动.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-044 · v_hsk25_1022 · 北部 · FIXED

Bài 21 · Mô tả vị trí vùng

从地图上看，这个地区位于全国的什么位置？ Cóng dìtú shàng kàn, zhège dìqū wèiyú quánguó de shénme wèizhi? — Nhìn trên bản đồ, khu vực này nằm ở vị trí nào trong cả nước?

它位于这个国家的北部。 Tā wèiyú zhège guójiā de běibù. — Nó nằm ở miền bắc của quốc gia này.

- `question_zh` · 这个地区在地图上靠近国家的哪一边？ → 从地图上看，这个地区位于全国的什么位置？
- `question_pinyin` · Zhège dìqū zài dìtú shàng kàojìn guójiā de nǎ yì biān? → Cóng dìtú shàng kàn, zhège dìqū wèiyú quánguó de shénme wèizhi?
- `question_vi` · Khu vực này trên bản đồ gần phía nào của quốc gia? → Nhìn trên bản đồ, khu vực này nằm ở vị trí nào trong cả nước?

Bỏ kết hợp gượng 靠近国家的哪一边 và hỏi trực tiếp vị trí trong nước.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-045 · v_hsk25_1512 · 民族 · FIXED

Bài 17 · Nói nội dung triển lãm văn hóa

这次文化展览有什么内容？ Zhè cì wénhuà zhǎnlǎn yǒu shénme nèiróng? — Triển lãm văn hóa lần này có nội dung gì?

展示不同民族的服装和音乐。 Zhǎnshì bùtóng mínzú de fúzhuāng hé yīnyuè. — Giới thiệu trang phục và âm nhạc của nhiều dân tộc khác nhau.

- `model_vi` · Trưng bày trang phục và âm nhạc của các dân tộc khác nhau. → Giới thiệu trang phục và âm nhạc của nhiều dân tộc khác nhau.

Dùng giới thiệu để bao gồm cả âm nhạc và trang phục, tránh cụm trưng bày âm nhạc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-046 · v_hsk25_1766 · 往往 · FIXED

Bài 4 · Thảo luận thói quen học từ

为什么学完的词还要复习？ Wèishénme xué wán de cí hái yào fùxí? — Vì sao học từ rồi vẫn cần ôn lại?

因为不复习的话，学过的词往往很快就忘了。 Yīnwèi bú fùxí de huà, xuéguo de cí wǎngwǎng hěn kuài jiù wàng le. — Vì nếu không ôn, ta thường quên rất nhanh những từ đã học.

- `question_vi` · Vì sao từ học xong vẫn phải ôn? → Vì sao học từ rồi vẫn cần ôn lại?
- `model_vi` · Vì nếu không ôn lại, những từ đã học thường sẽ nhanh chóng quên mất. → Vì nếu không ôn, ta thường quên rất nhanh những từ đã học.

Sửa chủ thể quên từ trong câu tiếng Việt, giữ sắc thái thường gặp của 往往.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-047 · v_hsk25_1890 · 友情 · FIXED

Bài 24 · Nói về kỷ niệm trại hè

这次夏令营给你留下了什么珍贵的东西？ Zhè cì xiàlìngyíng gěi nǐ liúxià le shénme zhēnguì de dōngxi? — Trại hè lần này để lại cho bạn điều gì quý giá?

我收获了一份珍贵的友情。 Wǒ shōuhuò le yí fèn zhēnguì de yǒuqíng. — Tôi có được một tình bạn quý giá.

- `new_context_vi` · Nói điều quý ở bạn bè → Nói về kỷ niệm trại hè
- `question_zh` · 你最珍惜这段经历里的什么？ → 这次夏令营给你留下了什么珍贵的东西？
- `question_pinyin` · Nǐ zuì zhēnxī zhè duàn jīnglì lǐ de shénme? → Zhè cì xiàlìngyíng gěi nǐ liúxià le shénme zhēnguì de dōngxi?
- `question_vi` · Bạn trân trọng điều gì nhất trong trải nghiệm này? → Trại hè lần này để lại cho bạn điều gì quý giá?
- `model_zh` · 我最珍惜和朋友之间的友情。 → 我收获了一份珍贵的友情。
- `model_pinyin` · Wǒ zuì zhēnxī hé péngyou zhījiān de yǒuqíng. → Wǒ shōuhuò le yí fèn zhēnguì de yǒuqíng.
- `model_vi` · Tôi trân trọng tình bạn giữa mình và các bạn nhất. → Tôi có được một tình bạn quý giá.

Bỏ lặp bạn bè và tình bạn, xác định trải nghiệm trại hè để câu đáp cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-048 · v_hsk25_1355 · 江 · PASS

Bài 23 · Miêu tả tuyến tham quan

坐船的时候可以看到什么？ Zuò chuán de shíhou kěyǐ kàndào shénme? — Khi đi thuyền có thể nhìn thấy gì?

可以看到江两岸的风景。 Kěyǐ kàndào jiāng liǎng'àn de fēngjǐng. — Có thể nhìn thấy phong cảnh hai bên bờ sông lớn.


江两岸 chỉ cảnh hai bờ nhìn từ thuyền, khác đứng trên cầu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-049 · v_hsk25_1286 · 寒冷 · PASS

Bài 21 · Mô tả khí hậu trong bài đọc

这个地方的冬天气候怎么样？ Zhège dìfang de dōngtiān qìhòu zěnmeyàng? — Khí hậu mùa đông của nơi này thế nào?

冬天比较寒冷。 Dōngtiān bǐjiào hánlěng. — Mùa đông khá lạnh giá.


寒冷 mô tả khí hậu mùa đông, ít khẩu ngữ hơn 冷.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B12-050 · v_hsk25_1958 · 中年 · PASS

Bài 25 · Đọc đặc điểm nhóm người trong khảo sát

这次调查主要关注哪个年龄段？ Zhè cì diàochá zhǔyào guānzhù nǎge niánlíngduàn? — Khảo sát này chủ yếu quan tâm nhóm tuổi nào?

主要关注中年人的生活。 Zhǔyào guānzhù zhōngniánrén de shēnghuó. — Chủ yếu quan tâm đời sống của người trung niên.


中年人 nêu đúng nhóm tuổi mà khảo sát quan tâm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 13 · 50 mục

### D02-B13-001 · v_hsk25_1122 · 打针 · PASS

Bài 42 · Hỏi người vừa đi khám

你今天去医院做了什么？ Nǐ jīntiān qù yīyuàn zuò le shénme? — Hôm nay bạn đến bệnh viện làm gì?

医生给我打针了。 Yīshēng gěi wǒ dǎzhēn le. — Bác sĩ đã tiêm cho tôi.


给我打针 làm rõ bác sĩ là người thực hiện hành động, khác phủ định ở bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-002 · v_hsk25_1442 · 快餐 · PASS

Bài 44 · Chọn món khi ít thời gian

中午只有半个小时，你想怎么吃？ Zhōngwǔ zhǐyǒu bàn ge xiǎoshí, nǐ xiǎng zěnme chī? — Buổi trưa chỉ có nửa tiếng, bạn muốn ăn thế nào?

我们去吃快餐吧。 Wǒmen qù chī kuàicān ba. — Chúng ta đi ăn đồ ăn nhanh nhé.


Giới hạn nửa tiếng giải thích lời đề nghị ăn nhanh.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-003 · v_hsk25_1169 · 堵车 · PASS

Bài 4 · Báo lý do đến muộn

你还有多久能到？ Nǐ hái yǒu duōjiǔ néng dào? — Còn bao lâu bạn mới đến được?

路上堵车了，可能还要二十分钟。 Lùshang dǔchē le, kěnéng hái yào èrshí fēnzhōng. — Đường tắc rồi, có lẽ cần thêm hai mươi phút.


堵车 là lý do ước tính đến muộn, 可能 giữ tính dự đoán.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-004 · v_hsk25_1121 · 打折 · FIXED

Bài 27 · Hỏi khuyến mãi

这本词典今天买划算吗？ Zhè běn cídiǎn jīntiān mǎi huásuàn ma? — Mua cuốn từ điển này hôm nay có lợi không?

今天打折，比平时便宜。 Jīntiān dǎzhé, bǐ píngshí piányi. — Hôm nay giảm giá, rẻ hơn bình thường.

- `question_zh` · 这件衣服今天便宜吗？ → 这本词典今天买划算吗？
- `question_pinyin` · Zhè jiàn yīfu jīntiān piányi ma? → Zhè běn cídiǎn jīntiān mǎi huásuàn ma?
- `question_vi` · Bộ quần áo này hôm nay có rẻ không? → Mua cuốn từ điển này hôm nay có lợi không?

件 chỉ một món đồ chứ không phải bộ. Đổi mặt hàng khỏi quần áo sale đã có trong bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-005 · v_hsk25_1514 · 母女 · PASS

Bài 25 · Hỏi quan hệ trong ảnh

照片上这两个人是什么关系？ Zhàopiàn shàng zhè liǎng ge rén shì shénme guānxi? — Hai người trong ảnh có quan hệ gì?

她们是母女。 Tāmen shì mǔnǚ. — Họ là hai mẹ con (mẹ và con gái).


母女 nêu rõ giới tính người con và quan hệ với mẹ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-006 · v_hsk25_1573 · 气温 · PASS

Bài 21 · Chuẩn bị đồ trước khi ra ngoài

今天出门需要带外套吗？ Jīntiān chūmén xūyào dài wàitào ma? — Hôm nay ra ngoài có cần mang áo khoác không?

最好带上，今天气温比较低。 Zuìhǎo dài shàng, jīntiān qìwēn bǐjiào dī. — Tốt nhất mang theo, nhiệt độ ngoài trời hôm nay khá thấp.


气温比较低 làm căn cứ mang áo khoác, khác 体温.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-007 · v_hsk25_1138 · 导游 · FIXED

Bài 23 · Hỏi dự định nghề nghiệp

你毕业以后想做什么工作？ Nǐ bìyè yǐhòu xiǎng zuò shénme gōngzuò? — Sau khi tốt nghiệp, bạn muốn làm nghề gì?

我想当导游，带游客参观我的家乡。 Wǒ xiǎng dāng dǎoyóu, dài yóukè cānguān wǒ de jiāxiāng. — Tôi muốn làm hướng dẫn viên, đưa du khách tham quan quê mình.

- `new_context_vi` · Hỏi người dẫn đoàn → Hỏi dự định nghề nghiệp
- `question_zh` · 这次旅行我们自己找路吗？ → 你毕业以后想做什么工作？
- `question_pinyin` · Zhè cì lǚxíng wǒmen zìjǐ zhǎo lù ma? → Nǐ bìyè yǐhòu xiǎng zuò shénme gōngzuò?
- `question_vi` · Chuyến đi này chúng ta tự tìm đường à? → Sau khi tốt nghiệp, bạn muốn làm nghề gì?
- `model_zh` · 不用，有导游带我们参观。 → 我想当导游，带游客参观我的家乡。
- `model_pinyin` · Bú yòng, yǒu dǎoyóu dài wǒmen cānguān. → Wǒ xiǎng dāng dǎoyóu, dài yóukè cānguān wǒ de jiāxiāng.
- `model_vi` · Không cần, có hướng dẫn viên dẫn chúng ta tham quan. → Tôi muốn làm hướng dẫn viên, đưa du khách tham quan quê mình.

Đổi từ người dẫn đoàn đi chơi ở bài gốc sang nghề muốn làm sau khi tốt nghiệp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-008 · v_hsk25_1502 · 美景 · FIXED

Bài 23 · Nói lý do chụp nhiều ảnh

你怎么拍了这么多照片？ Nǐ zěnme pāi le zhème duō zhàopiàn? — Sao bạn chụp nhiều ảnh thế?

因为我想把这里的美景拍下来。 Yīnwèi wǒ xiǎng bǎ zhèlǐ de měijǐng pāi xiàlai. — Vì tôi muốn chụp lại cảnh đẹp ở đây.

- `model_zh` · 因为不想错过这里的美景。 → 因为我想把这里的美景拍下来。
- `model_pinyin` · Yīnwèi bù xiǎng cuòguò zhèlǐ de měijǐng. → Yīnwèi wǒ xiǎng bǎ zhèlǐ de měijǐng pāi xiàlai.
- `model_vi` · Vì không muốn bỏ lỡ cảnh đẹp ở đây. → Vì tôi muốn chụp lại cảnh đẹp ở đây.

Lý do chụp ảnh là muốn lưu lại cảnh đẹp, không phải tránh bỏ lỡ cảnh đang nhìn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-009 · v_hsk25_1091 · 出行 · PASS

Bài 21 · Chọn phương tiện đi chơi

周末出去玩，你一般怎么去？ Zhōumò chūqu wán, nǐ yìbān zěnme qù? — Cuối tuần ra ngoài chơi bạn thường đi bằng gì?

我一般选择坐地铁出行。 Wǒ yìbān xuǎnzé zuò dìtiě chūxíng. — Tôi thường chọn đi lại bằng tàu điện ngầm.


坐地铁出行 nêu phương tiện di chuyển cuối tuần.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-010 · v_hsk25_1665 · 十字路口 · PASS

Bài 18 · Chỉ vị trí quán

那家餐厅在这条路的什么地方？ Nà jiā cāntīng zài zhè tiáo lù de shénme dìfang? — Nhà hàng đó ở chỗ nào trên đường này?

在前面那个十字路口的右边。 Zài qiánmian nàge shízìlùkǒu de yòubian. — Ở bên phải ngã tư phía trước.


十字路口 làm mốc chỉ đường và phân biệt bên phải.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-011 · v_hsk25_1957 · 中餐 · PASS

Bài 46 · Chọn kiểu món ăn

今晚你想吃西餐还是别的？ Jīnwǎn nǐ xiǎng chī xīcān háishi bié de? — Tối nay bạn muốn ăn món Âu hay món khác?

我想吃中餐，比如饺子。 Wǒ xiǎng chī zhōngcān, bǐrú jiǎozi. — Tôi muốn ăn đồ Trung Quốc, ví dụ sủi cảo.


Đối lập 西餐 xác định 中餐 là món Trung, ví dụ 饺子 phù hợp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-012 · v_hsk25_1123 · 大巴 · FIXED

Bài 23 · Chọn phương tiện dự họp lớp

去参加同学聚会的人这么多，怎么一起去？ Qù cānjiā tóngxué jùhuì de rén zhème duō, zěnme yìqǐ qù? — Đông người đi họp lớp thế này, làm sao đi cùng nhau được?

我们可以坐大巴。 Wǒmen kěyǐ zuò dàbā. — Chúng ta có thể đi xe khách lớn.

- `new_context_vi` · Hỏi phương tiện đến khu tham quan → Chọn phương tiện dự họp lớp
- `question_zh` · 这么多人怎么一起去？ → 去参加同学聚会的人这么多，怎么一起去？
- `question_pinyin` · Zhème duō rén zěnme yìqǐ qù? → Qù cānjiā tóngxué jùhuì de rén zhème duō, zěnme yìqǐ qù?
- `question_vi` · Nhiều người như vậy làm sao cùng đi? → Đông người đi họp lớp thế này, làm sao đi cùng nhau được?

Chuyển sang bài toán di chuyển trong ngày họp lớp để khác đi khu tham quan ở bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-013 · v_hsk25_1477 · 零花钱 · FIXED

Bài 59 · Hỏi con lấy tiền đâu để mua đồ chơi

孩子过生日想买玩具，钱从哪儿来？ Háizi guò shēngrì xiǎng mǎi wánjù, qián cóng nǎr lái? — Cậu bé muốn mua đồ chơi dịp sinh nhật, tiền lấy ở đâu ra?

他准备花自己存下来的零花钱。 Tā zhǔnbèi huā zìjǐ cún xiàlai de línghuāqián. — Em ấy định dùng khoản tiền tiêu vặt đã để dành.

- `new_context_vi` · Hỏi mục tiêu tiết kiệm của trẻ → Hỏi con lấy tiền đâu để mua đồ chơi
- `question_vi` · Trẻ muốn mua đồ chơi sinh nhật, tiền lấy từ đâu? → Cậu bé muốn mua đồ chơi dịp sinh nhật, tiền lấy ở đâu ra?
- `model_vi` · Em ấy định tiêu tiền tiêu vặt mình đã để dành. → Em ấy định dùng khoản tiền tiêu vặt đã để dành.

Chỉnh tình huống hỏi nguồn tiền và bản dịch Việt tránh lặp từ tiêu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-014 · v_hsk25_1556 · 乒乓球 · PASS

Bài 56 · Hỏi môn thể thao trong nhà

下雨了，我们还能做什么运动？ Xiàyǔ le, wǒmen hái néng zuò shénme yùndòng? — Trời mưa rồi, chúng ta còn có thể chơi môn thể thao nào?

可以在室内打乒乓球。 Kěyǐ zài shìnèi dǎ pīngpāngqiú. — Có thể chơi bóng bàn trong nhà.


打乒乓球 đi đúng với địa điểm trong nhà khi trời mưa.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-015 · v_hsk25_1516 · 母子 · PASS

Bài 43 · Nhận biết quan hệ gia đình

照片里那个女人和小男孩是什么关系？ Zhàopiàn lǐ nàge nǚrén hé xiǎo nánhái shì shénme guānxi? — Người phụ nữ và cậu bé trong ảnh có quan hệ gì?

他们是母子。 Tāmen shì mǔzǐ. — Họ là hai mẹ con (mẹ và con trai).


母子 là mẹ và con trai trong ảnh, khác cặp mẹ và con gái.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-016 · v_hsk25_1625 · 入住 · FIXED

Bài 23 · Hỏi việc cần làm khi mới đến khách sạn

你到了酒店以后准备先做什么？ Nǐ dào le jiǔdiàn yǐhòu zhǔnbèi xiān zuò shénme? — Đến khách sạn rồi bạn định làm gì trước?

我先办理入住手续。 Wǒ xiān bànlǐ rùzhù shǒuxù. — Tôi làm thủ tục nhận phòng trước.

- `new_context_vi` · Hỏi giờ nhận phòng → Hỏi việc cần làm khi mới đến khách sạn

Câu hỏi hỏi việc đầu tiên khi đến khách sạn, không hỏi giờ nhận phòng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-017 · v_hsk25_1385 · 结账 · FIXED

Bài 8 · Tìm quầy thanh toán trong siêu thị

东西都选好了，接下来去哪儿？ Dōngxi dōu xuǎn hǎo le, jiēxiàlái qù nǎr? — Chọn đồ xong rồi, tiếp theo đi đâu đây?

去收银台结账吧。 Qù shōuyíntái jiézhàng ba. — Ra quầy thu ngân thanh toán nhé.

- `new_context_vi` · Gọi thanh toán sau bữa ăn → Tìm quầy thanh toán trong siêu thị
- `question_zh` · 菜都吃完了，我们现在走吗？ → 东西都选好了，接下来去哪儿？
- `question_pinyin` · Cài dōu chī wán le, wǒmen xiànzài zǒu ma? → Dōngxi dōu xuǎn hǎo le, jiēxiàlái qù nǎr?
- `question_vi` · Ăn xong hết rồi, bây giờ mình đi à? → Chọn đồ xong rồi, tiếp theo đi đâu đây?
- `model_zh` · 等一下，我先去结账。 → 去收银台结账吧。
- `model_pinyin` · Děng yíxià, wǒ xiān qù jiézhàng. → Qù shōuyíntái jiézhàng ba.
- `model_vi` · Đợi một chút, tôi đi thanh toán trước. → Ra quầy thu ngân thanh toán nhé.
- `usage_note_vi` · 结账 trả hóa đơn, tương đương 买单 trong ngữ cảnh nhà hàng. → 结账 là thanh toán hóa đơn. 收银台 là quầy thu ngân.

Chuyển từ thanh toán ở nhà hàng cùng bài gốc sang hỏi nơi thanh toán trong siêu thị.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-018 · v_hsk25_1068 · 茶叶 · PASS

Bài 47 · Chọn món quà đặc sản

到这儿旅游，你想带什么礼物回去？ Dào zhèr lǚyóu, nǐ xiǎng dài shénme lǐwù huíqu? — Đến đây du lịch, bạn muốn mang quà gì về?

我想带两盒当地的茶叶。 Wǒ xiǎng dài liǎng hé dāngdì de cháyè. — Tôi muốn mang hai hộp trà lá địa phương.


两盒当地的茶叶 mô tả trà làm quà và 这儿 thể hiện âm cuốn lưỡi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-019 · v_hsk25_1009 · 白酒 · PASS

Bài 44 · Phân biệt đồ uống trên thực đơn

菜单上的这瓶酒是葡萄酒吗？ Càidān shàng de zhè píng jiǔ shì pútaojiǔ ma? — Chai rượu này trên thực đơn là vang nho à?

不是，这是中国白酒。 Bú shì, zhè shì Zhōngguó báijiǔ. — Không, đây là rượu trắng chưng cất của Trung Quốc.


白酒 được dịch đúng rượu trắng chưng cất, tránh nhầm vang trắng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-020 · v_hsk25_1887 · 游玩 · PASS

Bài 23 · Hỏi kế hoạch đi tham quan

周末你们还要去那个公园吗？ Zhōumò nǐmen hái yào qù nàge gōngyuán ma? — Cuối tuần các bạn còn định đi công viên đó không?

对，我们打算在公园游玩半天。 Duì, wǒmen dǎsuàn zài gōngyuán yóuwán bàn tiān. — Đúng, chúng tôi định vui chơi ở công viên nửa ngày.


游玩半天 trả lời dự định ở công viên và khoảng thời gian.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-021 · v_hsk25_1401 · 景点 · FIXED

Bài 23 · Hỏi phạm vi sử dụng vé tham quan

买一张票可以参观几个地方？ Mǎi yì zhāng piào kěyǐ cānguān jǐ ge dìfang? — Mua một vé có thể tham quan mấy nơi?

这张票可以用来参观三个景点。 Zhè zhāng piào kěyǐ yòng lái cānguān sān ge jǐngdiǎn. — Vé này dùng để tham quan ba địa điểm.

- `new_context_vi` · Hỏi còn chỗ nào đáng xem → Hỏi phạm vi sử dụng vé tham quan
- `question_zh` · 我们下午还有时间，可以去哪儿？ → 买一张票可以参观几个地方？
- `question_pinyin` · Wǒmen xiàwǔ hái yǒu shíjiān, kěyǐ qù nǎr? → Mǎi yì zhāng piào kěyǐ cānguān jǐ ge dìfang?
- `question_vi` · Chiều còn thời gian, chúng ta có thể đi đâu? → Mua một vé có thể tham quan mấy nơi?
- `model_zh` · 附近还有一个有名的景点。 → 这张票可以用来参观三个景点。
- `model_pinyin` · Fùjìn hái yǒu yí ge yǒumíng de jǐngdiǎn. → Zhè zhāng piào kěyǐ yòng lái cānguān sān ge jǐngdiǎn.
- `model_vi` · Gần đây còn một điểm tham quan nổi tiếng. → Vé này dùng để tham quan ba địa điểm.

Chuyển sang đọc vé để phân biệt một điểm tham quan với cả khu, khác tìm cảnh đẹp gần đó như bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-022 · v_hsk25_1295 · 红包 · FIXED

Bài 19 · Chuẩn bị quà cưới cho bạn

朋友结婚，你打算送什么？ Péngyou jiéhūn, nǐ dǎsuàn sòng shénme? — Bạn định tặng gì khi một người bạn kết hôn?

我准备给他们一个红包。 Wǒ zhǔnbèi gěi tāmen yí ge hóngbāo. — Tôi định tặng họ một phong bao mừng cưới.

- `new_context_vi` · Nói tập tục mừng tuổi → Chuẩn bị quà cưới cho bạn
- `question_zh` · 春节时长辈一般给孩子什么？ → 朋友结婚，你打算送什么？
- `question_pinyin` · Chūnjié shí zhǎngbèi yìbān gěi háizi shénme? → Péngyou jiéhūn, nǐ dǎsuàn sòng shénme?
- `question_vi` · Dịp Tết người lớn tuổi thường cho trẻ gì? → Bạn định tặng gì khi một người bạn kết hôn?
- `model_zh` · 通常会给孩子红包。 → 我准备给他们一个红包。
- `model_pinyin` · Tōngcháng huì gěi háizi hóngbāo. → Wǒ zhǔnbèi gěi tāmen yí ge hóngbāo.
- `model_vi` · Thường sẽ lì xì cho trẻ. → Tôi định tặng họ một phong bao mừng cưới.

Đổi tập tục mừng tuổi đã có ở bài gốc thành lời mừng đám cưới, không quy định bắt buộc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-023 · v_hsk25_1306 · 换乘 · PASS

Bài 3 · Hỏi có cần đổi tàu

坐这趟地铁可以直接到吗？ Zuò zhè tàng dìtiě kěyǐ zhíjiē dào ma? — Đi chuyến tàu điện này có đến thẳng không?

不行，要在下一站换乘。 Bù xíng, yào zài xià yí zhàn huànchéng. — Không, phải đổi tuyến ở ga tiếp theo.


换乘 diễn đạt đổi tuyến tàu điện và 下一站 có biến điệu yí.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-024 · v_hsk25_1685 · 售票员 · FIXED

Bài 49 · Tìm người để hỏi về chuyến xe cuối

我想问一下末班车的时间，找谁？ Wǒ xiǎng wèn yíxià mòbānchē de shíjiān, zhǎo shéi? — Tôi muốn biết giờ chuyến xe cuối thì nên hỏi ai?

你可以问那边的售票员。 Nǐ kěyǐ wèn nàbiān de shòupiàoyuán. — Bạn có thể hỏi nhân viên bán vé đằng kia.

- `new_context_vi` · Hỏi nơi hỏi giờ xe → Tìm người để hỏi về chuyến xe cuối
- `question_vi` · Tôi muốn hỏi giờ chuyến xe cuối, hỏi ai? → Tôi muốn biết giờ chuyến xe cuối thì nên hỏi ai?

Cần tìm đúng người có thể hỏi, không phải địa điểm. Diễn đạt câu hỏi Việt gọn hơn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-025 · v_hsk25_1765 · 网购 · PASS

Bài 48 · Hỏi cách mua đồ khi bận

你工作这么忙，平时怎么买生活用品？ Nǐ gōngzuò zhème máng, píngshí zěnme mǎi shēnghuó yòngpǐn? — Bạn bận việc như thế, bình thường mua đồ sinh hoạt thế nào?

我平时喜欢网购。 Wǒ píngshí xǐhuan wǎnggòu. — Bình thường tôi thích mua hàng trực tuyến.


网购 là cách mua đồ sinh hoạt khi bận công việc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-026 · v_hsk25_1304 · 坏处 · FIXED

Bài 44 · Bàn tác hại ghi chép trùng

同一组数据反复手工输入有什么问题？ Tóng yì zǔ shùjù fǎnfù shǒugōng shūrù yǒu shénme wèntí? — Nhập thủ công cùng một bộ dữ liệu nhiều lần có vấn đề gì?

坏处是容易出错，还浪费时间。 Huàichu shì róngyì chūcuò, hái làngfèi shíjiān. — Cách này có nhược điểm là dễ sai và tốn thời gian.

- `question_vi` · Nhập tay đi nhập lại cùng một bộ dữ liệu có vấn đề gì? → Nhập thủ công cùng một bộ dữ liệu nhiều lần có vấn đề gì?
- `model_pinyin` · Huàichù shì róngyì chūcuò, hái làngfèi shíjiān. → Huàichu shì róngyì chūcuò, hái làngfèi shíjiān.
- `model_vi` · Tác hại là dễ sai, còn lãng phí thời gian. → Cách này có nhược điểm là dễ sai và tốn thời gian.
- `usage_note_vi` · 坏处 đối lập 好处; nhận xét tình huống giả định. → 坏处 là mặt bất lợi, trái nghĩa với 好处. Trong khẩu ngữ, 处 ở hai từ này thường đọc nhẹ.

Sửa cách diễn đạt việc nhập lặp trong tiếng Việt và dùng âm nhẹ ở 处 khi nói tới bất lợi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-027 · v_hsk25_1553 · 皮鞋 · FIXED

Bài 27 · Chọn giày cho cuộc họp trang trọng

参加正式会议，穿什么鞋比较合适？ Cānjiā zhèngshì huìyì, chuān shénme xié bǐjiào héshì? — Đi họp trang trọng thì đi giày gì cho phù hợp?

可以穿黑色皮鞋。 Kěyǐ chuān hēisè píxié. — Có thể đi giày da màu đen.

- `new_context_vi` · Hỏi trang phục khi gặp khách → Chọn giày cho cuộc họp trang trọng
- `question_zh` · 正式会议穿什么鞋比较合适？ → 参加正式会议，穿什么鞋比较合适？
- `question_pinyin` · Zhèngshì huìyì chuān shénme xié bǐjiào héshì? → Cānjiā zhèngshì huìyì, chuān shénme xié bǐjiào héshì?
- `question_vi` · Họp trang trọng đi giày gì thì phù hợp hơn? → Đi họp trang trọng thì đi giày gì cho phù hợp?

Sửa tình huống đúng nội dung họp trang trọng, không tự thêm khách hàng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-028 · v_hsk25_1004 · 安检 · PASS

Bài 13 · Hỏi thủ tục cổng tiếp khách

来厂参观的客人进门前要做什么？ Lái chǎng cānguān de kèrén jìnmén qián yào zuò shénme? — Khách đến tham quan nhà máy trước khi vào cổng cần làm gì?

按这里的要求，先接受安检。 Àn zhèlǐ de yāoqiú, xiān jiēshòu ānjiǎn. — Theo yêu cầu ở đây, trước hết qua kiểm tra an ninh.


接受安检 đúng với thủ tục vào nhà máy giả định.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-029 · v_hsk25_1667 · 使馆 · FIXED

Bài 70 · Tìm nơi hỏi thông tin trước chuyến công tác

去国外参展，想了解签证要求，可以问谁？ Qù guówài cānzhǎn, xiǎng liǎojiě qiānzhèng yāoqiú, kěyǐ wèn shéi? — Đi dự triển lãm ở nước ngoài, muốn tìm hiểu yêu cầu thị thực thì có thể hỏi ai?

可以先向有关使馆咨询。 Kěyǐ xiān xiàng yǒuguān shǐguǎn zīxún. — Có thể hỏi đại sứ quán liên quan trước.

- `new_context_vi` · Hỏi cơ quan cần liên hệ chuyến công tác → Tìm nơi hỏi thông tin trước chuyến công tác
- `question_zh` · 出国参展的签证信息应该向哪里确认？ → 去国外参展，想了解签证要求，可以问谁？
- `question_pinyin` · Chūguó cānzhǎn de qiānzhèng xìnxī yīnggāi xiàng nǎlǐ quèrèn? → Qù guówài cānzhǎn, xiǎng liǎojiě qiānzhèng yāoqiú, kěyǐ wèn shéi?
- `question_vi` · Thông tin thị thực đi triển lãm nước ngoài nên xác nhận ở đâu? → Đi dự triển lãm ở nước ngoài, muốn tìm hiểu yêu cầu thị thực thì có thể hỏi ai?
- `model_vi` · Có thể hỏi cơ quan đại sứ/lãnh sự liên quan trước. → Có thể hỏi đại sứ quán liên quan trước.
- `usage_note_vi` · 使馆 chỉ cơ quan đại diện ngoại giao; 大使馆 đại sứ quán, 领事馆 lãnh sự quán. → 使馆 trong câu này chỉ đại sứ quán. Lãnh sự quán là 领事馆.

Không đánh đồng 使馆 và lãnh sự quán. Dùng câu hỏi tự nhiên về nơi có thể hỏi thông tin.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-030 · v_hsk25_1476 · 零下 · FIXED

Bài 21 · Đọc màn hình nhiệt độ kho

屏幕上显示的是负八度，还可以怎么说？ Píngmù shàng xiǎnshì de shì fù bā dù, hái kěyǐ zěnme shuō? — Màn hình hiển thị âm tám độ, còn có thể nói cách nào khác?

可以说零下八度。 Kěyǐ shuō língxià bā dù. — Có thể nói là tám độ dưới không.

- `question_zh` · 显示器上写着负五度，怎么说？ → 屏幕上显示的是负八度，还可以怎么说？
- `question_pinyin` · Xiǎnshìqì shàng xiězhe fù wǔ dù, zěnme shuō? → Píngmù shàng xiǎnshì de shì fù bā dù, hái kěyǐ zěnme shuō?
- `question_vi` · Màn hình ghi âm năm độ, nói thế nào? → Màn hình hiển thị âm tám độ, còn có thể nói cách nào khác?
- `model_zh` · 这里显示零下五度。 → 可以说零下八度。
- `model_pinyin` · Zhèlǐ xiǎnshì língxià wǔ dù. → Kěyǐ shuō língxià bā dù.
- `model_vi` · Ở đây hiển thị năm độ dưới không. → Có thể nói là tám độ dưới không.
- `usage_note_vi` · 零下五度 = âm 5 độ; số giả định, không quy định bảo quản. → 零下八度 nghĩa là âm tám độ. 零下 đứng trước số chỉ nhiệt độ.

Đổi số giả định để tránh lặp lại số ở bài gốc. Bỏ cách dịch mơ hồ ghi âm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-031 · v_hsk25_1366 · 降温 · FIXED

Bài 11 · Hỏi xu hướng nhiệt độ phòng

把空调温度调低以后，会议室有什么变化？ Bǎ kōngtiáo wēndù tiáodī yǐhòu, huìyìshì yǒu shénme biànhuà? — Sau khi hạ nhiệt độ cài đặt trên điều hòa, phòng họp có gì thay đổi?

会议室开始降温了。 Huìyìshì kāishǐ jiàngwēn le. — Phòng họp bắt đầu hạ nhiệt rồi.

- `question_zh` · 空调调低以后，会议室有什么变化？ → 把空调温度调低以后，会议室有什么变化？
- `question_pinyin` · Kōngtiáo tiáodī yǐhòu, huìyìshì yǒu shénme biànhuà? → Bǎ kōngtiáo wēndù tiáodī yǐhòu, huìyìshì yǒu shénme biànhuà?
- `question_vi` · Sau khi chỉnh điều hòa thấp hơn, phòng họp có thay đổi gì? → Sau khi hạ nhiệt độ cài đặt trên điều hòa, phòng họp có gì thay đổi?

Chỉ rõ đại lượng được chỉnh là nhiệt độ cài đặt trên điều hòa, dùng đúng âm tiáo.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-032 · v_hsk25_1236 · 高价 · FIXED

Bài 27 · Giải thích vì sao chưa chấp nhận báo giá

为什么暂时不接受这个报价？ Wèishénme zànshí bù jiēshòu zhège bàojià? — Vì sao tạm thời chưa chấp nhận báo giá này?

我们不想以高价购买这批货。 Wǒmen bù xiǎng yǐ gāojià gòumǎi zhè pī huò. — Chúng ta không muốn mua lô hàng này với giá cao.

- `new_context_vi` · So sánh giá nhà cung cấp → Giải thích vì sao chưa chấp nhận báo giá

Nội dung nêu lý do chưa chấp nhận báo giá, không so nhiều nhà cung cấp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-033 · v_hsk25_1640 · 摄氏度 · FIXED

Bài 21 · Đọc đầy đủ số đo 25 °C trên phiếu

这张表上的温度应该怎么读？ Zhè zhāng biǎo shàng de wēndù yīnggāi zěnme dú? — Nên đọc nhiệt độ trên phiếu này thế nào?

温度是二十五摄氏度。 Wēndù shì èrshíwǔ shèshìdù. — Nhiệt độ là hai mươi lăm độ C.

- `new_context_vi` · Đọc đơn vị nhiệt độ → Đọc đầy đủ số đo 25 °C trên phiếu
- `question_zh` · 摄氏温标的单位叫什么？ → 这张表上的温度应该怎么读？
- `question_pinyin` · Shèshì wēnbiāo de dānwèi jiào shénme? → Zhè zhāng biǎo shàng de wēndù yīnggāi zěnme dú?
- `question_vi` · Đơn vị của thang nhiệt độ Celsius gọi là gì? → Nên đọc nhiệt độ trên phiếu này thế nào?
- `model_zh` · 这个单位叫摄氏度。 → 温度是二十五摄氏度。
- `model_pinyin` · Zhège dānwèi jiào shèshìdù. → Wēndù shì èrshíwǔ shèshìdù.
- `model_vi` · Đơn vị này gọi là độ C. → Nhiệt độ là hai mươi lăm độ C.

Dùng tình huống đọc số ghi trên phiếu để tránh gợi sẵn hai chữ của từ đích và thuật ngữ khó 温标.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-034 · v_hsk25_1075 · 车速 · PASS

Bài 18 · Đọc chỉ số trên xe giao hàng

记录里的每小时四十公里指什么？ Jìlù lǐ de měi xiǎoshí sìshí gōnglǐ zhǐ shénme? — Bốn mươi kilômét một giờ trong sổ ghi chép chỉ gì?

那是当时记录的车速。 Nà shì dāngshí jìlù de chēsù. — Đó là tốc độ xe ghi lại lúc đó.


车速 là đại lượng tương ứng với số kilômét mỗi giờ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-035 · v_hsk25_1369 · 交警 · FIXED

Bài 18 · Hỏi đường vào kho khi giao hàng

司机找不到仓库的入口，可以问谁？ Sījī zhǎo bu dào cāngkù de rùkǒu, kěyǐ wèn shéi? — Tài xế không tìm thấy lối vào kho, có thể hỏi ai?

可以问问路口的交警。 Kěyǐ wènwen lùkǒu de jiāojǐng. — Có thể hỏi cảnh sát giao thông ở giao lộ.

- `new_context_vi` · Phối hợp giao hàng khi đường bị điều tiết → Hỏi đường vào kho khi giao hàng
- `question_zh` · 司机说前面有人指挥交通，是谁？ → 司机找不到仓库的入口，可以问谁？
- `question_pinyin` · Sījī shuō qiánmian yǒu rén zhǐhuī jiāotōng, shì shéi? → Sījī zhǎo bu dào cāngkù de rùkǒu, kěyǐ wèn shéi?
- `question_vi` · Tài xế nói phía trước có người điều tiết giao thông, là ai? → Tài xế không tìm thấy lối vào kho, có thể hỏi ai?
- `model_zh` · 是交警在现场指挥。 → 可以问问路口的交警。
- `model_pinyin` · Shì jiāojǐng zài xiànchǎng zhǐhuī. → Kěyǐ wènwen lùkǒu de jiāojǐng.
- `model_vi` · Là cảnh sát giao thông đang điều tiết tại hiện trường. → Có thể hỏi cảnh sát giao thông ở giao lộ.

Đổi từ chỉ huy giao thông tại giao lộ ở bài cũ sang hỏi đường khi giao hàng.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-036 · v_hsk25_1364 · 降价 · FIXED

Bài 27 · Hỏi thay đổi báo giá

供应商说下周价格会有什么变化？ Gōngyìngshāng shuō xià zhōu jiàgé huì yǒu shénme biànhuà? — Nhà cung cấp nói giá tuần tới sẽ thay đổi thế nào?

供应商说下周会降价。 Gōngyìngshāng shuō xià zhōu huì jiàngjià. — Nhà cung cấp nói tuần sau sẽ giảm giá.

- `question_zh` · 这种产品的报价最近有什么变化？ → 供应商说下周价格会有什么变化？
- `question_pinyin` · Zhè zhǒng chǎnpǐn de bàojià zuìjìn yǒu shénme biànhuà? → Gōngyìngshāng shuō xià zhōu jiàgé huì yǒu shénme biànhuà?
- `question_vi` · Báo giá sản phẩm này gần đây thay đổi gì? → Nhà cung cấp nói giá tuần tới sẽ thay đổi thế nào?

Hỏi thay đổi dự kiến của tuần tới cho khớp thời gian trong lời đáp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-037 · v_hsk25_1574 · 千克 · FIXED

Bài 46 · Đọc khối lượng trên phiếu

箱子上写着八公斤，还可以怎么说？ Xiāngzi shàng xiězhe bā gōngjīn, hái kěyǐ zěnme shuō? — Trên thùng ghi tám ký, còn có thể nói thế nào khác?

八千克。 Bā qiānkè. — Tám kilôgam.

- `question_zh` · 这个箱子的重量写的是八公斤，用标准单位怎么说？ → 箱子上写着八公斤，还可以怎么说？
- `question_pinyin` · Zhège xiāngzi de zhòngliàng xiě de shì bā gōngjīn, yòng biāozhǔn dānwèi zěnme shuō? → Xiāngzi shàng xiězhe bā gōngjīn, hái kěyǐ zěnme shuō?
- `question_vi` · Khối lượng thùng này ghi tám ký, theo tên đơn vị chuẩn nói thế nào? → Trên thùng ghi tám ký, còn có thể nói thế nào khác?

千克 và 公斤 cùng nghĩa, tránh gợi ý 公斤 sai hoặc kém chuẩn.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-038 · v_hsk25_1159 · 电动车 · PASS

Bài 18 · Hỏi lý do đồng nghiệp đổi phương tiện

小李最近怎么不骑自行车上班了？ Xiǎo Lǐ zuìjìn zěnme bù qí zìxíngchē shàngbān le? — Sao gần đây Tiểu Lý không đạp xe đi làm nữa?

他换了一辆电动车。 Tā huàn le yí liàng diàndòngchē. — Anh ấy đã đổi sang một chiếc xe điện.


电动车 là phương tiện thay cho xe đạp, không tự suy ra loại xe điện cụ thể.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-039 · v_hsk25_1182 · 多样 · PASS

Bài 44 · Mô tả dòng sản phẩm

这家工厂的产品只有一种颜色吗？ Zhè jiā gōngchǎng de chǎnpǐn zhǐyǒu yì zhǒng yánsè ma? — Sản phẩm của nhà máy này chỉ có một màu à?

不是，产品的颜色多样。 Bú shì, chǎnpǐn de yánsè duōyàng. — Không, màu sắc sản phẩm đa dạng.


多样 trả lời giả định sản phẩm chỉ có một màu.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-040 · v_hsk25_1402 · 景区 · PASS

Bài 23 · Sắp xếp chuyến tham quan của đoàn

这次外地客户来访，参观活动安排在哪里？ Zhè cì wàidì kèhù láifǎng, cānguān huódòng ānpái zài nǎlǐ? — Lần này khách ở nơi khác đến thăm, hoạt động tham quan được bố trí ở đâu?

安排在附近的一个景区。 Ānpái zài fùjìn de yí ge jǐngqū. — Bố trí ở một khu tham quan gần đây.


景区 dùng đúng khi sắp xếp nơi tham quan cho khách.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-041 · v_hsk25_1130 · 大自然 · PASS

Bài 23 · Kể lý do thích leo núi

你为什么喜欢周末去爬山？ Nǐ wèishénme xǐhuan zhōumò qù páshān? — Vì sao bạn thích đi leo núi cuối tuần?

因为这样可以亲近大自然。 Yīnwèi zhèyàng kěyǐ qīnjìn dàzìrán. — Vì như vậy có thể gần gũi với thiên nhiên.


亲近大自然 giải thích động cơ leo núi, đúng kết hợp từ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-042 · v_hsk25_1003 · 爱心 · PASS

Bài 43 · Hiểu ý nghĩa việc thiện nguyện

这些志愿者为什么帮助陌生人？ Zhèxiē zhìyuànzhě wèishénme bāngzhù mòshēngrén? — Vì sao những tình nguyện viên này giúp người xa lạ?

因为他们有爱心，愿意帮助别人。 Yīnwèi tāmen yǒu àixīn, yuànyì bāngzhù biéren. — Vì họ giàu lòng nhân ái, sẵn sàng giúp người khác.


有爱心 chỉ lòng nhân ái khi giúp người lạ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-043 · v_hsk25_1313 · 活泼 · FIXED

Bài 25 · Miêu tả nhân vật trong bài đọc

这个小女孩平时是什么样的人？ Zhège xiǎo nǚhái píngshí shì shénme yàng de rén? — Cô bé này bình thường là người thế nào?

她很活泼，喜欢和大家一起玩。 Tā hěn huópō, xǐhuan hé dàjiā yìqǐ wán. — Cô bé rất hoạt bát, thích chơi cùng mọi người.

- `usage_note_vi` · 活泼 tả tính năng động; có biến thể khinh thanh, giữ pinyin nguồn. → 活泼 chỉ tính cách hoạt bát, chẳng hạn 一个活泼的孩子 (một đứa trẻ hoạt bát).

Giữ cách đọc nguồn huópō và thay nhận xét nội bộ bằng giải thích thực dụng cho người học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-044 · v_hsk25_1571 · 气候 · PASS

Bài 64 · Mô tả đặc trưng vùng đất

这座城市一年到头的天气有什么特点？ Zhè zuò chéngshì yì nián dào tóu de tiānqì yǒu shénme tèdiǎn? — Thời tiết thành phố này quanh năm có đặc điểm gì?

这里的气候比较温暖。 Zhèlǐ de qìhòu bǐjiào wēnnuǎn. — Khí hậu ở đây khá ấm áp.


气候 nói đặc trưng thời tiết kéo dài quanh năm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-045 · v_hsk25_1065 · 操场 · PASS

Bài 15 · Đọc thông báo trường học

体育课今天在哪里上？ Tǐyù kè jīntiān zài nǎlǐ shàng? — Tiết thể dục hôm nay học ở đâu?

在学校的操场上。 Zài xuéxiào de cāochǎng shàng. — Trên sân thể thao của trường.


在操场上 chỉ nơi diễn ra tiết thể dục, phù hợp câu hỏi.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-046 · v_hsk25_1457 · 老年 · PASS

Bài 59 · Đọc mô tả dịch vụ xã hội

这门手机使用课程主要面向什么人？ Zhè mén shǒujī shǐyòng kèchéng zhǔyào miànxiàng shénme rén? — Khóa học sử dụng điện thoại này chủ yếu dành cho ai?

主要面向老年人。 Zhǔyào miànxiàng lǎoniánrén. — Chủ yếu dành cho người cao tuổi.


老年 nằm trong 老年人 để chỉ nhóm đối tượng của khóa học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-047 · v_hsk25_1211 · 父女 · FIXED

Bài 25 · Nhận biết nhân vật trong ảnh

照片中这个男人和小女孩是什么关系？ Zhàopiàn zhōng zhège nánrén hé xiǎo nǚhái shì shénme guānxi? — Người đàn ông và cô bé trong ảnh có quan hệ gì với nhau?

他们是父女。 Tāmen shì fùnǚ. — Họ là hai bố con, người bố và con gái.

- `question_zh` · 照片中的男人和女孩是亲戚吗？ → 照片中这个男人和小女孩是什么关系？
- `question_pinyin` · Zhàopiàn zhōng de nánrén hé nǚhái shì qīnqi ma? → Zhàopiàn zhōng zhège nánrén hé xiǎo nǚhái shì shénme guānxi?
- `question_vi` · Người đàn ông và cô gái trong ảnh là họ hàng à? → Người đàn ông và cô bé trong ảnh có quan hệ gì với nhau?
- `model_zh` · 是，他们是父女。 → 他们是父女。
- `model_pinyin` · Shì, tāmen shì fùnǚ. → Tāmen shì fùnǚ.
- `model_vi` · Đúng, họ là cha và con gái. → Họ là hai bố con, người bố và con gái.
- `usage_note_vi` · 父女 cha-con gái; không nhầm 妇女 phụ nữ. → 父女 là cha và con gái. 妇女 cũng đọc fùnǚ nhưng nghĩa là phụ nữ.

亲戚 thường không dùng để hỏi quan hệ cha con trực tiếp. Đặt câu hỏi quan hệ mở, lưu ý từ đồng âm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-048 · v_hsk25_1302 · 话剧 · FIXED

Bài 17 · Kể hoạt động của câu lạc bộ sân khấu

你们社团最近在忙什么？ Nǐmen shètuán zuìjìn zài máng shénme? — Gần đây câu lạc bộ của các bạn đang bận làm gì?

我们正在排练一部话剧。 Wǒmen zhèngzài páiliàn yí bù huàjù. — Chúng tôi đang tập một vở kịch nói.

- `new_context_vi` · Đọc thông báo nghệ thuật → Kể hoạt động của câu lạc bộ sân khấu
- `question_zh` · 剧院今晚演什么类型的节目？ → 你们社团最近在忙什么？
- `question_pinyin` · Jùyuàn jīnwǎn yǎn shénme lèixíng de jiémù? → Nǐmen shètuán zuìjìn zài máng shénme?
- `question_vi` · Tối nay nhà hát diễn tiết mục thuộc loại gì? → Gần đây câu lạc bộ của các bạn đang bận làm gì?
- `model_zh` · 今晚演一部话剧。 → 我们正在排练一部话剧。
- `model_pinyin` · Jīnwǎn yǎn yí bù huàjù. → Wǒmen zhèngzài páiliàn yí bù huàjù.
- `model_vi` · Tối nay diễn một vở kịch nói. → Chúng tôi đang tập một vở kịch nói.

Đổi sang hoạt động câu lạc bộ khác thông báo nhà hát ở bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-049 · v_hsk25_1537 · 农村 · FIXED

Bài 19 · Đọc thông tin địa phương

这些学生的家离城市远吗？ Zhèxiē xuésheng de jiā lí chéngshì yuǎn ma? — Nhà những học sinh này có xa thành phố không?

挺远的，他们都住在山里的农村。 Tǐng yuǎn de, tāmen dōu zhù zài shān lǐ de nóngcūn. — Khá xa, các em đều sống ở vùng nông thôn miền núi.

- `question_zh` · 这些学生家里离城市远吗？ → 这些学生的家离城市远吗？
- `question_pinyin` · Zhèxiē xuésheng jiā lǐ lí chéngshì yuǎn ma? → Zhèxiē xuésheng de jiā lí chéngshì yuǎn ma?
- `model_zh` · 比较远，他们都住在农村。 → 挺远的，他们都住在山里的农村。
- `model_pinyin` · Bǐjiào yuǎn, tāmen dōu zhù zài nóngcūn. → Tǐng yuǎn de, tāmen dōu zhù zài shān lǐ de nóngcūn.
- `model_vi` · Khá xa, họ đều sống ở nông thôn. → Khá xa, các em đều sống ở vùng nông thôn miền núi.

Đổi từ 家里 sang 家 sau 的 để diễn đạt khoảng cách tới nhà, tránh suy ra mọi vùng quê đều xa thành phố.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B13-050 · v_hsk25_1546 · 排球 · FIXED

Bài 15 · Chọn môn thể thao trên bãi biển

在沙滩上，大家想一起做什么运动？ Zài shātān shàng, dàjiā xiǎng yìqǐ zuò shénme yùndòng? — Trên bãi biển, mọi người muốn cùng chơi môn thể thao gì?

大家想一起打排球。 Dàjiā xiǎng yìqǐ dǎ páiqiú. — Mọi người muốn cùng chơi bóng chuyền.

- `new_context_vi` · Đọc thông báo thi thể thao → Chọn môn thể thao trên bãi biển
- `question_zh` · 学校下午安排了什么比赛？ → 在沙滩上，大家想一起做什么运动？
- `question_pinyin` · Xuéxiào xiàwǔ ānpái le shénme bǐsài? → Zài shātān shàng, dàjiā xiǎng yìqǐ zuò shénme yùndòng?
- `question_vi` · Chiều nay trường bố trí cuộc thi gì? → Trên bãi biển, mọi người muốn cùng chơi môn thể thao gì?
- `model_zh` · 下午有一场排球比赛。 → 大家想一起打排球。
- `model_pinyin` · Xiàwǔ yǒu yì chǎng páiqiú bǐsài. → Dàjiā xiǎng yìqǐ dǎ páiqiú.
- `model_vi` · Chiều có một trận bóng chuyền. → Mọi người muốn cùng chơi bóng chuyền.

Đổi từ thi đấu bóng chuyền ở trường đã gặp sang lựa chọn môn thể thao trên bãi biển.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

## Lô 14 · 7 mục

### D02-B14-001 · v_hsk25_1908 · 月饼 · FIXED

Bài 47 · Nói về món ăn dịp Trung thu

你们中秋节通常吃什么？ Nǐmen Zhōngqiūjié tōngcháng chī shénme? — Tết Trung thu các bạn thường ăn gì?

我们通常吃月饼。 Wǒmen tōngcháng chī yuèbing. — Chúng tôi thường ăn bánh trung thu.

- `usage_note_vi` · 月饼 là bánh trung thu, cách đọc khinh thanh theo nguồn. → 月饼 là bánh trung thu. Có thể gặp cách đọc đủ thanh yuèbǐng và cách đọc nhẹ yuèbing trong lời nói.

月饼 gắn với Trung thu. Duy trì cách đọc nhẹ của nguồn và ghi rõ biến thể đầy đủ cho người học.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B14-002 · v_hsk25_1172 · 短信 · PASS

Bài 32 · Gửi địa chỉ qua điện thoại

你打算怎么把地址发给我？ Nǐ dǎsuàn zěnme bǎ dìzhǐ fā gěi wǒ? — Bạn định gửi địa chỉ cho tôi bằng cách nào?

我给你发一条短信。 Wǒ gěi nǐ fā yì tiáo duǎnxìn. — Tôi sẽ gửi cho bạn một tin nhắn.


一条短信 đúng lượng từ, gửi địa chỉ thay cho báo tin tìm được ba lô.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B14-003 · v_hsk25_1768 · 网友 · FIXED

Bài 48 · Kể về một người bạn học cùng

你和她是怎么认识的？ Nǐ hé tā shì zěnme rènshi de? — Bạn và cô ấy quen nhau thế nào?

我们是网友，一起在网上练习中文。 Wǒmen shì wǎngyǒu, yìqǐ zài wǎngshàng liànxí Zhōngwén. — Chúng tôi là bạn trên mạng, cùng luyện tiếng Trung trực tuyến.

- `new_context_vi` · Hỏi về người bạn quen trên mạng → Kể về một người bạn học cùng
- `model_zh` · 我们是网友，在网上认识的。 → 我们是网友，一起在网上练习中文。
- `model_pinyin` · Wǒmen shì wǎngyǒu, zài wǎngshàng rènshi de. → Wǒmen shì wǎngyǒu, yìqǐ zài wǎngshàng liànxí Zhōngwén.
- `model_vi` · Chúng tôi là bạn trên mạng, quen nhau qua mạng. → Chúng tôi là bạn trên mạng, cùng luyện tiếng Trung trực tuyến.

Tránh lặp hai vế cùng nghĩa và làm rõ bối cảnh quen nhau để luyện ngoại ngữ.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B14-004 · v_hsk25_1495 · 馒头 · PASS

Bài 16 · Chọn món ăn sáng

你早饭想吃点儿什么？ Nǐ zǎofàn xiǎng chī diǎnr shénme? — Bữa sáng bạn muốn ăn gì?

我想吃两个馒头。 Wǒ xiǎng chī liǎng ge mántou. — Tôi muốn ăn hai cái màn thầu.


点儿 đọc diǎnr và 馒头 đọc mántou, hai chiếc màn thầu là món sáng phù hợp.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B14-005 · v_hsk25_1627 · 扫码 · PASS

Bài 27 · Tra hồ sơ thùng hàng tại xưởng

这箱货的记录怎么查？ Zhè xiāng huò de jìlù zěnme chá? — Làm sao tra hồ sơ của thùng hàng này?

扫码就可以查看记录。 Sǎomǎ jiù kěyǐ chákàn jìlù. — Quét mã là có thể xem hồ sơ.


扫码 tra hồ sơ thùng hàng là cách dùng mới so với trả tiền trong bài gốc.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B14-006 · v_hsk25_1535 · 年底 · PASS

Bài 27 · Hỏi hạn nộp báo cáo năm

这份年度报告什么时候交？ Zhè fèn niándù bàogào shénme shíhou jiāo? — Báo cáo năm này khi nào phải nộp?

我们要在年底前交。 Wǒmen yào zài niándǐ qián jiāo. — Chúng tôi phải nộp trước cuối năm.


年底前 nêu rõ hạn nộp báo cáo trước cuối năm.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.

### D02-B14-007 · v_hsk25_1397 · 京剧 · FIXED

Bài 17 · Giới thiệu môn nghệ thuật truyền thống đang học

你最近学的是什么传统艺术？ Nǐ zuìjìn xué de shì shénme chuántǒng yìshù? — Gần đây bạn học môn nghệ thuật truyền thống nào?

我在学京剧，正在练习舞台上的动作。 Wǒ zài xué jīngjù, zhèngzài liànxí wǔtái shàng de dòngzuò. — Tôi đang học Kinh kịch và tập các động tác trên sân khấu.

- `new_context_vi` · Đi xem biểu diễn nghệ thuật truyền thống → Giới thiệu môn nghệ thuật truyền thống đang học
- `question_zh` · 你们今晚去剧院看什么？ → 你最近学的是什么传统艺术？
- `question_pinyin` · Nǐmen jīnwǎn qù jùyuàn kàn shénme? → Nǐ zuìjìn xué de shì shénme chuántǒng yìshù?
- `question_vi` · Tối nay các bạn đến nhà hát xem gì? → Gần đây bạn học môn nghệ thuật truyền thống nào?
- `model_zh` · 我们去看京剧演出。 → 我在学京剧，正在练习舞台上的动作。
- `model_pinyin` · Wǒmen qù kàn jīngjù yǎnchū. → Wǒ zài xué jīngjù, zhèngzài liànxí wǔtái shàng de dòngzuò.
- `model_vi` · Chúng tôi đi xem biểu diễn Kinh kịch. → Tôi đang học Kinh kịch và tập các động tác trên sân khấu.

Đổi từ xem buổi biểu diễn giống bài cũ sang học loại hình sân khấu và luyện động tác.

Đã đối chiếu lại với nguồn và kiểm tra liên kết. Đủ điều kiện luyện tự đối chiếu.
