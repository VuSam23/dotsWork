| File/ID | Old → New | Lý do |
|---|---|---|
| dist/luyen-noi-viet.html, tất cả writing IDs | Không có trạng thái nháp → 'Nháp được giữ trên thiết bị, không tính vào tiến độ.' / 'Không lưu được trên thiết bị. Nháp giữ trong phiên này; hãy sao chép trước khi đóng trang.' | Phản hồi rõ về lưu nháp và quota, không ghi FSRS. |
| dist/app.js, sessionPanel | Không có ghi chú khi rời Học → 'Đã tạm dừng khi rời tab Học. Bấm Tiếp tục khi sẵn sàng.' | Không tính thời gian ở tab khác, giữ lại trạng thái học. |
| dist/luyen-noi-viet.html, 44 retell IDs | Không có đối chiếu sự kiện câu chính → 'Đối chiếu 3 mốc của bài kể lại' + 132 câu nguồn đã có kèm bản Việt | Tự kiểm câu kể chính trước khi chỉ xem mẫu câu phụ, không rò đáp án trước hai lượt. |
| dist/index.html, nhãn phiên bản | v1.3.1 → v1.3.1-auto | Phân biệt ứng viên cải tiến với bản v1.3.1 TTS đang live. |
| dist/app.js, sessionPanel/tickSession | Chỉ đồng hồ chặng và báo hết giờ → thêm 'Còn … / 25 phút', cảnh báo 45 giây, tạm dừng ưu tiên, báo tổng hết 25 phút và phân biệt vượt chặng/vượt tổng | Nhìn được ngân sách tổng; không cắt câu đang làm, không làm thay đổi FSRS. |
| dist/app.js reading feedback | Chỉ kết quả lựa chọn mới nhất → thêm 'Lần đầu: đúng/chưa đúng (trong lượt luyện này).' tách lần đầu và lần thử lại | Không nhầm đáp án sửa sau lời giải với trả lời đúng ngay. Thứ tự hiển thị xáo theo seed mỗi lượt, giữ index gốc, không đổi text/MP3. |
| dist/app.js & dist/luyen-noi-viet.html, 8 v11_probe pinyin | Chưa nhận/tự đối chiếu chung khi viết pinyin số kèm dấu nối hoặc sai thanh rõ → nhận định dạng chuẩn cùng nghĩa đã có + phản hồi thiếu/sai âm, sai thanh, thiếu nghĩa, review nghĩa lạ | Chỉ áp dụng 06,07,15,25,26,31,32,33; không mở rộng nghĩa tự suy đoán, không thay catalog. |
| dist/app.js & dist/luyen-noi-viet.html, 31 v11_probe IDs trong v15/translation-variants.json | 31 cách diễn đạt tương đương trước đây đều 'Cần đối chiếu' → nhận exact closed variant kèm nhắc so cấu trúc đích | Không thay câu nguồn/mẫu/accepted_zh gốc, không gắn native_reviewed. Giữ 尽快 và 快要 ở review để phân biệt đích từ. |
| dist/voice.js, fallback | Có thể dùng voice mặc định ngôn ngữ khác khi danh sách không có zh-CN, chờ map/MP3 vô hạn → hạn map 4,5 giây, MP3 8 giây, từ chối voice tường minh không phải Mandarin đích; 'Không có hoặc chưa tải được MP3. Đang dùng giọng tiếng Trung trên thiết bị.' | Giảm kẹt và không đánh đồng voice thiết bị với file neural, giữ nguyên 616 MP3. |
| dist/app.js + dist/luyen-noi-viet.html, nháp | Thông báo giữ nháp trong tab vẫn giữ nguyên; logic ghi đổi sang merge theo ID và pending khi quota | Tránh mất nháp của câu/gói khác khi hai tab cùng mở; cùng ID vẫn lần chỉnh gần nhất, không ghi lịch ôn. |
| dist/app.js + dist/library.js, hồ sơ | Thông báo lỗi lưu chung → 'Hồ sơ đã thay đổi ở tab khác. Đã chặn lưu từ tab này để không ghi đè bản mới...' và cảnh báo nhập tệp khi hồ sơ thay đổi sau preview | Không ghi đè byte hồ sơ mới từ tab cũ, đọc lại sau setItem, người dùng có thể xuất bản riêng trước tải lại. |
| dist/library.js, cài đặt | Chỉ xuất learner_state; nháp riêng chưa có luồng chuyển thiết bị → 'Sao lưu nháp riêng', 'Xuất nháp & mục đã xem', 'Nhập nháp & mục đã xem', báo số bổ sung/xung đột và phần chưa lưu | Không nhập/ghi đè FSRS, merge chỉ mục thiếu. |
| dist/library.js, Tiến độ HSK4 | Chỉ số lượt và streak từng kỹ năng → thêm 2 nhóm 1.000 từ/94 ngữ pháp, tách đã lật thẻ chưa ghi lượt / thử một kỹ năng / thử cả hai / cả hai streak2 không leech; giải thích 'không đồng nghĩa đã thuộc' | Không coi exposure ngữ cảnh hoặc lượt thử là thành thạo, không ghi dữ liệu mới. |
| dist/book.js, Tra cứu | 'Tìm chữ, pinyin hoặc nghĩa…' → 'Tìm chữ, pinyin (gong4tong2) hoặc nghĩa…'; mẫu Ngữ pháp thêm 'Tìm cấu trúc hoặc nghĩa…' | Nhập pinyin có khoảng trắng/gạch nối/số thanh; tone số chỉ từ syllables nguồn xác định, không đoán âm; tìm được 即使…也 không phải rà 94 thẻ. |

### R20: 40 nhiễu AI chỉnh ở lớp hiển thị (không thay catalog, khóa/đáp án đúng nguyên vẹn)
| ID/Q/phương án gốc | Old → New | Căn cứ |
|---|---|---|
| ctx_x_protect_team_011 Q2, phương án gốc 1 | 取消所有人的工作 → 先通知大家再请他自己改时间 | l05; Wrong options now contrast order, no notice, or no adjustment with the explicit two-step help. |
| ctx_x_protect_team_011 Q2, phương án gốc 2 | 让他马上离开公司 → 让他照旧上班等下个月再调整 | l05; Wrong options now contrast order, no notice, or no adjustment with the explicit two-step help. |
| ctx_x_protect_team_011 Q2, phương án gốc 3 | 请他自己解决 → 只替他找时间没有通知别人 | l05; Wrong options now contrast order, no notice, or no adjustment with the explicit two-step help. |
| ctx_x_protect_team_011 Q2, phương án gốc 4 | 给他买一台电脑 → 暂时让他离开原来的工作岗位 | l05; Wrong options now contrast order, no notice, or no adjustment with the explicit two-step help. |
| ctx_x_healthy_habits_011 Q2, phương án gốc 1 | 决定只吃快餐 → 只注意午餐早餐习惯没有变 | l04–l05; Each wrong option contradicts one or both explicit changes; all are concrete lifestyle choices. |
| ctx_x_healthy_habits_011 Q2, phương án gốc 2 | 开始不刷牙 → 开始吃早餐但不再每天刷牙 | l04–l05; Each wrong option contradicts one or both explicit changes; all are concrete lifestyle choices. |
| ctx_x_healthy_habits_011 Q2, phương án gốc 3 | 不再吃午餐 → 开始每天刷牙但仍不吃早餐 | l04–l05; Each wrong option contradicts one or both explicit changes; all are concrete lifestyle choices. |
| ctx_x_healthy_habits_011 Q2, phương án gốc 4 | 开始每天喝白酒 → 改成只吃快餐饭后不刷牙 | l04–l05; Each wrong option contradicts one or both explicit changes; all are concrete lifestyle choices. |
| ctx_x_water_clean_011 Q1, phương án gốc 2 | 桶没有盖子 → 桶底破了需要先倒水 | l02; Plausible but unmentioned reasons related to the bucket, rather than unrelated table/customer choices. |
| ctx_x_water_clean_011 Q1, phương án gốc 3 | 同事要换桌子 → 桶里的水太少要加水 | l02; Plausible but unmentioned reasons related to the bucket, rather than unrelated table/customer choices. |
| ctx_x_water_clean_011 Q1, phương án gốc 4 | 要给客户送水 → 桶里的水太热需要换掉 | l02; Plausible but unmentioned reasons related to the bucket, rather than unrelated table/customer choices. |
| ctx_x_water_clean_011 Q1, phương án gốc 5 | 桶里的水太热 → 同事把黑布放进桶里 | l02; Plausible but unmentioned reasons related to the bucket, rather than unrelated table/customer choices. |
| ctx_x_online_shop_011 Q2, phương án gốc 1 | 先买一件再看看质量 → 先请朋友查一下再决定下单 | l06; Require distinguishing not purchasing from cautious purchasing, and forwarding from warning. |
| ctx_x_online_shop_011 Q2, phương án gốc 2 | 让网友替自己付款 → 自己不买却把广告发给别人 | l06; Require distinguishing not purchasing from cautious purchasing, and forwarding from warning. |
| ctx_x_online_shop_011 Q2, phương án gốc 3 | 去另一家买同样的商品 → 先买一件试用并提醒朋友慎重 | l06; Require distinguishing not purchasing from cautious purchasing, and forwarding from warning. |
| ctx_x_online_shop_011 Q2, phương án gốc 4 | 等店家推出更低的价格 → 请店家降价后付款并转发广告 | l06; Require distinguishing not purchasing from cautious purchasing, and forwarding from warning. |
| ctx_x_business_trip_011 Q1, phương án gốc 1 | 火车票太贵 → 火车票没订到只能换车 | l02–l03; Compare plausible reasons for changing travel plans; booked ticket and delay explicitly contradict alternatives. |
| ctx_x_business_trip_011 Q1, phương án gốc 3 | 公司取消了出差 → 会议地点换了交通不便 | l02–l03; Compare plausible reasons for changing travel plans; booked ticket and delay explicitly contradict alternatives. |
| ctx_x_business_trip_011 Q1, phương án gốc 4 | 汽车已经加满油 → 公司临时决定取消出差 | l02–l03; Compare plausible reasons for changing travel plans; booked ticket and delay explicitly contradict alternatives. |
| ctx_x_business_trip_011 Q1, phương án gốc 5 | 客户改了城市 → 火车开走了他没有赶上 | l02–l03; Compare plausible reasons for changing travel plans; booked ticket and delay explicitly contradict alternatives. |
| ctx_x_table_tennis_011 Q2, phương án gốc 1 | 同事比约定早到很久 → 同事原来完全不会打乒乓球 | l03–l05; Plausible contrasts focus on the sporting outcome and surprising prior skill, not irrelevant arrivals. |
| ctx_x_table_tennis_011 Q2, phương án gốc 2 | 同事很快就累了 → 自己连续几次都赢了同事 | l03–l05; Plausible contrasts focus on the sporting outcome and surprising prior skill, not irrelevant arrivals. |
| ctx_x_table_tennis_011 Q2, phương án gốc 3 | 同事改变了运动计划 → 同事只打了一会儿就离开 | l03–l05; Plausible contrasts focus on the sporting outcome and surprising prior skill, not irrelevant arrivals. |
| ctx_x_table_tennis_011 Q2, phương án gốc 4 | 同事带来了其他球友 → 同事说自己以前从没练过球 | l03–l05; Plausible contrasts focus on the sporting outcome and surprising prior skill, not irrelevant arrivals. |
| ctx_x_haircut_011 Q2, phương án gốc 1 | 让顾客自行理发 → 听完意见后只给顾客看照片 | l05–l06; Compare distinct possible customer service responses, retain actual revision as sole correct. |
| ctx_x_haircut_011 Q2, phương án gốc 3 | 拒绝继续理发 → 根据意见请顾客自己剪 | l05–l06; Compare distinct possible customer service responses, retain actual revision as sole correct. |
| ctx_x_haircut_011 Q2, phương án gốc 4 | 换了一张图片 → 没有修改头发只向顾客道歉 | l05–l06; Compare distinct possible customer service responses, retain actual revision as sole correct. |
| ctx_x_haircut_011 Q2, phương án gốc 5 | 马上离开商店 → 建议顾客改天再来剪头发 | l05–l06; Compare distinct possible customer service responses, retain actual revision as sole correct. |
| ctx_x_work_meeting_011 Q2, phương án gốc 2 | 只在一个人家里使用 → 先试用一个月再决定修改 | l06; Contrast trial duration, decision order, and no-trial alternatives. |
| ctx_x_work_meeting_011 Q2, phương án gốc 3 | 直接使用一年 → 先修改方法不安排试用期 | l06; Contrast trial duration, decision order, and no-trial alternatives. |
| ctx_x_work_meeting_011 Q2, phương án gốc 4 | 马上拒绝所有建议 → 直接正式使用不再谈修改 | l06; Contrast trial duration, decision order, and no-trial alternatives. |
| ctx_x_work_meeting_011 Q2, phương án gốc 5 | 不再讨论工作 → 暂时不试用下周继续讨论 | l06; Contrast trial duration, decision order, and no-trial alternatives. |
| ctx_x_machine_layout_011 Q2, phương án gốc 2 | 带回家 → 先放在公用桌上 | l05; All choices are concrete workplace handling practices; only return-to-place is stated. |
| ctx_x_machine_layout_011 Q2, phương án gốc 3 | 送给同事 → 交给下一班工人 | l05; All choices are concrete workplace handling practices; only return-to-place is stated. |
| ctx_x_machine_layout_011 Q2, phương án gốc 4 | 扔进垃圾桶 → 放进那个空箱子 | l05; All choices are concrete workplace handling practices; only return-to-place is stated. |
| ctx_x_machine_layout_011 Q2, phương án gốc 5 | 放在地上 → 统一交给管理人员 | l05; All choices are concrete workplace handling practices; only return-to-place is stated. |
| ctx_x_night_camping_011 Q1, phương án gốc 1 | 河里 → 帐篷旁边 | l03; Nearby campsite locations of equal length, only table underside is source evidence. |
| ctx_x_night_camping_011 Q1, phương án gốc 2 | 树上 → 椅子下面 | l03; Nearby campsite locations of equal length, only table underside is source evidence. |
| ctx_x_night_camping_011 Q1, phương án gốc 3 | 山顶 → 草地边上 | l03; Nearby campsite locations of equal length, only table underside is source evidence. |
| ctx_x_night_camping_011 Q1, phương án gốc 4 | 车里 → 背包里面 | l03; Nearby campsite locations of equal length, only table underside is source evidence. |

## LOOP 2 — L-14 (AI draft, not native reviewed)
Tất cả 1000 từ HSK4 đã có ví dụ gốc và bản dịch qua lớp hiện hành; không báo thiếu giả. Bổ sung ví dụ ngữ cảnh thứ hai cho 60 ID tần suất cao nhất theo SUBTLEX hiện có. Không thay ví dụ gốc, không đổi MP3 hay lịch FSRS. Mỗi dòng ghi ví dụ nguồn vẫn nguyên và câu bổ sung (pinyin, nghĩa Việt), native_reviewed=false.

| ID | Ví dụ gốc giữ nguyên | Ví dụ bổ sung | Pinyin | Nghĩa VI |
|---|---|---|---|---|
| v_hsk25_1001 | 啊！原来是这样。 | 啊，我终于明白了！ | Ā, wǒ zhōngyú míngbai le! | À, cuối cùng tôi cũng hiểu rồi! |
| v_hsk25_1924 | 他着凉了，有点儿感冒。 | 孩子在车上睡着了。 | Háizi zài chē shàng shuìzháo le. | Đứa trẻ đã ngủ thiếp đi trên xe. |
| v_hsk25_1771 | 他是为大家服务的医生。 | 作为组长，他要听大家的意见。 | Zuòwéi zǔzhǎng, tā yào tīng dàjiā de yìjiàn. | Với tư cách là trưởng nhóm, anh ấy phải nghe ý kiến của mọi người. |
| v_hsk25_1703 | 他的爷爷去年死了。 | 我快累死了，想休息一下。 | Wǒ kuài lèisǐ le, xiǎng xiūxi yíxià. | Tôi mệt muốn chết, muốn nghỉ một chút. |
| v_hsk25_1220 | 衣服干了，可以穿了。 | 雨停了，地面还没干。 | Yǔ tíng le, dìmiàn hái méi gān. | Mưa đã tạnh, mặt đất vẫn chưa khô. |
| v_hsk25_1183 | 他不是不喜欢，而是太忙。 | 我喜欢安静，而他喜欢热闹。 | Wǒ xǐhuan ānjìng, ér tā xǐhuan rènao. | Tôi thích yên tĩnh, còn anh ấy thích náo nhiệt. |
| v_hsk25_1473 | 我想跟你说两件事。 | 我还有两句话想说。 | Wǒ hái yǒu liǎng jù huà xiǎng shuō. | Tôi còn hai câu muốn nói. |
| v_hsk25_1534 | 嗯，好的，我知道了。 | 嗯，我同意你的看法。 | Ǹg, wǒ tóngyì nǐ de kànfǎ. | Ừ, tôi đồng ý với quan điểm của bạn. |
| v_hsk25_1147 | 汉语、数学等课程都很难。 | 店里卖水果、面包等食品。 | Diàn lǐ mài shuǐguǒ, miànbāo děng shípǐn. | Cửa hàng bán thực phẩm như hoa quả, bánh mì, vân vân. |
| v_hsk25_1135 | 他当了很多年老师。 | 她想当一名护士。 | Tā xiǎng dāng yì míng hùshi. | Cô ấy muốn làm y tá. |
| v_hsk25_1408 | 这就是我说的那本书。 | 这就是我一直在找的钥匙。 | Zhè jiùshì wǒ yìzhí zài zhǎo de yàoshi. | Đây chính là chiếc chìa khóa tôi vẫn đang tìm. |
| v_hsk25_1713 | 所有的学生都来上课了。 | 请把所有的窗户都关上。 | Qǐng bǎ suǒyǒu de chuānghu dōu guānshàng. | Hãy đóng tất cả các cửa sổ lại. |
| v_hsk25_1861 | 也许明天他会来。 | 他没回消息，也许正在开会。 | Tā méi huí xiāoxi, yěxǔ zhèngzài kāihuì. | Anh ấy chưa trả lời tin nhắn, có lẽ đang họp. |
| v_hsk25_1356 | 他将要来中国留学。 | 会议将于明天上午开始。 | Huìyì jiāng yú míngtiān shàngwǔ kāishǐ. | Cuộc họp sẽ bắt đầu vào sáng mai. |
| v_hsk25_1047 | 这件衣服很好，不过太贵。 | 这条路比较远，不过很安静。 | Zhè tiáo lù bǐjiào yuǎn, búguò hěn ānjìng. | Con đường này khá xa, nhưng rất yên tĩnh. |
| v_hsk25_1865 | 一切都会好起来的。 | 出发前，我把一切都准备好了。 | Chūfā qián, wǒ bǎ yíqiè dōu zhǔnbèi hǎo le. | Trước khi xuất phát, tôi đã chuẩn bị xong mọi thứ. |
| v_hsk25_1019 | 真抱歉，让您久等了。 | 抱歉，我今天不能来参加聚会。 | Bàoqiàn, wǒ jīntiān bù néng lái cānjiā jùhuì. | Xin lỗi, hôm nay tôi không thể đến dự buổi gặp mặt. |
| v_hsk25_1227 | 我感觉今天很累。 | 刚进房间，我就感觉有点儿冷。 | Gāng jìn fángjiān, wǒ jiù gǎnjué yǒudiǎnr lěng. | Vừa vào phòng, tôi đã cảm thấy hơi lạnh. |
| v_hsk25_1039 | 两个问题并不难。 | 我并没有忘记你的生日。 | Wǒ bìng méiyǒu wàngjì nǐ de shēngrì. | Tôi hoàn toàn không quên sinh nhật của bạn. |
| v_hsk25_1435 | 他肯定会来参加比赛。 | 她这么努力，肯定能完成任务。 | Tā zhème nǔlì, kěndìng néng wánchéng rènwu. | Cô ấy cố gắng như vậy, chắc chắn có thể hoàn thành nhiệm vụ. |
| v_hsk25_1013 | 你的汉语真棒！ | 你的新主意真棒！ | Nǐ de xīn zhǔyi zhēn bàng! | Ý tưởng mới của bạn thật tuyệt! |
| v_hsk25_1161 | 手机掉在地上了。 | 秋天到了，树叶开始掉了。 | Qiūtiān dào le, shùyè kāishǐ diào le. | Mùa thu đến rồi, lá cây bắt đầu rụng. |
| v_hsk25_1938 | 这是解决问题的方法之一。 | 跑步是我最喜欢的运动之一。 | Pǎobù shì wǒ zuì xǐhuan de yùndòng zhī yī. | Chạy bộ là một trong những môn thể thao tôi thích nhất. |
| v_hsk25_1959 | 奶奶在院子里种花。 | 妈妈在阳台上种了几棵菜。 | Māma zài yángtái shàng zhòng le jǐ kē cài. | Mẹ đã trồng vài cây rau trên ban công. |
| v_hsk25_1943 | 吃饭之前要洗手。 | 睡觉之前，我会复习生词。 | Shuìjiào zhīqián, wǒ huì fùxí shēngcí. | Trước khi đi ngủ, tôi sẽ ôn từ mới. |
| v_hsk25_1613 | 任何时候都要注意安全。 | 有任何问题，都可以问我。 | Yǒu rènhé wèntí, dōu kěyǐ wèn wǒ. | Có bất kỳ vấn đề nào cũng có thể hỏi tôi. |
| v_hsk25_1897 | 他与我商量了这个计划。 | 我想与同事一起解决这个问题。 | Wǒ xiǎng yǔ tóngshì yìqǐ jiějué zhège wèntí. | Tôi muốn cùng đồng nghiệp giải quyết vấn đề này. |
| v_hsk25_1538 | 请把这个坏了的电脑弄好。 | 别把桌子弄脏了。 | Bié bǎ zhuōzi nòngzāng le. | Đừng làm bẩn bàn. |
| v_hsk25_1606 | 天气很热，他却穿了很多衣服。 | 我等了半个小时，他却没来。 | Wǒ děng le bàn ge xiǎoshí, tā què méi lái. | Tôi đợi nửa tiếng, vậy mà anh ấy không đến. |
| v_hsk25_1708 | 这不算一个大问题。 | 你帮了我，这就算是我的礼物吧。 | Nǐ bāng le wǒ, zhè jiù suàn shì wǒ de lǐwù ba. | Bạn đã giúp tôi; cứ coi đây là món quà của tôi nhé. |
| v_jixu_01 | 休息一下，然后继续工作。 | 如果今天没做完，明天可以继续。 | Rúguǒ jīntiān méi zuòwán, míngtiān kěyǐ jìxù. | Nếu hôm nay làm chưa xong, ngày mai có thể tiếp tục. |
| v_hsk25_1260 | 这些钱够买一本书。 | 时间还够，我们慢慢走吧。 | Shíjiān hái gòu, wǒmen mànmàn zǒu ba. | Thời gian vẫn đủ, chúng ta cứ đi từ từ nhé. |
| v_hsk25_1212 | 我父亲是中学老师。 | 父亲每天下班后都会做饭。 | Fùqīn měitiān xiàbān hòu dōu huì zuòfàn. | Bố tôi ngày nào tan làm cũng nấu cơm. |
| v_hsk25_1762 | 他完全同意这个计划。 | 这两个答案完全一样。 | Zhè liǎng ge dá'àn wánquán yíyàng. | Hai đáp án này hoàn toàn giống nhau. |
| v_hsk25_1719 | 我们谈一下这个计划。 | 下课后，我们谈谈学习方法吧。 | Xiàkè hòu, wǒmen tántan xuéxí fāngfǎ ba. | Sau giờ học, chúng ta bàn về phương pháp học nhé. |
| v_hsk25_1311 | 奶奶八十岁了，活得很健康。 | 没有水，这些植物很难活下去。 | Méiyǒu shuǐ, zhèxiē zhíwù hěn nán huóxiàqù. | Không có nước, những cây này rất khó sống tiếp. |
| v_hsk25_1926 | 记者问了观众几个问题。 | 这本书受到了很多读者的欢迎。 | Zhè běn shū shòudào le hěn duō dúzhě de huānyíng. | Cuốn sách này được nhiều độc giả đón nhận. |
| v_hsk25_1400 | 警察在路口管理交通。 | 找不到路时，你可以向警察问路。 | Zhǎo bu dào lù shí, nǐ kěyǐ xiàng jǐngchá wènlù. | Khi không tìm được đường, bạn có thể hỏi đường cảnh sát. |
| v_hsk25_1941 | 考试之后我们去庆祝。 | 吃完晚饭之后，我去散步了。 | Chīwán wǎnfàn zhīhòu, wǒ qù sànbù le. | Sau khi ăn tối xong, tôi đã đi dạo. |
| v_hsk25_1073 | 今天有一场足球比赛。 | 昨晚下了一场大雨。 | Zuówǎn xià le yì chǎng dàyǔ. | Tối qua có một trận mưa lớn. |
| v_qingkuang_01 | 他的身体情况很好。 | 如果情况有变化，请及时告诉我。 | Rúguǒ qíngkuàng yǒu biànhuà, qǐng jíshí gàosu wǒ. | Nếu tình hình thay đổi, hãy báo cho tôi kịp thời. |
| v_hsk25_1203 | 请给我一份报纸。 | 我想要一份米饭和一杯茶。 | Wǒ xiǎng yào yí fèn mǐfàn hé yì bēi chá. | Tôi muốn một suất cơm và một cốc trà. |
| v_hsk25_1141 | 你到底去不去？ | 这个问题到底该怎么解决？ | Zhège wèntí dàodǐ gāi zěnme jiějué? | Rốt cuộc nên giải quyết vấn đề này như thế nào? |
| v_hsk25_1082 | 他成为了一名医生。 | 她希望将来成为一名老师。 | Tā xīwàng jiānglái chéngwéi yì míng lǎoshī. | Cô ấy hy vọng sau này trở thành giáo viên. |
| v_hsk25_1878 | 他永远忘不了那一天。 | 我会永远记得你的帮助。 | Wǒ huì yǒngyuǎn jìde nǐ de bāngzhù. | Tôi sẽ mãi nhớ sự giúp đỡ của bạn. |
| v_hsk25_1482 | 请留下你的电话号码。 | 下雨了，你先留在这里吧。 | Xiàyǔ le, nǐ xiān liú zài zhèlǐ ba. | Trời mưa rồi, bạn cứ ở lại đây trước nhé. |
| v_jihua_01 | 我们计划下个月去旅行。 | 周末的计划已经改了。 | Zhōumò de jìhuà yǐjīng gǎi le. | Kế hoạch cuối tuần đã thay đổi. |
| v_hsk25_1468 | 他们俩都是学生。 | 咱俩明天一起去图书馆吧。 | Zánliǎ míngtiān yìqǐ qù túshūguǎn ba. | Hai chúng ta ngày mai cùng đi thư viện nhé. |
| v_hsk25_1739 | 公交车在下一站停。 | 音乐突然停了。 | Yīnyuè tūrán tíng le. | Âm nhạc đột nhiên dừng lại. |
| v_hsk25_1480 | 这个问题我们另找时间讨论。 | 这家店关门了，我们另找一家吧。 | Zhè jiā diàn guānmén le, wǒmen lìng zhǎo yì jiā ba. | Cửa hàng này đóng cửa rồi, chúng ta tìm một cửa hàng khác nhé. |
| v_hsk25_1819 | 他学习很用心。 | 听了这句话，我心里很高兴。 | Tīng le zhè jù huà, wǒ xīnli hěn gāoxìng. | Nghe câu nói này, trong lòng tôi rất vui. |
| v_hsk25_1233 | 感谢大家的帮助。 | 感谢你抽时间来看我。 | Gǎnxiè nǐ chōu shíjiān lái kàn wǒ. | Cảm ơn bạn đã dành thời gian đến thăm tôi. |
| v_hsk25_1164 | 我们定在星期天见面。 | 我们把见面地点定在车站吧。 | Wǒmen bǎ jiànmiàn dìdiǎn dìng zài chēzhàn ba. | Chúng ta xác định địa điểm gặp nhau ở nhà ga nhé. |
| v_hsk25_1272 | 他管着三个部门。 | 这个房间由谁来管？ | Zhège fángjiān yóu shéi lái guǎn? | Ai sẽ phụ trách căn phòng này? |
| v_hsk25_1223 | 他不敢一个人在家。 | 现在我敢用汉语问路了。 | Xiànzài wǒ gǎn yòng Hànyǔ wènlù le. | Bây giờ tôi đã dám dùng tiếng Trung để hỏi đường. |
| v_hsk25_1832 | 他们兄弟俩都学汉语。 | 这对兄弟经常一起打篮球。 | Zhè duì xiōngdì jīngcháng yìqǐ dǎ lánqiú. | Hai anh em này thường cùng chơi bóng rổ. |
| v_hsk25_1103 | 他从来不喝酒。 | 我从来没有坐过飞机。 | Wǒ cónglái méiyǒu zuòguo fēijī. | Tôi chưa bao giờ đi máy bay. |
| v_hsk25_1874 | 这场比赛我们队赢了。 | 她第一次参加比赛就赢了。 | Tā dì yī cì cānjiā bǐsài jiù yíng le. | Cô ấy tham gia thi đấu lần đầu đã thắng. |
| v_hsk25_1811 | 这个好消息让大家高兴。 | 有新消息的话，请发给我。 | Yǒu xīn xiāoxi de huà, qǐng fā gěi wǒ. | Nếu có tin mới, hãy gửi cho tôi. |
| v_hsk25_1173 | 我们队赢了这场比赛。 | 我们排成两队，等着进去。 | Wǒmen páichéng liǎng duì, děngzhe jìnqù. | Chúng tôi xếp thành hai hàng, chờ đi vào. |

## LOOP 3 — L-01 (AI draft, not native reviewed)
Bổ sung bài phân biệt thanh 1/3 ở Ngữ cảnh (ngoài phiên FSRS): 22 cặp, 44 chữ có pinyin đối chiếu đúng catalog HSK 1–4; nghĩa Việt ngắn do AI soạn, không thay dữ liệu gốc. Mỗi lượt 5 cặp ngẫu nhiên, 10 âm cân bằng. Ẩn chữ và pinyin trước khi trả lời, nghe bằng giọng thiết bị rõ zh-CN; không ghép MP3 cũ.

| Thanh 1 (mới) | Pinyin | Nghĩa VI | Thanh 3 (mới) | Pinyin | Nghĩa VI |
|---|---|---|---|---|---|
| 妈 | mā | mẹ | 马 | mǎ | ngựa |
| 八 | bā | tám | 把 | bǎ | nắm, cầm |
| 班 | bān | lớp | 板 | bǎn | tấm ván |
| 包 | bāo | túi | 饱 | bǎo | no |
| 杯 | bēi | cốc | 北 | běi | phía bắc |
| 冰 | bīng | băng | 饼 | bǐng | bánh |
| 猜 | cāi | đoán | 彩 | cǎi | màu sắc |
| 灯 | dēng | đèn | 等 | děng | đợi |
| 低 | dī | thấp | 底 | dǐ | đáy |
| 东 | dōng | phía đông | 懂 | dǒng | hiểu |
| 多 | duō | nhiều | 朵 | duǒ | lượng từ cho hoa |
| 该 | gāi | nên | 改 | gǎi | sửa |
| 关 | guān | đóng | 管 | guǎn | quản lý |
| 哭 | kū | khóc | 苦 | kǔ | đắng, khổ |
| 七 | qī | bảy | 起 | qǐ | dậy |
| 区 | qū | khu vực | 取 | qǔ | lấy |
| 三 | sān | ba | 伞 | sǎn | ô, dù |
| 汤 | tāng | canh | 躺 | tǎng | nằm |
| 西 | xī | phía tây | 洗 | xǐ | rửa |
| 星 | xīng | sao | 醒 | xǐng | tỉnh |
| 烟 | yān | khói | 眼 | yǎn | mắt |
| 衣 | yī | áo | 椅 | yǐ | ghế |

## LOOP 4 — L-02 (AI draft, not native reviewed)
Bổ sung riêng 22 cặp thanh 2/4 và 44 chữ; đối chiếu từng pinyin với catalog HSK 1–4, luồng nghe mù như L-01 nhưng lựa chọn đúng 2/4, phản hồi đi lên / đi xuống. Nghĩa Việt ngắn mới do AI soạn, không sửa source, MP3 hoặc FSRS.

| Thanh 2 (mới) | Pinyin | Nghĩa VI | Thanh 4 (mới) | Pinyin | Nghĩa VI |
|---|---|---|---|---|---|
| 白 | bái | trắng | 败 | bài | thất bại |
| 鼻 | bí | mũi | 必 | bì | nhất định, phải |
| 才 | cái | mới, tài năng | 菜 | cài | rau, món ăn |
| 常 | cháng | thường | 唱 | chàng | hát |
| 词 | cí | từ ngữ | 次 | cì | lần |
| 烦 | fán | phiền | 饭 | fàn | cơm |
| 房 | fáng | phòng | 放 | fàng | đặt, thả |
| 寒 | hán | lạnh | 汉 | hàn | Hán |
| 环 | huán | vòng | 换 | huàn | đổi |
| 活 | huó | sống | 货 | huò | hàng hóa |
| 急 | jí | gấp | 寄 | jì | gửi |
| 离 | lí | rời, cách | 力 | lì | sức lực |
| 连 | lián | nối liền | 练 | liàn | luyện |
| 凉 | liáng | mát | 亮 | liàng | sáng |
| 流 | liú | chảy | 六 | liù | sáu |
| 毛 | máo | lông | 帽 | mào | mũ |
| 名 | míng | tên | 命 | mìng | mệnh, mạng sống |
| 爬 | pá | leo | 怕 | pà | sợ |
| 旁 | páng | bên cạnh | 胖 | pàng | béo |
| 人 | rén | người | 认 | rèn | nhận, nhận ra |
| 鞋 | xié | giày | 谢 | xiè | cảm ơn |
| 文 | wén | văn, chữ viết | 问 | wèn | hỏi |

## LOOP 5 — L-05 (AI draft, not native reviewed)
Bổ sung bài nói chuyển giao tự chọn cho đúng 44 gói HSK4 mở rộng; mỗi gói dùng một ID từ HSK4 thực sự có trong các dòng gốc, tình huống khác gói gốc. Ẩn từ mục tiêu và câu mẫu cho đến khi người học yêu cầu; không sửa gói hoặc TTS. Câu mẫu chỉ để tự đối chiếu, không tự chấm.

| Gói / target ID | Tình huống mới | Đề VN | Từ mục tiêu | Câu mẫu mới | Điểm tự đối chiếu |
|---|---|---|---|---|---|
| ctx_x_factory_orders_011 / v_hsk25_1336 | Đi bộ ngoài trời | Mưa sắp đến, hãy nói: Chúng ta phải bước nhanh hơn. | 加快 · jiākuài | 马上要下雨了，我们得加快脚步。 | 加快 + tốc độ hoặc nhịp độ của một hành động. |
| ctx_x_inspection_table_011 / v_hsk25_1845 | Thư viện | Nói rằng quy định của thư viện rất nghiêm và không được nói to. | 严格 · yángé | 图书馆的规定很严格，不能大声说话。 | 严格 miêu tả sự nghiêm ngặt của quy định. |
| ctx_x_heat_break_011 / v_hsk25_1916 | Điện thoại hỏng | Nói rằng điện thoại hỏng nên tạm thời dùng máy cũ. | 暂时 · zànshí | 我的手机坏了，暂时用旧手机吧。 | 暂时 là tạm thời, không phải mãi mãi. |
| ctx_x_machine_layout_011 / v_hsk25_1384 | Vệ sinh cá nhân | Nói rằng tắt vòi nước khi đánh răng có thể tiết kiệm nước. | 节约 · jiéyuē | 刷牙时关上水龙头，可以节约用水。 | 节约用水: tiết kiệm nước trong sinh hoạt. |
| ctx_x_fire_notice_011 / v_hsk25_1575 | Đi leo núi | Dặn bạn khi leo núi nhất định đừng đi một mình. | 千万 · qiānwàn | 爬山的时候千万不要一个人走。 | 千万不要 nhấn mạnh lời dặn đừng làm việc gì. |
| ctx_x_salary_discussion_011 / v_hsk25_1671 | Mua giày | Nói rằng đôi giày này phù hợp để đi bộ trong thời gian dài. | 适合 · shìhé | 这双鞋很适合长时间走路。 | 适合 + mục đích hoặc hoạt động phù hợp. |
| ctx_x_training_day_011 / v_hsk25_1856 | Buổi sáng ở nhà | Nói rằng bạn muốn hình thành thói quen đọc sách mười phút mỗi sáng. | 养成 · yǎngchéng | 我想养成每天早上读十分钟书的习惯。 | 养成…的习惯: hình thành thói quen. |
| ctx_x_shift_clock_011 / v_hsk25_1451 | Đi xem phim | Nói rằng còn hai mươi phút mới chiếu phim, chúng ta vẫn kịp. | 来得及 · láidejí | 离电影开始还有二十分钟，我们来得及。 | 来得及 diễn đạt vẫn còn đủ thời gian. |
| ctx_x_doctor_visit_011 / v_hsk25_1731 | Nộp bài tập | Nhờ bạn nhắc mình nộp bài tập tối nay. | 提醒 · tíxǐng | 请提醒我今晚交作业。 | 提醒 + người + việc cần nhớ. |
| ctx_x_clinic_help_011 / v_hsk25_1947 | Tham quan | Nói rằng bảo tàng này rất đáng để tham quan. | 值得 · zhídé | 这家博物馆很值得参观。 | 值得 + hành động đáng làm. |
| ctx_x_healthy_habits_011 / v_hsk25_1204 | Đọc sách | Nói rằng đọc sách có thể làm phong phú cuộc sống của chúng ta. | 丰富 · fēngfù | 阅读能丰富我们的生活。 | 丰富 dùng như động từ: làm phong phú. |
| ctx_x_rented_flat_011 / v_hsk25_1111 | Gọi điện cho bạn | Nói rằng anh ấy đã đồng ý gọi điện cho bạn tối nay. | 答应 · dāying | 他答应今晚给我打电话。 | 答应 + việc đồng ý thực hiện. |
| ctx_x_kitchen_cooking_011 / v_hsk25_1206 | Đi tàu | Dặn rằng phải xuất phát ngay, nếu không sẽ không kịp tàu. | 否则 · fǒuzé | 我们得马上出发，否则就赶不上火车了。 | 否则 nối hậu quả nếu không làm điều ở vế trước. |
| ctx_x_market_trip_011 / v_hsk25_1806 | Kiểm tra bài tập | Nói rằng đáp án của hai câu hỏi này giống nhau. | 相同 · xiāngtóng | 这两道题的答案相同。 | 相同 biểu thị giống nhau. |
| ctx_x_online_shop_011 / v_hsk25_1670 | Thi đấu | Nói rằng thầy giáo hỏi bạn có tham gia cuộc thi hay không. | 是否 · shìfǒu | 老师问我是否参加比赛。 | 是否 diễn đạt câu hỏi gián tiếp có hay không. |
| ctx_x_commute_bus_011 / v_hsk25_1070 | Nấu ăn | Nói rằng bạn suýt quên tắt bếp. | 差点儿 · chàdiǎnr | 我差点儿忘了关火。 | 差点儿 + việc suýt xảy ra. |
| ctx_x_business_trip_011 / v_hsk25_1756 | Cuộc họp | Nói rằng người phụ trách bị ốm nên cuộc họp lùi sang tuần sau. | 推迟 · tuīchí | 负责人病了，会议推迟到下周。 | 推迟到 + thời điểm muộn hơn. |
| ctx_x_school_exams_011 / v_hsk25_1114 | Mục tiêu thể thao | Nói rằng cuối cùng bạn đạt mục tiêu chạy năm ki-lô-mét mỗi ngày. | 达到 · dádào | 我终于达到了每天跑五公里的目标。 | 达到 + mục tiêu hoặc tiêu chuẩn. |
| ctx_x_school_new_term_011 / v_hsk25_1613 | Giúp bạn từ xa | Dặn rằng có bất kỳ vấn đề nào thì cũng có thể gọi điện cho bạn. | 任何 · rènhé | 你有任何问题，都可以给我打电话。 | 任何…都 biểu thị không loại trừ trường hợp nào. |
| ctx_x_language_club_011 / v_hsk25_1265 | Tập thể thao | Nói rằng huấn luyện viên khuyến khích bạn thử lại một lần nữa. | 鼓励 · gǔlì | 教练鼓励我再试一次。 | 鼓励 + người + việc nên làm. |
| ctx_x_school_award_011 / v_hsk25_1429 | Ăn tối bên ngoài | Nói rằng nhà hàng này hôm nay không mở cửa, thật tiếc. | 可惜 · kěxī | 这家饭店今天不开门，真可惜。 | 真可惜 diễn đạt cảm giác tiếc nuối. |
| ctx_x_football_fans_011 / v_hsk25_1645 | Ngày làm việc bận rộn | Nói rằng bạn quá bận, đến mức thậm chí quên ăn trưa. | 甚至 · shènzhì | 我太忙了，甚至忘了吃午饭。 | 甚至 bổ sung tình huống vượt mức thường thấy. |
| ctx_x_table_tennis_011 / v_hsk25_1660 | Dùng máy mới | Nói rằng máy này trông có vẻ khó dùng nhưng thực ra rất đơn giản. | 实际上 · shíjìshàng | 这台机器看起来很难用，实际上很简单。 | 实际上 đối chiếu vẻ ngoài với thực tế. |
| ctx_x_zoo_family_011 / v_hsk25_1873 | Gặp đồng nghiệp mới | Nói rằng đồng nghiệp mới để lại cho bạn ấn tượng rất tốt. | 印象 · yìnxiàng | 新同事给我留下了很好的印象。 | 给…留下…印象: để lại ấn tượng cho ai. |
| ctx_x_dating_evening_011 / v_hsk25_1301 | Hàng xóm | Nói rằng hàng xóm nên giúp đỡ lẫn nhau. | 互相 · hùxiāng | 邻居之间应该互相帮助。 | 互相 đứng trước động từ, diễn tả làm cho nhau. |
| ctx_x_family_homecoming_011 / v_hsk25_1784 | Tự học | Nói rằng dù bận đến đâu, bạn vẫn kiên trì đọc tiếng Trung mỗi ngày. | 无论 · wúlùn | 无论多忙，我都坚持每天读中文。 | 无论…都: dù điều kiện nào thì kết quả vẫn giữ nguyên. |
| ctx_x_film_radio_011 / v_hsk25_1728 | Cuộc họp | Nói rằng anh ấy đã nhắc đến kế hoạch mới trong cuộc họp. | 提到 · tídào | 他在会议上提到了新的计划。 | 提到 + nội dung được nhắc đến. |
| ctx_x_haircut_011 / v_hsk25_1792 | Điền hồ sơ | Dặn rằng khi điền biểu mẫu cần cẩn thận. | 细心 · xìxīn | 填写表格时要细心。 | 细心 nói về sự cẩn thận, chú ý chi tiết. |
| ctx_x_legal_advice_011 / v_hsk25_1416 | Lời mời đi chơi | Nói rằng ngày mai bạn phải thi, nên đã từ chối lời mời của anh ấy. | 拒绝 · jùjué | 我明天要考试，所以拒绝了他的邀请。 | 拒绝 + lời mời hoặc đề nghị. |
| ctx_x_lost_wallet_011 / v_hsk25_1582 | Gặp bạn tại sân bay | Nói rằng thật trùng hợp, bạn gặp bạn học cũ ở sân bay. | 巧 · qiǎo | 真巧，我在机场遇到了老同学。 | 真巧 dùng khi tình cờ gặp hoặc xảy ra việc trùng hợp. |
| ctx_x_park_weather_011 / v_hsk25_1389 | Mua sách | Nói rằng mặc dù cuốn sách hơi đắt, bạn vẫn mua. | 尽管 · jǐnguǎn | 尽管这本书有点儿贵，我还是买了。 | 尽管…还是 nêu nhượng bộ với kết quả không đổi. |
| ctx_x_night_camping_011 / v_hsk25_1398 | Thi đấu | Nói rằng lần thi đấu đó là một trải nghiệm khó quên của bạn. | 经历 · jīnglì | 那次比赛是我难忘的经历。 | 经历 dùng như danh từ: trải nghiệm đã qua. |
| ctx_x_work_meeting_011 / v_hsk25_1569 | Nhắc uống nước | Nói rằng chiếc đồng hồ báo này có tác dụng nhắc bạn uống nước. | 起到 · qǐdào | 这个闹钟能起到提醒我喝水的作用。 | 起到…作用: phát huy tác dụng gì. |
| ctx_x_water_clean_011 / v_hsk25_1351 | Trước khi đi ngủ | Nói rằng trước khi ngủ bạn muốn giảm thời gian sử dụng điện thoại. | 减少 · jiǎnshǎo | 睡觉前，我想减少使用手机的时间。 | 减少 + lượng hoặc thời gian cần giảm. |
| ctx_x_skin_health_011 / v_hsk25_1798 | Học ngoại ngữ | Nói rằng bạn rất ngưỡng mộ việc người kia nói tiếng Trung lưu loát. | 羡慕 · xiànmù | 我真羡慕你能说一口流利的汉语。 | 羡慕 + người hoặc khả năng đáng ngưỡng mộ. |
| ctx_x_online_course_011 / v_hsk25_1804 | Sở thích của em trai | Nói rằng bạn tưởng em trai thích náo nhiệt, trái lại em ấy thích yên tĩnh. | 相反 · xiāngfǎn | 我以为弟弟喜欢热闹，恰恰相反，他喜欢安静。 | 相反 diễn đạt điều ngược với suy nghĩ ban đầu. |
| ctx_x_embassy_form_011 / v_hsk25_1912 | Phòng triển lãm | Nói rằng phòng triển lãm này không cho phép chụp ảnh. | 允许 · yǔnxǔ | 这个展厅不允许拍照。 | 允许 + hành động được phép thực hiện. |
| ctx_x_museum_history_011 / v_hsk25_1062 | Công việc | Nói rằng ngày mai chúng ta sẽ tham quan một nhà máy mới. | 参观 · cānguān | 明天我们要参观一家新工厂。 | 参观 + địa điểm tham quan. |
| ctx_x_late_evening_011 / v_hsk25_1118 | Hỏi đồng nghiệp | Xin lỗi vì làm phiền một chút và nói bạn có một câu hỏi. | 打扰 · dǎrǎo | 不好意思，打扰你一下，我有个问题。 | 打扰你一下 là cách mở lời lịch sự. |
| ctx_x_careful_choices_011 / v_hsk25_1956 | Ôn từ mới | Nói rằng bạn ôn ít nhất mười từ mới mỗi ngày. | 至少 · zhìshǎo | 我每天至少复习十个生词。 | 至少 + số lượng tối thiểu. |
| ctx_x_radio_episode_011 / v_hsk25_1419 | Nói chuyện với đồng nghiệp | Dặn một người đừng giận, anh ấy chỉ đang nói đùa. | 开玩笑 · kāiwánxiào | 别生气，他只是在开玩笑。 | 开玩笑: nói đùa, không phải nói nghiêm túc. |
| ctx_x_factory_stock_011 / v_hsk25_1087 | Điền địa chỉ | Nói rằng địa chỉ đã viết sai, hãy điền lại. | 重新 · chóngxīn | 地址写错了，请重新填写。 | 重新 + động từ: thực hiện lại từ đầu. |
| ctx_x_town_tour_011 / v_hsk25_1508 | Phòng trưng bày | Nói rằng triển lãm này có thể tham quan miễn phí. | 免费 · miǎnfèi | 这个展览可以免费参观。 | 免费 + hành động không phải trả phí. |
| ctx_x_protect_team_011 / v_hsk25_1729 | Dùng bữa | Nói rằng nhà hàng này cung cấp nước nóng cho khách. | 提供 · tígōng | 这家饭店为客人提供热水。 | 为 + người + 提供 + thứ được cung cấp. |

## LOOP 6 — L-03 (AI draft, not native reviewed)
Thêm 22 cặp z/zh (7), c/ch (5), s/sh (10), 44 chữ HSK có pinyin khớp catalog. Các cặp cùng thanh và phần vần viết bằng pinyin; lưu ý i sau âm đầu quặt lưỡi và không quặt lưỡi khác âm sắc, không tuyên bố nguyên âm âm học hoàn toàn giống nhau. Bài nghe mù dùng giọng thiết bị Mandarin; nghĩa Việt mới chưa duyệt.

| Nhóm | Âm đầu 1 | Pinyin | Nghĩa VI | Âm đầu 2 | Pinyin | Nghĩa VI |
|---|---|---|---|---|---|---|
| z/zh | 早 | zǎo | sớm | 找 | zhǎo | tìm |
| z/zh | 组 | zǔ | nhóm | 主 | zhǔ | chủ, chính |
| z/zh | 暂 | zàn | tạm thời | 站 | zhàn | đứng, trạm |
| z/zh | 增 | zēng | tăng | 争 | zhēng | tranh giành |
| z/zh | 字 | zì | chữ | 质 | zhì | chất, chất lượng |
| z/zh | 自 | zì | tự, bản thân | 志 | zhì | chí hướng |
| z/zh | 资 | zī | vốn, tư liệu | 知 | zhī | biết |
| c/ch | 层 | céng | tầng | 城 | chéng | thành phố |
| c/ch | 操 | cāo | thao tác, tập | 超 | chāo | vượt |
| c/ch | 粗 | cū | thô, to | 初 | chū | ban đầu |
| c/ch | 村 | cūn | làng | 春 | chūn | mùa xuân |
| c/ch | 词 | cí | từ ngữ | 迟 | chí | muộn |
| s/sh | 岁 | suì | tuổi | 睡 | shuì | ngủ |
| s/sh | 三 | sān | ba | 山 | shān | núi |
| s/sh | 森 | sēn | rừng | 深 | shēn | sâu |
| s/sh | 速 | sù | tốc độ | 树 | shù | cây |
| s/sh | 诉 | sù | nói, tố cáo | 束 | shù | bó |
| s/sh | 塑 | sù | nặn, đúc | 术 | shù | thuật, kỹ thuật |
| s/sh | 四 | sì | bốn | 是 | shì | là |
| s/sh | 司 | sī | quản lý, phụ trách | 师 | shī | thầy, người có nghề |
| s/sh | 思 | sī | suy nghĩ | 失 | shī | mất |
| s/sh | 死 | sǐ | chết | 始 | shǐ | bắt đầu |

## LOOP 7 — L-08: rà 44 mẫu câu phụ, 12 bản diễn đạt khác (AI, chưa bản ngữ duyệt)
44/44 câu hỏi và mẫu Trung–Việt được đối chiếu. 32 giữ nguyên; 12 câu có lựa chọn khác, không thay câu gốc/phát âm/MP3. Lý do từng câu trong v15/retell-review.tsv. Những bất cập riêng về câu nguồn đã gắn TTS chờ duyệt, không thay ở vòng này.

| Gói | Trung & Việt gốc | Trung & Việt đề xuất | Lý do |
|---|---|---|---|
| ctx_x_factory_orders_011 | 我会先问客户最需要哪种产品，再把已经检查合格的那部分先发过去。<br>Tôi sẽ hỏi khách cần loại nào nhất rồi gửi trước phần đã đạt kiểm tra. | 我会先问客户最需要哪种产品，然后把已经检查合格的那部分发过去。<br>Tôi sẽ hỏi khách cần loại sản phẩm nào nhất, sau đó gửi phần hàng đã qua kiểm tra đạt yêu cầu. | Lặp 先, gửi trước phần khách cần và đạt kiểm tra. |
| ctx_x_salary_discussion_011 | 要是只多坐十分钟车，我还是选白班，因为晚上我想陪孩子读书。<br>Nếu chỉ đi xe thêm mười phút, tôi vẫn chọn ca ngày vì buổi tối tôi muốn đọc sách cùng con. | 如果上白班只需要多坐十分钟的车，我还是会选白班，因为晚上可以陪孩子读书。<br>Nếu làm ca ngày chỉ phải đi xe thêm mười phút, tôi vẫn chọn ca ngày vì buổi tối có thể cùng con đọc sách. | Câu hỏi gốc dùng ca ngày làm chủ ngữ khoảng cách; mẫu diễn đạt rõ thời gian đi làm. |
| ctx_x_kitchen_cooking_011 | 我会多做一个西红柿炒鸡蛋，再煮一锅汤。这样不用临时出去买菜。<br>Tôi sẽ làm thêm trứng xào cà chua rồi nấu một nồi canh. Như vậy khỏi phải đi chợ đột xuất. | 我会再做一道西红柿炒鸡蛋，再煮一锅汤，这样就不用临时出去买菜了。<br>Tôi sẽ làm thêm một món trứng xào cà chua và nấu một nồi canh, như vậy không cần đột xuất đi chợ nữa. | Cụm 一个西红柿炒鸡蛋 đếm món bằng 道 hoặc 盘 tự nhiên hơn. |
| ctx_x_online_shop_011 | 你先看看订单上写的店名跟广告里的一不一样，也别忘了看看退货条件。<br>Cậu xem tên cửa hàng trên đơn có giống quảng cáo không và nhớ kiểm tra điều kiện trả hàng nhé. | 你先看看订单上的店名是不是和广告上的店名一样，再了解一下退货条件。<br>Cậu hãy xem tên cửa hàng trên đơn có giống tên trên quảng cáo không, rồi tìm hiểu điều kiện trả hàng. | Làm rõ đối chiếu tên cửa hàng, giảm cách nói bỏ lửng 的. |
| ctx_x_school_new_term_011 | 请大家注意，比赛改到中午十二点半了。吃完饭以后，我们在食堂门口集合。<br>Mọi người chú ý, cuộc thi chuyển sang mười hai giờ rưỡi trưa. Ăn xong chúng ta tập trung ở cửa căng tin. | 请大家注意，活动改到中午十二点半了。吃完饭以后，我们在食堂门口集合。<br>Mọi người chú ý, hoạt động chuyển sang mười hai giờ rưỡi trưa. Ăn xong chúng ta tập trung ở cửa căng tin. | Câu hỏi nói hoạt động, mẫu cũ chuyển thành cuộc thi không nêu căn cứ. |
| ctx_x_language_club_011 | 咱们先两个人练吧。你问我一个简单的问题，等我回答了，我们再换过来。<br>Hai đứa mình luyện riêng trước nhé. Cậu hỏi tớ một câu đơn giản, tớ trả lời rồi mình đổi vai. | 咱们俩先一起练习吧。你先问我一个简单的问题，等我回答以后，我们再交换角色。<br>Hai đứa mình tập cùng nhau trước nhé. Cậu hỏi tớ một câu đơn giản, sau khi tớ trả lời thì mình đổi vai. | 先两个人练 có thể hiểu nhưng 先一起练习 / 咱们俩先练习 rõ hơn. |
| ctx_x_family_homecoming_011 | 我想请爸爸一边跟我视频，一边教我做他最拿手的菜。这样我们还能一起吃晚饭。<br>Tôi muốn gọi video nhờ bố dạy tôi làm món tủ của bố. Như vậy cả nhà vẫn có thể ăn tối cùng nhau. | 我想跟爸爸视频通话，请他教我做他最拿手的菜。这样我们虽然不在一起，也能一起吃晚饭。<br>Tôi muốn gọi video cho bố, nhờ bố dạy tôi làm món sở trường của bố. Như vậy tuy không ở cùng chỗ, chúng tôi vẫn có thể cùng ăn tối. | 跟我视频 là khẩu ngữ rút gọn; câu rõ hơn cho người học. |
| ctx_x_film_radio_011 | 我想推荐给姐姐。她每天坐车要一个小时，正好可以在路上听。<br>Tôi muốn giới thiệu cho chị gái. Mỗi ngày chị phải đi xe một tiếng, rất tiện nghe trên đường. | 我想推荐给姐姐，因为她很喜欢感人的家庭故事，有空的时候可以看一看。<br>Tôi muốn giới thiệu cho chị gái vì chị rất thích những câu chuyện gia đình cảm động, lúc rảnh có thể xem thử. | Bài gốc xem phim truyền hình, mẫu chỉ nghe trên xe thiếu phân biệt; đề cập xem lại khi rảnh thay vì nghe. |
| ctx_x_haircut_011 | 后面的长度刚好，不过两边看起来有点儿不一样。麻烦您再帮我看一下。<br>Độ dài phía sau vừa rồi, nhưng hai bên trông hơi lệch. Phiền anh xem lại giúp tôi. | 后面的头发长度正好，不过两边好像不太一样长。麻烦您再帮我修一下。<br>Độ dài tóc phía sau vừa vặn, nhưng hai bên hình như dài không đều. Phiền anh/chị sửa lại giúp tôi. | Vừa rồi trong VI nhầm thời gian với vừa vặn; diễn đạt đối xứng tự nhiên. |
| ctx_x_work_meeting_011 | 我会比较这两周的错误次数，再问同事每天要多花多少时间。<br>Tôi sẽ so sánh số lỗi trong hai tuần rồi hỏi đồng nghiệp mỗi ngày phải tốn thêm bao nhiêu thời gian. | 我会比较这两周的错误次数，再问同事每天花的时间是多了还是少了。<br>Tôi sẽ so sánh số lỗi trong hai tuần, rồi hỏi đồng nghiệp thời gian làm mỗi ngày tăng hay giảm. | Mẫu cũ hỏi mặc định tốn thêm thời gian; dùng so sánh trung lập để đánh giá hiệu quả. |
| ctx_x_museum_history_011 | 我会选那张老地图。把它跟今天的地图放在一起，就能看出城市的变化。<br>Tôi sẽ chọn tấm bản đồ cũ. Đặt cạnh bản đồ hiện nay là thấy thành phố thay đổi thế nào. | 我会选那块老招牌。它以前用来写商店的名字，通过它可以了解过去的生活。<br>Tôi sẽ chọn tấm biển hiệu cũ. Trước đây nó dùng để ghi tên cửa hàng; qua nó có thể hiểu thêm cuộc sống xưa. | Mẫu chọn bản đồ không phải hiện vật xác định trong bài; chọn tấm biển được nhắc. |
| ctx_x_protect_team_011 | 我会先问那位同事愿不愿意换班。如果他不方便，我们就一起想别的办法。<br>Tôi sẽ hỏi trước xem đồng nghiệp ấy có muốn đổi ca không. Nếu bạn ấy không tiện, chúng tôi sẽ cùng tìm cách khác. | 我会先问那位同事能不能多上一班。如果他不方便，我们就重新安排，尽量不增加他的工作时间。<br>Tôi sẽ hỏi đồng nghiệp ấy trước xem có thể làm thêm một ca không. Nếu không thuận tiện, chúng tôi sẽ sắp xếp lại, cố gắng không tăng thời gian làm việc của anh ấy. | Đề hỏi thêm ca, mẫu cũ đổi ca. |

Nhãn mới: “Cách nói khác · AI”; “Chỉ để tham khảo, chưa duyệt bản ngữ. Mẫu này chỉ có chữ, không có âm thanh riêng.” Hiển thị sau hai lượt nói, mặc định đóng; không có nút nghe cho mẫu mới.

## LOOP 8 — L-04 (AI, chưa bản ngữ duyệt)
40 mục HSK3 đứng đầu theo SUBTLEX-CH rank, tie theo ID, gồm hai mục đồng chữ 得 khác âm/nghĩa; không diễn giải rank của chữ đa âm là tần suất riêng từng nghĩa. Bốn bộ 10 câu phản xạ tự nói, mục tiêu bắt đầu trong 2 giây, không bắt buộc giới hạn. Thời gian chỉ đo mở mẫu; không dùng mic, TTS, FSRS hay chấm đúng sai; mọi câu khác đúng nghĩa đều có thể phù hợp.

| ID / từ | Pinyin | Rank nguồn | Đề tiếng Việt | Mẫu AI Trung |
|---|---|---:|---|---|
| v_hsk25_0683 / 会 | huì | 14 | Chiều nay có cuộc họp. | 今天下午有个会。 |
| v_hsk25_0678 / 还 | huán | 39 | Tôi sẽ trả sách cho bạn. | 我会把书还给你。 |
| v_hsk25_0506 / 把 | bǎ | 40 | Hãy đặt cốc lên bàn. | 请把杯子放在桌子上。 |
| v_hsk25_0583 / 得 | dé | 49 | Cô ấy đạt giải nhất. | 她得了第一名。 |
| v_hsk25_0587 / 得 | děi | 49 | Tôi phải đi ngay. | 我得马上走。 |
| v_hsk25_0819 / 如果 | rúguǒ | 60 | Nếu trời mưa, tôi sẽ ở nhà. | 如果下雨，我就在家。 |
| v_hsk25_0975 / 只 | zhǐ | 61 | Tôi chỉ uống một cốc nước. | 我只喝了一杯水。 |
| v_hsk25_0519 / 被 | bèi | 65 | Điện thoại của tôi bị em trai lấy đi. | 我的手机被弟弟拿走了。 |
| v_hsk25_0941 / 用 | yòng | 81 | Hãy viết bằng tiếng Trung. | 请用中文写。 |
| v_hsk25_0895 / 像 | xiàng | 89 | Cậu ấy trông giống bố. | 他长得像他爸爸。 |
| v_hsk25_0731 / 可 | kě | 97 | Hôm nay nóng thật đấy! | 今天可真热啊！ |
| v_hsk25_0875 / 为 | wèi | 98 | Tôi rất vui cho bạn. | 我真为你高兴。 |
| v_hsk25_0912 / 需要 | xūyào | 101 | Tôi cần thêm thời gian. | 我需要更多时间。 |
| v_hsk25_0640 / 干 | gàn | 107 | Anh làm việc ở đây bao lâu rồi? | 你在这儿干了多久了？ |
| v_hsk25_0939 / 应该 | yīnggāi | 115 | Bạn nên nghỉ một lát. | 你应该休息一下。 |
| v_hsk25_0544 / 才 | cái | 120 | Anh ấy mới hai mươi tuổi. | 他才二十岁。 |
| v_hsk25_0949 / 又 | yòu | 124 | Hôm nay anh ấy lại đến rồi. | 他今天又来了。 |
| v_hsk25_0981 / 中 | zhōng | 126 | Trong số những cuốn sách này, tôi thích cuốn này nhất. | 这些书中，我最喜欢这一本。 |
| v_hsk25_0635 / 该 | gāi | 129 | Đến giờ ăn cơm rồi. | 该吃饭了。 |
| v_hsk25_0646 / 更 | gèng | 134 | Hôm nay lạnh hơn hôm qua. | 今天比昨天更冷。 |
| v_hsk25_0578 / 带 | dài | 139 | Mang theo ô nhé. | 记得带伞。 |
| v_hsk25_0813 / 然后 | ránhòu | 145 | Ăn cơm trước, sau đó học. | 先吃饭，然后学习。 |
| v_hsk25_0925 / 一样 | yíyàng | 150 | Chúng ta có sở thích giống nhau. | 我们的爱好一样。 |
| v_hsk25_0581 / 当然 | dāngrán | 163 | Tất nhiên tôi có thể giúp bạn. | 我当然可以帮你。 |
| v_hsk25_0908 / 行 | xíng | 165 | Làm thế này được không? | 这样做行吗？ |
| v_hsk25_0892 / 相信 | xiāngxìn | 168 | Tôi tin bạn. | 我相信你。 |
| v_hsk25_0816 / 认为 | rènwéi | 171 | Tôi cho rằng cách này rất tốt. | 我认为这个办法很好。 |
| v_hsk25_0771 / 明白 | míngbai | 175 | Giờ tôi hiểu rồi. | 我现在明白了。 |
| v_hsk25_0934 / 一直 | yìzhí | 176 | Tôi vẫn luôn đợi bạn. | 我一直在等你。 |
| v_hsk25_0591 / 地方 | dìfang | 181 | Đây là một nơi yên tĩnh. | 这是个安静的地方。 |
| v_hsk25_0616 / 发生 | fāshēng | 184 | Chuyện gì đã xảy ra? | 发生了什么事？ |
| v_hsk25_0978 / 只是 | zhǐshì | 196 | Tôi chỉ hơi mệt thôi. | 我只是有点儿累。 |
| v_hsk25_0747 / 离开 | líkāi | 202 | Anh ấy đã rời công ty. | 他已经离开公司了。 |
| v_hsk25_0922 / 一定 | yídìng | 204 | Ngày mai tôi nhất định đến. | 我明天一定来。 |
| v_hsk25_0801 / 起 | qǐ | 205 | Tôi dậy lúc sáu giờ mỗi ngày. | 我每天六点起。 |
| v_hsk25_0617 / 发现 | fāxiàn | 207 | Tôi phát hiện một vấn đề. | 我发现了一个问题。 |
| v_hsk25_0611 / 而且 | érqiě | 212 | Cô ấy hát hay, hơn nữa còn biết nhảy. | 她唱歌很好听，而且会跳舞。 |
| v_hsk25_0525 / 必须 | bìxū | 214 | Bạn phải đến đúng giờ. | 你必须按时到。 |
| v_hsk25_0624 / 放 | fàng | 216 | Đừng để túi lên ghế. | 别把包放在椅子上。 |
| v_hsk25_0876 / 为了 | wèile | 220 | Để học tốt tiếng Trung, tôi luyện tập mỗi ngày. | 为了学好中文，我每天练习。 |

Nhãn mới trong modal: Phản xạ HSK3 · 2 giây; Chọn một bộ 10 câu; Bắt đầu câu; Đã qua 2 giây · cứ tiếp tục thử nói; Xem mẫu sau khi thử nói; Bạn mở mẫu trước/sau mốc 2 giây; Câu mẫu để đối chiếu; Từ mục tiêu; Câu tiếp; 10/10 câu đã xem; Chọn bộ khác. Không chấm đúng/sai, ghi âm hoặc lưu điểm FSRS.

## LOOP 9 — L-09 (AI, chưa bản ngữ duyệt)
20 câu mới, cộng 10 overlay từ R20 thành 30/88 câu. Chỉ thay nhiễu, giữ đúng đáp án và index, câu nguồn, câu hỏi, giải thích, toàn bộ TTS. Nhiễu dựa trên sai lệch sự kiện/điều kiện, không phải chỉ làm dài câu; biên độ độ dài trung bình ở 20 câu 3,25→0,90 chữ, heuristic dài nhất 77,5%→18,92%, ngắn nhất 0%→12,25%; may rủi chọn 1/5 = 20%. Đây không phải tỷ lệ người học.

| Gói/câu | Mốc nguồn | Nhiễu gốc | Đề xuất | Lý do |
|---|---|---|---|---|
| ctx_x_factory_orders_011:0 / 0 | l01–l03 | 客户取消订单了 | 订单数量减少了 | Phân biệt tăng đơn, thời điểm giao, thiết bị và chuẩn bị. |
| ctx_x_factory_orders_011:0 / 1 | l01–l03 | 设备全部坏了 | 设备数量不够了 | Phân biệt tăng đơn, thời điểm giao, thiết bị và chuẩn bị. |
| ctx_x_factory_orders_011:0 / 2 | l01–l03 | 工人都请假了 | 交货时间推迟了 | Phân biệt tăng đơn, thời điểm giao, thiết bị và chuẩn bị. |
| ctx_x_factory_orders_011:0 / 4 | l01–l03 | 商品已经卖完了 | 准备材料太慢了 | Phân biệt tăng đơn, thời điểm giao, thiết bị và chuẩn bị. |
| ctx_x_inspection_table_011:0 / 0 | l02 | 粗心放错的商品 | 超过规定长度的商品 | Kích thước dưới hoặc trên chuẩn đều không được giao; ghi số không đồng nghĩa đạt. |
| ctx_x_inspection_table_011:0 / 1 | l02 | 长度超过标准的商品 | 低于规定长度的商品 | Kích thước dưới hoặc trên chuẩn đều không được giao; ghi số không đồng nghĩa đạt. |
| ctx_x_inspection_table_011:0 / 2 | l02 | 没有检查过的商品 | 刚记录完数字的商品 | Kích thước dưới hoặc trên chuẩn đều không được giao; ghi số không đồng nghĩa đạt. |
| ctx_x_inspection_table_011:0 / 4 | l02 | 长度低于标准的商品 | 还没有测量的商品 | Kích thước dưới hoặc trên chuẩn đều không được giao; ghi số không đồng nghĩa đạt. |
| ctx_x_salary_discussion_011:1 / 0 | l01–l02 | 工资完全没有变化 | 每月的收入减少了 | Thu nhập tháng tăng; các thay đổi khác không được nêu. |
| ctx_x_salary_discussion_011:1 / 1 | l01–l02 | 不需要上班 | 上班的路更近了 | Thu nhập tháng tăng; các thay đổi khác không được nêu. |
| ctx_x_salary_discussion_011:1 / 2 | l01–l02 | 每天回家更早 | 每天工作时间短了 | Thu nhập tháng tăng; các thay đổi khác không được nêu. |
| ctx_x_salary_discussion_011:1 / 3 | l01–l02 | 马上停止工作 | 每月收入没有变化 | Thu nhập tháng tăng; các thay đổi khác không được nêu. |
| ctx_x_doctor_visit_011:1 / 0 | l04–l06 | 停止喝水 | 现在就要去打针 | Theo lời bác sĩ trong bài; phân biệt điều kiện tái khám với không cần tiêm. Không phải tư vấn y tế. |
| ctx_x_doctor_visit_011:1 / 1 | l04–l06 | 不用再注意身体 | 不用休息只喝水 | Theo lời bác sĩ trong bài; phân biệt điều kiện tái khám với không cần tiêm. Không phải tư vấn y tế. |
| ctx_x_doctor_visit_011:1 / 2 | l04–l06 | 马上打针 | 明天必须再检查 | Theo lời bác sĩ trong bài; phân biệt điều kiện tái khám với không cần tiêm. Không phải tư vấn y tế. |
| ctx_x_doctor_visit_011:1 / 4 | l04–l06 | 继续加班 | 多喝水继续工作 | Theo lời bác sĩ trong bài; phân biệt điều kiện tái khám với không cần tiêm. Không phải tư vấn y tế. |
| ctx_x_clinic_help_011:1 / 0 | l04–l05 | 感谢他，但不想去医院 | 很感谢他，但认为这样做太麻烦 | Đối chiếu cảm xúc người mẹ, không nhầm với lời cảm ơn của viện trưởng. |
| ctx_x_clinic_help_011:1 / 1 | l04–l05 | 认为他来得太迟了 | 觉得他应该先送少年回到家里 | Đối chiếu cảm xúc người mẹ, không nhầm với lời cảm ơn của viện trưởng. |
| ctx_x_clinic_help_011:1 / 2 | l04–l05 | 觉得他应该先送孩子回家 | 很感谢他，但不想学习他的做法 | Đối chiếu cảm xúc người mẹ, không nhầm với lời cảm ơn của viện trưởng. |
| ctx_x_clinic_help_011:1 / 4 | l04–l05 | 感谢他，但担心费用太高 | 感谢他的帮助，但觉得他来晚了 | Đối chiếu cảm xúc người mẹ, không nhầm với lời cảm ơn của viện trưởng. |
| ctx_x_rented_flat_011:1 / 0 | l04–l06 | 把两间都租下来 | 请房东修好第一间厕所 | Phân biệt phòng thứ hai và thời điểm ký sau hai ngày. |
| ctx_x_rented_flat_011:1 / 1 | l04–l06 | 请房东降低房租 | 过两天再看另一间房子 | Phân biệt phòng thứ hai và thời điểm ký sau hai ngày. |
| ctx_x_rented_flat_011:1 / 3 | l04–l06 | 马上搬进第一间 | 当天签第一间的合同 | Phân biệt phòng thứ hai và thời điểm ký sau hai ngày. |
| ctx_x_rented_flat_011:1 / 4 | l04–l06 | 再去买一台电视 | 先搬进去再签租房合同 | Phân biệt phòng thứ hai và thời điểm ký sau hai ngày. |
| ctx_x_online_shop_011:0 / 0 | l02–l03 | 网址打不开 | 买家拍的图片看不清 | Hình ảnh trùng cửa hàng khác là phát hiện; không đánh đồng với giá thấp. |
| ctx_x_online_shop_011:0 / 1 | l02–l03 | 商品没有任何介绍 | 广告没写商品的价格 | Hình ảnh trùng cửa hàng khác là phát hiện; không đánh đồng với giá thấp. |
| ctx_x_online_shop_011:0 / 2 | l02–l03 | 网友拒绝聊天 | 照片都是店家自己拍的 | Hình ảnh trùng cửa hàng khác là phát hiện; không đánh đồng với giá thấp. |
| ctx_x_online_shop_011:0 / 3 | l02–l03 | 运费比商品价格更高 | 商品价格高于平时 | Hình ảnh trùng cửa hàng khác là phát hiện; không đánh đồng với giá thấp. |
| ctx_x_commute_bus_011:1 / 0 | l04–l05 | 没有，决定走路 | 没赶上车，要等下辆 | Phân biệt kịp xe, có chỗ ngồi và trình tự nhắn tin. |
| ctx_x_commute_bus_011:1 / 1 | l04–l05 | 坐错了车 | 上了车，却没有座位 | Phân biệt kịp xe, có chỗ ngồi và trình tự nhắn tin. |
| ctx_x_commute_bus_011:1 / 2 | l04–l05 | 没有，改坐出租车 | 上了车，发现坐错了 | Phân biệt kịp xe, có chỗ ngồi và trình tự nhắn tin. |
| ctx_x_commute_bus_011:1 / 4 | l04–l05 | 回家拿手机了 | 没赶上车，只能走路 | Phân biệt kịp xe, có chỗ ngồi và trình tự nhắn tin. |
| ctx_x_language_club_011:0 / 0 | l02–l04 | 觉得课堂太简单 | 嫌别人说得太慢了 | Phân biệt sợ người lạ, sợ làm phiền với suy đoán khác. |
| ctx_x_language_club_011:0 / 1 | l02–l04 | 不喜欢老师讲笑话 | 怕老师不讲笑话 | Phân biệt sợ người lạ, sợ làm phiền với suy đoán khác. |
| ctx_x_language_club_011:0 / 2 | l02–l04 | 已经会说得很快 | 怕同学们不愿交流 | Phân biệt sợ người lạ, sợ làm phiền với suy đoán khác. |
| ctx_x_language_club_011:0 / 3 | l02–l04 | 没有机会参加考试 | 觉得自己不必练习 | Phân biệt sợ người lạ, sợ làm phiền với suy đoán khác. |
| ctx_x_school_award_011:0 / 0 | l02–l03 | 帮老师发奖 | 顺利讲完，但没能获奖 | Đối chiếu quên một phần và không được giải. |
| ctx_x_school_award_011:0 / 1 | l02–l03 | 迟到没参加 | 太放松，把内容全讲完 | Đối chiếu quên một phần và không được giải. |
| ctx_x_school_award_011:0 / 2 | l02–l03 | 没有准备任何内容 | 没准备好，就没去比赛 | Đối chiếu quên một phần và không được giải. |
| ctx_x_school_award_011:0 / 3 | l02–l03 | 获得了第一名 | 顺利讲完，得了第一名 | Đối chiếu quên một phần và không được giải. |
| ctx_x_school_award_011:1 / 0 | l05–l06 | 觉得自己不用再学习 | 获奖以后就不必再努力 | Không kiêu và vẫn tiếp tục cố gắng. |
| ctx_x_school_award_011:1 / 1 | l05–l06 | 认为自己永远第一 | 觉得自己永远是第一名 | Không kiêu và vẫn tiếp tục cố gắng. |
| ctx_x_school_award_011:1 / 3 | l05–l06 | 拒绝和同学说话 | 很得意，不想继续努力 | Không kiêu và vẫn tiếp tục cố gắng. |
| ctx_x_school_award_011:1 / 4 | l05–l06 | 反对说话人参加 | 认为自己已经学得很好 | Không kiêu và vẫn tiếp tục cố gắng. |
| ctx_x_football_fans_011:0 / 0 | l01–l04 | 队员不再比赛 | 自己的队进了一球 | Đối phương ghi thêm bàn trong 10 giây cuối, không nhầm đội. |
| ctx_x_football_fans_011:0 / 1 | l01–l04 | 父亲关闭了广播 | 双方都没有再进球 | Đối phương ghi thêm bàn trong 10 giây cuối, không nhầm đội. |
| ctx_x_football_fans_011:0 / 2 | l01–l04 | 说话人的队赢了 | 对方的进球被取消 | Đối phương ghi thêm bàn trong 10 giây cuối, không nhầm đội. |
| ctx_x_football_fans_011:0 / 3 | l01–l04 | 比赛推迟了 | 自己的队首次得分 | Đối phương ghi thêm bàn trong 10 giây cuối, không nhầm đội. |
| ctx_x_zoo_family_011:0 / 1 | l01–l03 | 马上想回家 | 有些害怕，想回家 | Con gấu chơi trong nước, hổ gây ngạc nhiên vì lớn. |
| ctx_x_zoo_family_011:0 / 2 | l01–l03 | 把图片送给别人 | 觉得老虎没有特点 | Con gấu chơi trong nước, hổ gây ngạc nhiên vì lớn. |
| ctx_x_zoo_family_011:0 / 3 | l01–l03 | 表示不喜欢老虎 | 很高兴，觉得它很小 | Con gấu chơi trong nước, hổ gây ngạc nhiên vì lớn. |
| ctx_x_zoo_family_011:0 / 4 | l01–l03 | 觉得老虎很小 | 觉得老虎玩水有趣 | Con gấu chơi trong nước, hổ gây ngạc nhiên vì lớn. |
| ctx_x_film_radio_011:1 / 0 | l04–l06 | 演员长得帅 | 男演员长得特别帅 | Phân biệt vẻ ngoài diễn viên, bình luận chương trình và tình cảm gia đình. |
| ctx_x_film_radio_011:1 / 1 | l04–l06 | 节目的网址 | 听众谈论故事的方式 | Phân biệt vẻ ngoài diễn viên, bình luận chương trình và tình cảm gia đình. |
| ctx_x_film_radio_011:1 / 3 | l04–l06 | 电视剧的广告 | 人物的生活用品 | Phân biệt vẻ ngoài diễn viên, bình luận chương trình và tình cảm gia đình. |
| ctx_x_film_radio_011:1 / 4 | l04–l06 | 每天播放的时间 | 电视剧的播放时间 | Phân biệt vẻ ngoài diễn viên, bình luận chương trình và tình cảm gia đình. |
| ctx_x_lost_wallet_011:1 / 1 | l05–l06 | 请店员过来认人 | 只请他说出丢钱包的时间和地点 | Cảnh sát kiểm tra đồ trong ví; không hỏi ảnh hoặc bên thứ ba. |
| ctx_x_lost_wallet_011:1 / 2 | l05–l06 | 让他找出以前拍过的钱包照片 | 请他找出以前拍的钱包照片 | Cảnh sát kiểm tra đồ trong ví; không hỏi ảnh hoặc bên thứ ba. |
| ctx_x_lost_wallet_011:1 / 3 | l05–l06 | 请他写出丢钱包的地点 | 让他联系银行去确认账户的余额 | Cảnh sát kiểm tra đồ trong ví; không hỏi ảnh hoặc bên thứ ba. |
| ctx_x_lost_wallet_011:1 / 4 | l05–l06 | 请他联系银行确认余额 | 请找到钱包的顾客帮忙确认身份 | Cảnh sát kiểm tra đồ trong ví; không hỏi ảnh hoặc bên thứ ba. |
| ctx_x_skin_health_011:0 / 0 | l01–l03 | 使用以前的商品后发烧 | 洗脸时闻到商品的味道后开始咳嗽 | Theo bài là da khó chịu sau dùng sản phẩm; không phải tư vấn y tế. |
| ctx_x_skin_health_011:0 / 1 | l01–l03 | 皮肤在运动后受伤 | 换了洗脸商品以后眼睛开始疼 | Theo bài là da khó chịu sau dùng sản phẩm; không phải tư vấn y tế. |
| ctx_x_skin_health_011:0 / 2 | l01–l03 | 闻到商品的味道以后头晕 | 发现旧商品的味道比以前更浓 | Theo bài là da khó chịu sau dùng sản phẩm; không phải tư vấn y tế. |
| ctx_x_skin_health_011:0 / 3 | l01–l03 | 洗脸后眼睛开始疼 | 使用以前的商品以后开始头痛 | Theo bài là da khó chịu sau dùng sản phẩm; không phải tư vấn y tế. |
| ctx_x_skin_health_011:1 / 0 | l04–l05 | 只看广告决定 | 先看看商品广告再用 | Theo bài là dừng dùng trước và tái khám có điều kiện; phương án sai không phải lời khuyên. |
| ctx_x_skin_health_011:1 / 1 | l04–l05 | 把旧商品全部扔掉 | 换味道更浓的商品用 | Theo bài là dừng dùng trước và tái khám có điều kiện; phương án sai không phải lời khuyên. |
| ctx_x_skin_health_011:1 / 2 | l04–l05 | 马上买更多商品 | 先购买另一种新商品 | Theo bài là dừng dùng trước và tái khám có điều kiện; phương án sai không phải lời khuyên. |
| ctx_x_skin_health_011:1 / 4 | l04–l05 | 继续每天多用 | 继续用几天看看效果 | Theo bài là dừng dùng trước và tái khám có điều kiện; phương án sai không phải lời khuyên. |
| ctx_x_museum_history_011:0 / 0 | l02–l03 | 记录参观人数 | 说明商店营业时间 | Cùng bối cảnh biển hiệu nhưng mục đích là ghi tên cửa hàng. |
| ctx_x_museum_history_011:0 / 1 | l02–l03 | 显示当天的天气 | 写出商品的价格 | Cùng bối cảnh biển hiệu nhưng mục đích là ghi tên cửa hàng. |
| ctx_x_museum_history_011:0 / 2 | l02–l03 | 作为门票使用 | 介绍商店的地址 | Cùng bối cảnh biển hiệu nhưng mục đích là ghi tên cửa hàng. |
| ctx_x_museum_history_011:0 / 3 | l02–l03 | 介绍所有国家 | 记录来店的客人 | Cùng bối cảnh biển hiệu nhưng mục đích là ghi tên cửa hàng. |
| ctx_x_museum_history_011:1 / 0 | l05 | 把物品带回家研究 | 只能通过介绍牌了解物品 | Hai cách xem ảnh hoặc hỏi nhân viên, không có quy định bắt buộc. |
| ctx_x_museum_history_011:1 / 1 | l05 | 只通过购买介绍的书 | 请工作人员把物品带回家 | Hai cách xem ảnh hoặc hỏi nhân viên, không có quy định bắt buộc. |
| ctx_x_museum_history_011:1 / 2 | l05 | 只看门口的介绍牌 | 先参加活动才可以看图片 | Hai cách xem ảnh hoặc hỏi nhân viên, không có quy định bắt buộc. |
| ctx_x_museum_history_011:1 / 3 | l05 | 必须先参加统一讲座 | 只能看物品，不能问工作人员 | Hai cách xem ảnh hoặc hỏi nhân viên, không có quy định bắt buộc. |
| ctx_x_late_evening_011:1 / 0 | l03–l06 | 已经不愿意见他 | 愿意借东西，但不愿再见他 | Không ghét hàng xóm, chỉ mong đừng phiền quá muộn. |
| ctx_x_late_evening_011:1 / 1 | l03–l06 | 想每天晚上找他 | 不介意邻居晚上来打扰 | Không ghét hàng xóm, chỉ mong đừng phiền quá muộn. |
| ctx_x_late_evening_011:1 / 3 | l03–l06 | 要求邻居搬走 | 不想借东西，希望邻居搬走 | Không ghét hàng xóm, chỉ mong đừng phiền quá muộn. |
| ctx_x_late_evening_011:1 / 4 | l03–l06 | 不愿意借给他任何东西 | 希望每天晚上去找邻居 | Không ghét hàng xóm, chỉ mong đừng phiền quá muộn. |

## LOOP 10 — L-12 (không sinh câu Trung–Việt mới)
20 gói mở rộng đầu tiên, lấy đúng 3 câu liên tiếp l01–l03 trong mỗi gói, không dịch lại và không ghép TTS cho câu khác. Chỉ sau 3 sự kiện ended thì cho phép người học yêu cầu xem 3 câu. Nếu thiếu bất kỳ clip nào thì báo lỗi và thử lại cả đoạn, không phát bằng voice khác, không chấm hoặc lưu FSRS.

| Gói | 3 ID MP3 đã đối chiếu |
|---|---|
| ctx_x_factory_orders_011 | ctx_x_factory_orders_011_l01 → audio/ctx_x_factory_orders_011_l01.mp3, ctx_x_factory_orders_011_l02 → audio/ctx_x_factory_orders_011_l02.mp3, ctx_x_factory_orders_011_l03 → audio/ctx_x_factory_orders_011_l03.mp3 |
| ctx_x_inspection_table_011 | ctx_x_inspection_table_011_l01 → audio/ctx_x_inspection_table_011_l01.mp3, ctx_x_inspection_table_011_l02 → audio/ctx_x_inspection_table_011_l02.mp3, ctx_x_inspection_table_011_l03 → audio/ctx_x_inspection_table_011_l03.mp3 |
| ctx_x_heat_break_011 | ctx_x_heat_break_011_l01 → audio/ctx_x_heat_break_011_l01.mp3, ctx_x_heat_break_011_l02 → audio/ctx_x_heat_break_011_l02.mp3, ctx_x_heat_break_011_l03 → audio/ctx_x_heat_break_011_l03.mp3 |
| ctx_x_machine_layout_011 | ctx_x_machine_layout_011_l01 → audio/ctx_x_machine_layout_011_l01.mp3, ctx_x_machine_layout_011_l02 → audio/ctx_x_machine_layout_011_l02.mp3, ctx_x_machine_layout_011_l03 → audio/ctx_x_machine_layout_011_l03.mp3 |
| ctx_x_fire_notice_011 | ctx_x_fire_notice_011_l01 → audio/ctx_x_fire_notice_011_l01.mp3, ctx_x_fire_notice_011_l02 → audio/ctx_x_fire_notice_011_l02.mp3, ctx_x_fire_notice_011_l03 → audio/ctx_x_fire_notice_011_l03.mp3 |
| ctx_x_salary_discussion_011 | ctx_x_salary_discussion_011_l01 → audio/ctx_x_salary_discussion_011_l01.mp3, ctx_x_salary_discussion_011_l02 → audio/ctx_x_salary_discussion_011_l02.mp3, ctx_x_salary_discussion_011_l03 → audio/ctx_x_salary_discussion_011_l03.mp3 |
| ctx_x_training_day_011 | ctx_x_training_day_011_l01 → audio/ctx_x_training_day_011_l01.mp3, ctx_x_training_day_011_l02 → audio/ctx_x_training_day_011_l02.mp3, ctx_x_training_day_011_l03 → audio/ctx_x_training_day_011_l03.mp3 |
| ctx_x_shift_clock_011 | ctx_x_shift_clock_011_l01 → audio/ctx_x_shift_clock_011_l01.mp3, ctx_x_shift_clock_011_l02 → audio/ctx_x_shift_clock_011_l02.mp3, ctx_x_shift_clock_011_l03 → audio/ctx_x_shift_clock_011_l03.mp3 |
| ctx_x_doctor_visit_011 | ctx_x_doctor_visit_011_l01 → audio/ctx_x_doctor_visit_011_l01.mp3, ctx_x_doctor_visit_011_l02 → audio/ctx_x_doctor_visit_011_l02.mp3, ctx_x_doctor_visit_011_l03 → audio/ctx_x_doctor_visit_011_l03.mp3 |
| ctx_x_clinic_help_011 | ctx_x_clinic_help_011_l01 → audio/ctx_x_clinic_help_011_l01.mp3, ctx_x_clinic_help_011_l02 → audio/ctx_x_clinic_help_011_l02.mp3, ctx_x_clinic_help_011_l03 → audio/ctx_x_clinic_help_011_l03.mp3 |
| ctx_x_healthy_habits_011 | ctx_x_healthy_habits_011_l01 → audio/ctx_x_healthy_habits_011_l01.mp3, ctx_x_healthy_habits_011_l02 → audio/ctx_x_healthy_habits_011_l02.mp3, ctx_x_healthy_habits_011_l03 → audio/ctx_x_healthy_habits_011_l03.mp3 |
| ctx_x_rented_flat_011 | ctx_x_rented_flat_011_l01 → audio/ctx_x_rented_flat_011_l01.mp3, ctx_x_rented_flat_011_l02 → audio/ctx_x_rented_flat_011_l02.mp3, ctx_x_rented_flat_011_l03 → audio/ctx_x_rented_flat_011_l03.mp3 |
| ctx_x_kitchen_cooking_011 | ctx_x_kitchen_cooking_011_l01 → audio/ctx_x_kitchen_cooking_011_l01.mp3, ctx_x_kitchen_cooking_011_l02 → audio/ctx_x_kitchen_cooking_011_l02.mp3, ctx_x_kitchen_cooking_011_l03 → audio/ctx_x_kitchen_cooking_011_l03.mp3 |
| ctx_x_market_trip_011 | ctx_x_market_trip_011_l01 → audio/ctx_x_market_trip_011_l01.mp3, ctx_x_market_trip_011_l02 → audio/ctx_x_market_trip_011_l02.mp3, ctx_x_market_trip_011_l03 → audio/ctx_x_market_trip_011_l03.mp3 |
| ctx_x_online_shop_011 | ctx_x_online_shop_011_l01 → audio/ctx_x_online_shop_011_l01.mp3, ctx_x_online_shop_011_l02 → audio/ctx_x_online_shop_011_l02.mp3, ctx_x_online_shop_011_l03 → audio/ctx_x_online_shop_011_l03.mp3 |
| ctx_x_commute_bus_011 | ctx_x_commute_bus_011_l01 → audio/ctx_x_commute_bus_011_l01.mp3, ctx_x_commute_bus_011_l02 → audio/ctx_x_commute_bus_011_l02.mp3, ctx_x_commute_bus_011_l03 → audio/ctx_x_commute_bus_011_l03.mp3 |
| ctx_x_business_trip_011 | ctx_x_business_trip_011_l01 → audio/ctx_x_business_trip_011_l01.mp3, ctx_x_business_trip_011_l02 → audio/ctx_x_business_trip_011_l02.mp3, ctx_x_business_trip_011_l03 → audio/ctx_x_business_trip_011_l03.mp3 |
| ctx_x_school_exams_011 | ctx_x_school_exams_011_l01 → audio/ctx_x_school_exams_011_l01.mp3, ctx_x_school_exams_011_l02 → audio/ctx_x_school_exams_011_l02.mp3, ctx_x_school_exams_011_l03 → audio/ctx_x_school_exams_011_l03.mp3 |
| ctx_x_school_new_term_011 | ctx_x_school_new_term_011_l01 → audio/ctx_x_school_new_term_011_l01.mp3, ctx_x_school_new_term_011_l02 → audio/ctx_x_school_new_term_011_l02.mp3, ctx_x_school_new_term_011_l03 → audio/ctx_x_school_new_term_011_l03.mp3 |
| ctx_x_language_club_011 | ctx_x_language_club_011_l01 → audio/ctx_x_language_club_011_l01.mp3, ctx_x_language_club_011_l02 → audio/ctx_x_language_club_011_l02.mp3, ctx_x_language_club_011_l03 → audio/ctx_x_language_club_011_l03.mp3 |

Nhãn UI: Nghe liền 3 câu; Chọn bộ 5 đoạn; Nghe 3 câu liên tiếp; Đang nghe câu 1/3–3/3; Dừng lượt nghe; Đã nghe đủ 3 câu. Hãy tự tóm tắt trước khi xem chữ; Đã thử tóm tắt, xem 3 câu; Nghe mù lại; Đoạn tiếp; Chưa phát đủ 3 câu. Hãy thử lại khi có kết nối; 5/5 đoạn đã nghe; không ghi âm, không tự chấm hay tính vào FSRS.

Tiêu đề đối chiếu mới: “Đối chiếu 3 câu”; chuyển focus đến phần đọc để không tự cuộn xuống cuối.

## v1.4 · Âm đọc tham khảo theo từng chữ
Đối chiếu dạng phồn thể và các âm trong Từ điển Hán Nôm Thi Viện. Đây là âm theo mặt chữ, không phải nghĩa dịch. Chưa có người bản ngữ duyệt.
- v_hsk25_1022 北部 · trống → bắc bộ · [北](https://hvdic.thivien.net/whv/%E5%8C%97) [部](https://hvdic.thivien.net/whv/%E9%83%A8)
- v_hsk25_1039 并 · trống → tịnh · [並](https://hvdic.thivien.net/whv/%E4%B8%A6)
- v_hsk25_1045 不断 · trống → bất đoạn · [不](https://hvdic.thivien.net/whv/%E4%B8%8D) [斷](https://hvdic.thivien.net/whv/%E6%96%B7)
- v_hsk25_1046 不够 · trống → bất cú · [不](https://hvdic.thivien.net/whv/%E4%B8%8D) [夠](https://hvdic.thivien.net/whv/%E5%A4%A0)
- v_hsk25_1048 不论 · trống → bất luận · [不](https://hvdic.thivien.net/whv/%E4%B8%8D) [論](https://hvdic.thivien.net/whv/%E8%AB%96)
- v_hsk25_1050 部 · trống → bộ · [部](https://hvdic.thivien.net/whv/%E9%83%A8)
- v_hsk25_1052 部分 · trống → bộ phận · [部](https://hvdic.thivien.net/whv/%E9%83%A8) [分](https://hvdic.thivien.net/whv/%E5%88%86)
- v_hsk25_1057 部门 · trống → bộ môn · [部](https://hvdic.thivien.net/whv/%E9%83%A8) [門](https://hvdic.thivien.net/whv/%E9%96%80)
- v_hsk25_1132 戴 · trống → đái · [戴](https://hvdic.thivien.net/whv/%E6%88%B4)
- v_hsk25_1165 东部 · trống → đông bộ · [東](https://hvdic.thivien.net/whv/%E6%9D%B1) [部](https://hvdic.thivien.net/whv/%E9%83%A8)
- v_hsk25_1200 费用 · trống → phí dụng · [費](https://hvdic.thivien.net/whv/%E8%B2%BB) [用](https://hvdic.thivien.net/whv/%E7%94%A8)
- v_hsk25_1220 干 · trống → can · [乾](https://hvdic.thivien.net/whv/%E4%B9%BE)
- v_hsk25_1241 胳膊 · trống → cách bác · [胳](https://hvdic.thivien.net/whv/%E8%83%B3) [膊](https://hvdic.thivien.net/whv/%E8%86%8A)
- v_hsk25_1304 坏处 · trống → hoại xứ · [壞](https://hvdic.thivien.net/whv/%E5%A3%9E) [處](https://hvdic.thivien.net/whv/%E8%99%95)
- v_hsk25_1313 活泼 · trống → hoạt bát · [活](https://hvdic.thivien.net/whv/%E6%B4%BB) [潑](https://hvdic.thivien.net/whv/%E6%BD%91)
- v_hsk25_1320 基本上 · trống → cơ bản thượng · [基](https://hvdic.thivien.net/whv/%E5%9F%BA) [本](https://hvdic.thivien.net/whv/%E6%9C%AC) [上](https://hvdic.thivien.net/whv/%E4%B8%8A)
- v_hsk25_1347 价钱 · trống → giá tiền · [價](https://hvdic.thivien.net/whv/%E5%83%B9) [錢](https://hvdic.thivien.net/whv/%E9%8C%A2)
- v_hsk25_1371 郊区 · trống → giao khu · [郊](https://hvdic.thivien.net/whv/%E9%83%8A) [區](https://hvdic.thivien.net/whv/%E5%8D%80)
- v_hsk25_1452 懒 · trống → lãn · [懶](https://hvdic.thivien.net/whv/%E6%87%B6)
- v_hsk25_1470 联系 · trống → liên hệ · [聯](https://hvdic.thivien.net/whv/%E8%81%AF) [繫](https://hvdic.thivien.net/whv/%E7%B9%AB)
- v_hsk25_1473 两 · trống → lưỡng · [兩](https://hvdic.thivien.net/whv/%E5%85%A9)
- v_hsk25_1522 南部 · trống → nam bộ · [南](https://hvdic.thivien.net/whv/%E5%8D%97) [部](https://hvdic.thivien.net/whv/%E9%83%A8)
- v_hsk25_1534 嗯 · trống → ân · [嗯](https://hvdic.thivien.net/whv/%E5%97%AF)
- v_hsk25_1579 强 · trống → cường · [強](https://hvdic.thivien.net/whv/%E5%BC%B7)
- v_hsk25_1599 全部 · trống → toàn bộ · [全](https://hvdic.thivien.net/whv/%E5%85%A8) [部](https://hvdic.thivien.net/whv/%E9%83%A8)
- v_hsk25_1615 扔 · trống → nhưng · [扔](https://hvdic.thivien.net/whv/%E6%89%94)
- v_hsk25_1651 剩 · trống → thặng · [剩](https://hvdic.thivien.net/whv/%E5%89%A9)
- v_hsk25_1684 受不了 · trống → thụ bất liễu · [受](https://hvdic.thivien.net/whv/%E5%8F%97) [不](https://hvdic.thivien.net/whv/%E4%B8%8D) [了](https://hvdic.thivien.net/whv/%E4%BA%86)
- v_hsk25_1689 熟悉 · trống → thục tất · [熟](https://hvdic.thivien.net/whv/%E7%86%9F) [悉](https://hvdic.thivien.net/whv/%E6%82%89)
- v_hsk25_1693 树林 · trống → thụ lâm · [樹](https://hvdic.thivien.net/whv/%E6%A8%B9) [林](https://hvdic.thivien.net/whv/%E6%9E%97)
- v_hsk25_1695 帅 · trống → soái · [帥](https://hvdic.thivien.net/whv/%E5%B8%A5)
- v_hsk25_1714 台 · trống → đài · [臺](https://hvdic.thivien.net/whv/%E8%87%BA)
- v_hsk25_1715 抬 · trống → đài · [抬](https://hvdic.thivien.net/whv/%E6%8A%AC)
- v_hsk25_1717 态度 · trống → thái độ · [態](https://hvdic.thivien.net/whv/%E6%85%8B) [度](https://hvdic.thivien.net/whv/%E5%BA%A6)
- v_hsk25_1773 味道 · trống → vị đạo · [味](https://hvdic.thivien.net/whv/%E5%91%B3) [道](https://hvdic.thivien.net/whv/%E9%81%93)
- v_hsk25_1788 西部 · trống → tây bộ · [西](https://hvdic.thivien.net/whv/%E8%A5%BF) [部](https://hvdic.thivien.net/whv/%E9%83%A8)
- v_hsk25_1789 西红柿 · trống → tây hồng thị · [西](https://hvdic.thivien.net/whv/%E8%A5%BF) [紅](https://hvdic.thivien.net/whv/%E7%B4%85) [柿](https://hvdic.thivien.net/whv/%E6%9F%BF)
- v_hsk25_1796 咸 · trống → hàm · [鹹](https://hvdic.thivien.net/whv/%E9%B9%B9)
- v_hsk25_1813 小伙子 · trống → tiểu hoả tử · [小](https://hvdic.thivien.net/whv/%E5%B0%8F) [伙](https://hvdic.thivien.net/whv/%E4%BC%99) [子](https://hvdic.thivien.net/whv/%E5%AD%90)
- v_hsk25_1843 烟 · trống → yên · [煙](https://hvdic.thivien.net/whv/%E7%85%99)
- v_hsk25_1893 友谊 · trống → hữu nghị · [友](https://hvdic.thivien.net/whv/%E5%8F%8B) [誼](https://hvdic.thivien.net/whv/%E8%AA%BC)
- v_hsk25_1908 月饼 · trống → nguyệt bính · [月](https://hvdic.thivien.net/whv/%E6%9C%88) [餅](https://hvdic.thivien.net/whv/%E9%A4%85)
- v_hsk25_1919 早晨 · trống → tảo thần · [早](https://hvdic.thivien.net/whv/%E6%97%A9) [晨](https://hvdic.thivien.net/whv/%E6%99%A8)
- v_hsk25_1924 着 · trống → trước · [著](https://hvdic.thivien.net/whv/%E8%91%97)
- v_hsk25_1947 值得 · trống → trị đắc · [值](https://hvdic.thivien.net/whv/%E5%80%BC) [得](https://hvdic.thivien.net/whv/%E5%BE%97)
## Hiệu chỉnh lời thoại, ví dụ và giải thích
- 第二天我收听了一个节目，听众都在谈这部电视剧的人。 → 第二天我收听了一个节目，听众都在谈论这部电视剧里的人物。
- Hôm sau tôi nghe một chương trình, thính giả đều bàn về nhân vật bộ phim. → Hôm sau tôi nghe một chương trình, các thính giả đều bàn luận về những nhân vật trong bộ phim truyền hình này.
- Điều tôi thích không phải các nhân vật chính đẹp trai thế nào, mà là tình cảm của họ với gia đình. → Điều tôi thích không phải là các nam diễn viên ấy đẹp trai đến đâu, mà là tình cảm họ dành cho gia đình.
- 这个问题是全球的问题。 → 这是一个全球性的问题。
- Zhège wèntí shì quánqiú de wèntí. → Zhè shì yí ge quánqiúxìng de wèntí.
- Dòng 2 nói vốn tưởng vô聊. → Ở câu thứ hai, người kể nói ban đầu mình tưởng bộ phim sẽ rất tẻ nhạt.
- Dòng 4 yêu cầu本人 ký, không được thay. → Câu thứ tư yêu cầu đích thân người đó ký, không được ký thay.
- Dòng 3 ghi dùng để说明商店的名字. → Câu thứ ba cho biết mục đích là nêu tên cửa hàng.
- Cùng phát triển khoa học kỹ thuật, Internet đã trở thành phần quan trọng của kinh tế toàn cầu. → Cùng với sự phát triển của khoa học và công nghệ, Internet đã trở thành một phần quan trọng của nền kinh tế toàn cầu.

## v1.4 · Giao diện và tra từ
- 男演员 trong câu thứ tư của bài 60 · nhân vật chính → nam diễn viên. Câu gốc tiếng Trung giữ nguyên.
- Buổi học hôm nay chỉ có nút bắt đầu → thêm chọn bài 1–77 và Mở bài học.
- Ưu tiên lượt quá hạn lâu, sau đó đến tần suất. → Ôn mục quá hạn trước, sau đó học mới theo bài.
- Mặc định hồ sơ mới với trần 60 lượt/ngày → nêu thêm 6 mục mới trong trần 60.
- Cài đặt không có lời nhắc → Mỗi tuần, hãy xuất hồ sơ JSON để sao lưu tiến độ.
- Bốn nút luyện âm riêng → Luyện phát âm. Phản xạ HSK3 → Ôn nền HSK 3 (tùy chọn), ẩn trong mục này.
- Chi tiết kỹ năng ở đầu Tiến độ → Đã học HSK 4 và Từ hay quên, các dữ liệu phụ có thể mở rộng.
- Liên kết báo cáo cũ → tài liệu trong ZIP. Nhãn ứng dụng v1.3 → v1.4.
- Từ không liên kết được với nghĩa trong kho → các chú giải bổ sung sau, do AI soạn, chưa duyệt bản ngữ.

- 两 → hai, vài
- 别 → đừng, khác
- 等 → đợi, vân vân
- 三 → ba
- 点 → giờ, điểm, chút
- 赶不上 → không kịp
- 车 → xe
- 会 → biết, sẽ, cuộc họp
- 一点儿 → một chút
- 能 → có thể
- 南京 → Nam Kinh
- 上海 → Thượng Hải
- 个 → cái, chiếc (lượng từ)
- 一下 → một chút, một lần
- 楼 → tầng, tòa nhà
- 也 → cũng
- 这里 → ở đây
- 站 → trạm, đứng
- 一方面 → một mặt
- 另一方面 → mặt khác
- 千 → nghìn
- 元 → đồng nhân dân tệ
- 水 → nước
- 双 → đôi
- 鞋 → giày
- 才 → mới, chỉ
- 是 → là
- 时 → lúc, khi
- 一样 → giống nhau
- 帮 → giúp
- 回来 → trở về
- 大学 → đại học
- 你 → bạn
- 复习 → ôn tập
- 不错 → khá tốt
- 和 → và, cùng
- 着 → đang, duy trì trạng thái
- 吃 → ăn
- 高 → cao
- 瓶 → chai
- 碗 → bát
- 后 → sau
- 里 → trong
- 不要 → đừng, không muốn
- 一些 → một số
- 钱 → tiền
- 从 → từ
- 雨伞 → ô che mưa
- 哪里 → ở đâu
- 一起 → cùng nhau
- 玩 → chơi
- 只 → chỉ, con (lượng từ)
- 那么 → như vậy, thế thì
- 最 → nhất
- 新 → mới
- 就座 → ngồi vào chỗ
- 以及 → và, cùng với
- 学生 → học sinh, sinh viên
- 支 → chiếc, cây (lượng từ)
- 切 → cắt, thái
- 成 → thành, trở thành
- 锅 → nồi, chảo
- 一定 → nhất định
- 尝 → nếm
- 家 → nhà, gia đình
- 歌 → bài hát
- 通车 → thông xe
- 手势 → cử chỉ tay
- 那里 → ở đó
- 常 → thường
- 照顾 → chăm sóc
- 回 → về, lần
- 回去 → trở về
- 聊天 → trò chuyện
- 下来 → xuống, tiếp diễn
- 比 → so với
- 湿 → ướt
- 冷 → lạnh
- 老年人 → người cao tuổi
- 输入 → nhập vào
- 段 → đoạn
- 离 → cách, rời
- 欣赏 → thưởng thức
- 向 → hướng về, với
- 说 → nói
- 话 → lời nói
- 为 → vì, cho
- 看望 → đến thăm
- 别人 → người khác
- 笑 → cười
- 一下子 → trong chốc lát
- 享受 → tận hưởng
- 一半 → một nửa
- 付款 → thanh toán
- 手续 → thủ tục
- 实现 → thực hiện, đạt được
- 中 → trong, giữa
- 靠 → dựa vào
- 行动 → hành động
- 了解 → tìm hiểu, hiểu rõ
- 过去 → trước đây, đi qua
- 需求 → nhu cầu
- 企业 → doanh nghiệp
- 怎么 → thế nào
- 小李 → Tiểu Lý (tên người)
- 找到 → tìm thấy
- 扇 → cánh (lượng từ cho cửa), quạt
- 修不了 → không sửa được
- 订单 → đơn hàng
- 设备 → thiết bị
- 周 → tuần
- 以 → lấy, bằng, để
- 厘米 → xăng-ti-mét
- 晕 → chóng mặt
- 门 → cửa
- 墙 → tường
- 张 → tờ, chiếc (lượng từ)
- 仓库 → nhà kho
- 纸 → giấy
- 拿 → cầm, lấy
- 手套 → găng tay
- 确认 → xác nhận
- 班 → lớp, ca làm
- 夜里 → ban đêm
- 嗓子 → cổ họng
- 发热 → sốt, nóng lên
- 摔倒 → ngã
- 叫 → gọi, tên là
- 包 → túi, gói
- 他人 → người khác
- 饮食 → ăn uống
- 精神 → tinh thần
- 早晚 → sáng tối, sớm muộn
- 刷牙 → đánh răng
- 上下班 → đi làm và tan làm
- 另一 → một … khác
- 里面 → bên trong
- 签 → ký
- 合同 → hợp đồng
- 百 → trăm
- 青菜 → rau xanh
- 买家 → người mua
- 可靠 → đáng tin
- 位子 → chỗ ngồi
- 坐 → ngồi, đi bằng
- 出 → ra
- 不然 → nếu không thì
- 车票 → vé xe, vé tàu
- 路 → đường
- 安心 → yên tâm
- 一般 → thông thường
- 进步 → tiến bộ
- 题 → câu hỏi, đề bài
- 解法 → cách giải
- 错 → sai
- 组织 → tổ chức
- 画画 → vẽ tranh
- 自觉 → tự giác
- 怕 → sợ
- 不用 → không cần
- 想到 → nghĩ đến
- 这么 → như thế này
- 派 → cử, phái
- 大声 → to tiếng
- 球 → bóng
- 心里 → trong lòng
- 一直 → suốt, luôn
- 消 → tan, tiêu đi
- 输赢 → thắng thua
- 约定 → hẹn, thỏa thuận
- 打球 → chơi bóng
- 它 → nó
- 口哨 → tiếng huýt sáo
- 它们 → chúng
- 今晚 → tối nay
- 花 → hoa, tiêu tốn
- 售货 → bán hàng
- 起来 → đứng lên, bắt đầu
- 年 → năm
- 平静 → bình tĩnh, yên tĩnh
- 店员 → nhân viên cửa hàng
- 客户 → khách hàng
- 签名 → ký tên
- 钱包 → ví tiền
- 不见 → không thấy, mất
- 刚才 → vừa nãy
- 还 → còn, cũng, trả lại
- 山 → núi
- 顺着 → men theo
- 阵 → đợt, cơn
- 同伴 → bạn đồng hành
- 明确 → rõ ràng, làm rõ
- 试用 → dùng thử
- 布 → vải
- 关 → đóng, tắt
- 洗脸 → rửa mặt
- 浓 → đậm, đặc
- 听课 → nghe giảng
- 则 → thì, còn
- 面对面 → mặt đối mặt
- 词 → từ
- 替 → thay cho
- 博物馆 → bảo tàng
- 门铃 → chuông cửa
- 借 → mượn, cho mượn
- 推荐 → giới thiệu, đề xuất
- 贵 → đắt, quý
- 功能 → chức năng
- 跟读 → đọc theo
- 跟着 → theo sau
- 学会 → học được
- 就算 → cho dù
- 路线 → tuyến đường
- 谈论 → bàn luận
- 人物 → nhân vật
