# priority_fixes.md — P0 chất lượng 74 bài, không phải patch runtime

**Phạm vi:** bài 4–77; đối chiếu catalog nguồn của auto (base f54ffef, catalog được giữ nguyên); 441 bản đề xuất vòng 14–24. Chỉ lỗi làm sai nghĩa, khóa không đủ căn cứ hoặc nhiễu lộ đến mức không cần đọc. Không phải danh sách tất cả vấn đề. Không tự merge/deploy, tất cả `native_reviewed: false`.

**Kết quả chọn:** 21 mục độc lập (A: 5; B: 7; C: 9).
**Trạng thái:** A = lỗi nghĩa/logic rõ từ nguyên văn (vẫn cần Codex kiểm và giáo viên duyệt). B = khóa hoặc tiền giả định có vấn đề, giữ nguyên hiện tại cho tới khi duyệt ứng viên. C = nhiễu lộ rõ, ứng viên có cùng chủ đề; cần kiểm không có khóa thứ hai. Không có sửa chữ chính văn/MP3.

## A. Nghĩa sai hoặc mất thông tin
### 01. Bài 20 · `ctx_library_010` · `items[4].vi` — P0/A
- Căn cứ: `ctx_library_010_l05`: 我以前基础不好，现在写作文时基本上可以自己完成。
- Lý do: 基本上 bổ nghĩa cho 可以自己完成, không bổ nghĩa cho 作文; bản cũ làm hiểu bài văn cơ bản.
- Nguồn đề xuất: auto_lab/round-16-lessons-20-27.json. `native_reviewed: false`.
- Cũ: Nền tảng trước kia của tôi không tốt, nay viết bài văn cơ bản đã có thể tự hoàn thành.
- Ứng viên: Trước đây nền tảng của tôi không tốt; nay khi viết bài văn, về cơ bản tôi đã có thể tự hoàn thành.
- Không đổi zh/token/MP3; kiểm tra trước khi áp dụng.

### 02. Bài 35 · `ctx_x_inspection_table_011` · `items[2].vi` — P0/A
- Căn cứ: `ctx_x_inspection_table_011_l03`: 他把粗的和细的商品分开，再把数字记下来。
- Lý do: 粗/细 đối lập theo kích thước tiết diện, không phải mức độ thô/nhẵn; ngữ cảnh kiểm kích thước. Chưa biết vật cụ thể, dùng to/nhỏ theo bề ngang thay vì khẳng định độ dày.
- Nguồn đề xuất: auto_lab/round-17-lessons-28-35.json. `native_reviewed: false`.
- Cũ: Anh ấy tách sản phẩm thô và mảnh ra, rồi ghi lại các con số.
- Ứng viên: Anh ấy tách những sản phẩm có bề ngang lớn và nhỏ ra, rồi ghi lại các số liệu.
- Không đổi zh/token/MP3; kiểm tra trước khi áp dụng.

### 03. Bài 50 · `ctx_x_business_trip_011` · `items[3].vi` — P0/A
- Căn cứ: `ctx_x_business_trip_011_l04`: 从这里到那个城市的距离大约两百公里，开车需要三个小时左右。
- Lý do: 左右 sau 三个小时 biểu thị xấp xỉ; bản cũ làm mất nghĩa đích.
- Nguồn đề xuất: auto_lab/round-19-lessons-44-51.json. `native_reviewed: false`.
- Cũ: Từ đây đến thành phố đó khoảng hai trăm ki-lô-mét, lái xe cần ba tiếng.
- Ứng viên: Từ đây đến thành phố đó khoảng hai trăm ki-lô-mét, lái xe mất khoảng ba tiếng.
- Khi được duyệt, đồng bộ `rewrite.answer_vi` (cùng câu Trung); kiểm tra bản sao dịch khác nếu có.
- Không đổi zh/token/MP3; kiểm tra trước khi áp dụng.

### 04. Bài 60 · `ctx_x_film_radio_011` · `items[3].vi` — P0/A
- Căn cứ: `ctx_x_film_radio_011_l04`: 我喜欢的不是那些男演员有多帅，而是他们对家人的感情。
- Lý do: 男演员 là nam diễn viên, không phải nhân vật chính; bản cũ đổi đối tượng. Câu nguồn còn mơ hồ họ/nhân vật, xem riêng B60 Q2 dưới đây.
- Nguồn đề xuất: auto_lab/round-22-lessons-60-67.json. `native_reviewed: false`.
- Cũ: Điều tôi thích không phải các nhân vật chính đẹp trai thế nào, mà là tình cảm của họ với gia đình.
- Ứng viên: Điều tôi thích không phải là các nam diễn viên đẹp trai đến mức nào, mà là tình cảm của họ với gia đình.
- Khi được duyệt, đồng bộ `rewrite.answer_vi` (cùng câu Trung); kiểm tra bản sao dịch khác nếu có.
- Không đổi zh/token/MP3; kiểm tra trước khi áp dụng.

### 05. Bài 63 · `ctx_x_lost_wallet_011` · `items[5].vi` — P0/A
- Căn cứ: `ctx_x_lost_wallet_011_l06`: 警察检查后把它还给我，我向他表示感谢，觉得这件事真巧。
- Lý do: 真巧 là thật trùng hợp; may mắn là cách suy diễn, không truyền nghĩa từ đích.
- Nguồn đề xuất: auto_lab/round-22-lessons-60-67.json. `native_reviewed: false`.
- Cũ: Sau khi kiểm tra cảnh sát trả ví cho tôi, tôi cảm ơn anh ấy, thấy mình thật may.
- Ứng viên: Sau khi kiểm tra, cảnh sát trả ví cho tôi; tôi cảm ơn anh ấy và thấy sự việc thật trùng hợp.
- Không đổi zh/token/MP3; kiểm tra trước khi áp dụng.

## B. Khóa thiếu căn cứ hoặc có nguy cơ dạy sai (chưa đổi khóa)
### 06. Bài 34 · `ctx_x_factory_orders_011` · `reading_questions[0]` — P0/B
- Căn cứ: `ctx_x_factory_orders_011_l01`: 这个月，厂里接到了大量订单，货的数量比上个月多了一倍。 · `ctx_x_factory_orders_011_l02`: 现有的设备基本够用，但是工人不得不加班。
- Lý do: 大量订单 không nói số đơn nhiều hơn tháng trước; 货的数量 nhiều gấp đôi. Khóa nhầm đại lượng.
- Nguồn đề xuất: kiểm trực tiếp catalog vòng 25. `native_reviewed: false`.
- Cũ: 工厂为什么需要加班？ / Vì sao xưởng cần tăng ca?; khóa index 3: **订单数量增加了 / Số lượng đơn tăng**; giải thích: Dòng 1 cho biết lượng hàng tăng gấp đôi; dòng 2 nói thiết bị vẫn đủ dùng.
- Ứng viên để duyệt: 工厂为什么需要加班？ / Vì sao xưởng cần tăng ca?; giữ vị trí index 3, đổi hoặc giữ nội dung khóa: **货的数量增加了 / Số lượng hàng tăng**. Giải thích: Dòng 1 nói lượng hàng gấp đôi tháng trước; dòng 2 nói công nhân phải tăng ca.
- Nếu duyệt, đồng bộ `reading` vì bằng đúng Q1 nguồn.
- Giữ nguyên hiện tại. Kiểm toàn bộ nhiễu và khóa mới trước khi áp dụng; không sửa chính văn.

### 07. Bài 38 · `ctx_x_fire_notice_011` · `reading_questions[1]` — P0/B
- Căn cứ: `ctx_x_fire_notice_011_l05`: 一位工人点名，知道人数后向负责人说明情况。
- Lý do: Điểm danh biết số người rồi báo tình hình; không xác nhận nội dung báo cáo chỉ là số người.
- Nguồn đề xuất: kiểm trực tiếp catalog vòng 25. `native_reviewed: false`.
- Cũ: 工人到外面以后做了什么？ / Công nhân làm gì khi ra ngoài?; khóa index 1: **点名并报告人数 / Điểm danh và báo số người**; giải thích: Dòng 5 nói điểm danh, biết số người rồi báo tình hình.
- Ứng viên để duyệt: 工人到外面以后做了什么？ / Công nhân làm gì khi ra ngoài?; giữ vị trí index 1, đổi hoặc giữ nội dung khóa: **点名后向负责人说明情况 / Điểm danh rồi báo tình hình cho người phụ trách**. Giải thích: Dòng 5 nêu 点名，知道人数后向负责人说明情况.
- Giữ nguyên hiện tại. Kiểm toàn bộ nhiễu và khóa mới trước khi áp dụng; không sửa chính văn.

### 08. Bài 57 · `ctx_x_zoo_family_011` · `reading_questions[1]` — P0/B
- Căn cứ: `ctx_x_zoo_family_011_l05`: 儿子想给动物拍图片，我让他安静，不要吹口哨或大声喊。
- Lý do: Lý do không làm phiền động vật là suy luận hợp lý, không được nói rõ. Câu hỏi dạng sự kiện khiến đòi căn cứ quá mức.
- Nguồn đề xuất: kiểm trực tiếp catalog vòng 25. `native_reviewed: false`.
- Cũ: 父亲为什么叫孩子安静？ / Người bố bảo con yên lặng để làm gì?; khóa index 2: **不打扰动物 / Không làm phiền động vật**; giải thích: Dòng 5 nói không huýt sáo hoặc la lớn khi ở gần động vật.
- Ứng viên để duyệt: 从文中可以推测，父亲为什么叫孩子安静？ / Có thể suy ra vì sao bố bảo con yên lặng?; giữ vị trí index 2, đổi hoặc giữ nội dung khóa: **不打扰动物 / Không làm phiền động vật**. Giải thích: Dòng 5 nêu không huýt sáo hay la lớn gần động vật; không làm phiền động vật là suy luận hợp lý nhất, không phải lời nói trực tiếp. Giáo viên cần xác nhận tính duy nhất.
- Giữ nguyên hiện tại. Kiểm toàn bộ nhiễu và khóa mới trước khi áp dụng; không sửa chính văn.

### 09. Bài 60 · `ctx_x_film_radio_011` · `reading_questions[1]` — P0/B
- Căn cứ: `ctx_x_film_radio_011_l03`: 第二天我收听了一个节目，听众都在谈这部电视剧的人。 · `ctx_x_film_radio_011_l04`: 我喜欢的不是那些男演员有多帅，而是他们对家人的感情。
- Lý do: Khóa nói 人物 còn dòng 4 chủ ngữ 男演员 và đại từ 他们. Không tự quyết họ là nhân vật hay diễn viên ngoài đời; P1 l03 không được Dot chạm.
- Nguồn đề xuất: kiểm trực tiếp catalog vòng 25. `native_reviewed: false`.
- Cũ: 说话人最喜欢电视剧的哪一点？ / Người kể thích điều gì nhất ở phim?; khóa index 2: **人物对家人的感情 / Tình cảm nhân vật dành cho gia đình**; giải thích: Dòng 4 dùng 不是…而是… phân biệt đúng điều người kể thích.
- Ứng viên để duyệt: 说话人最喜欢电视剧的哪一点？ / Người kể thích điều gì nhất ở phim?; giữ vị trí index 2, đổi hoặc giữ nội dung khóa: **他们对家人的感情 / Tình cảm của họ đối với gia đình**. Giải thích: Dòng 4 đối lập 男演员有多帅 và 他们对家人的感情; cần giáo viên xác nhận đại từ và ý định người viết trước khi chọn sửa. Không sửa câu nguồn.
- Giữ nguyên hiện tại. Kiểm toàn bộ nhiễu và khóa mới trước khi áp dụng; không sửa chính văn.

### 10. Bài 62 · `ctx_x_legal_advice_011` · `reading_questions[1]` — P0/B
- Căn cứ: `ctx_x_legal_advice_011_l03`: 律师说解决这种事需要了解法律，不能乱说或随便签名。 · `ctx_x_legal_advice_011_l04`: 对于这份合同，律师与朋友一起认真地看了每一条内容。
- Lý do: Dòng 3 là lời khuyên hiểu luật; dòng 4 là việc hai người đã làm. Khóa ghép hai việc thành lời khuyên trước hết.
- Nguồn đề xuất: kiểm trực tiếp catalog vòng 25. `native_reviewed: false`.
- Cũ: 律师建议他先做什么？ / Luật sư khuyên trước hết làm gì?; khóa index 4: **了解法律并认真看合同 / Hiểu pháp luật và đọc kỹ hợp đồng**; giải thích: Dòng 3–4 nêu việc tìm hiểu luật và đọc hợp đồng cẩn thận.
- Ứng viên để duyệt: 律师说需要了解什么，又和朋友一起做了什么？ / Luật sư nói cần tìm hiểu gì, rồi cùng bạn làm gì?; giữ vị trí index 4, đổi hoặc giữ nội dung khóa: **了解法律并认真看合同 / Hiểu pháp luật và đọc kỹ hợp đồng**. Giải thích: Dòng 3 nói cần hiểu luật; dòng 4 hai người đọc kỹ từng điều khoản.
- Giữ nguyên hiện tại. Kiểm toàn bộ nhiễu và khóa mới trước khi áp dụng; không sửa chính văn.

### 11. Bài 63 · `ctx_x_lost_wallet_011` · `reading_questions[1]` — P0/B
- Căn cứ: `ctx_x_lost_wallet_011_l05`: 我去找警察，准确说出里面的东西，有身份证和一张银行卡。 · `ctx_x_lost_wallet_011_l06`: 警察检查后把它还给我，我向他表示感谢，觉得这件事真巧。
- Lý do: Nguồn chỉ nói người kể tự mô tả chính xác vật trong ví và cảnh sát kiểm tra; không nói cảnh sát ra yêu cầu.
- Nguồn đề xuất: kiểm trực tiếp catalog vòng 25. `native_reviewed: false`.
- Cũ: 警察怎样确认钱包是他的？ / Cảnh sát xác minh ví là của người kể thế nào?; khóa index 0: **让他说出钱包里的东西并检查 / Yêu cầu nói đồ trong ví rồi kiểm tra**; giải thích: Dòng 5–6 mô tả cách xác nhận thông qua đồ bên trong.
- Ứng viên để duyệt: 警察怎样确认钱包是他的？ / Cảnh sát xác minh ví là của người kể thế nào?; giữ vị trí index 0, đổi hoặc giữ nội dung khóa: **他说出钱包里的东西，警察检查了 / Người kể nói đồ trong ví, cảnh sát kiểm tra**. Giải thích: Dòng 5–6 nêu mô tả và kiểm tra, không nêu ai yêu cầu.
- Giữ nguyên hiện tại. Kiểm toàn bộ nhiễu và khóa mới trước khi áp dụng; không sửa chính văn.

### 12. Bài 58 · `ctx_x_dating_evening_011` · `items[5].vi` — P0/B
- Căn cứ: `ctx_x_dating_evening_011_l06`: 两个人分开时，他对女朋友说了一声晚安，心里非常高兴。
- Lý do: 分开时 trong bối cảnh chúc ngủ ngon lúc kết thúc buổi hẹn; “chia tay” dễ khiến người học hiểu chấm dứt tình cảm. Không khẳng định bản dịch cũ chắc chắn sai, nhưng nguy cơ sai nghĩa đích.
- Nguồn đề xuất: auto_lab/round-20-lessons-52-59.json. `native_reviewed: false`.
- Cũ: Khi sắp chia tay, anh nói chúc ngủ ngon với bạn gái, trong lòng rất vui.
- Ứng viên: Lúc hai người tạm biệt nhau, anh chúc bạn gái ngủ ngon, trong lòng rất vui.
- Không đổi zh/token/MP3; kiểm tra trước khi áp dụng.

## C. Nhiễu quá lộ, không kiểm được đọc hiểu
### 13. Bài 37 · `ctx_x_machine_layout_011` · `reading_questions[1]` — P0/C
- Căn cứ: `ctx_x_machine_layout_011_l05`: 用完后要放回原来的地方，不可以随便扔在地上。
- Lý do: Đem về nhà, tặng, vứt rác: có thể chọn theo phép lịch sự nơi làm việc mà không đọc.
- Nguồn đề xuất: auto_lab/round-18-lessons-36-43.json. `native_reviewed: false`.
- Câu hỏi: 用完工具应该怎么做？ / Dùng xong dụng cụ nên làm gì?; khóa index 0, giữ nguyên: 放回原来的地方.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 放回原来的地方 → 放回原来的地方 / Đặt về chỗ cũ (khóa)
  - 1: 带回家 → 放进最近的箱子 / Đặt vào thùng gần nhất
  - 2: 送给同事 → 放到下一排桌子 / Đặt sang dãy bàn tiếp theo
  - 3: 扔进垃圾桶 → 交给管理人员保管 / Giao nhân viên quản lý giữ
  - 4: 放在地上 → 按大小重新摆放 / Xếp lại theo kích thước
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

### 14. Bài 44 · `ctx_x_healthy_habits_011` · `reading_questions[1]` — P0/C
- Căn cứ: `ctx_x_healthy_habits_011_l04`: 坚持吃早餐不光对身体有好处，还能让我上班时更有精神。 · `ctx_x_healthy_habits_011_l05`: 我买了新的牙膏，每天早晚刷牙，饭后用纸巾擦嘴。
- Lý do: Bốn thói quen bất lợi và một thói quen tốt; chọn theo kiến thức đời sống thay vì đọc. Nội dung là bài ngôn ngữ, không tư vấn sức khỏe.
- Nguồn đề xuất: auto_lab/round-19-lessons-44-51.json. `native_reviewed: false`.
- Câu hỏi: 说话人最近有什么改变？ / Người kể gần đây có thay đổi gì?; khóa index 4, giữ nguyên: 更注意吃早餐和口腔卫生.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 决定只吃快餐 → 更注意食物种类和运动时间 / Chú ý hơn loại thực phẩm và thời gian vận động
  - 1: 开始不刷牙 → 更注意中午吃饭和早睡 / Chú ý ăn trưa và ngủ sớm hơn
  - 2: 不再吃午餐 → 更注意午餐和晚餐的安排 / Chú ý hơn đến sắp xếp bữa trưa và tối
  - 3: 开始每天喝白酒 → 更注意洗手和饭后散步 / Chú ý rửa tay và đi dạo sau bữa ăn hơn
  - 4: 更注意吃早餐和口腔卫生 → 更注意吃早餐和口腔卫生 / Chú ý ăn sáng và vệ sinh răng miệng hơn (khóa)
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

### 15. Bài 49 · `ctx_x_commute_bus_011` · `reading_questions[1]` — P0/C
- Căn cứ: `ctx_x_commute_bus_011_l04`: 车到了以后，我正好还能赶上这辆车。 · `ctx_x_commute_bus_011_l05`: 我上车后找了一个空位子坐下，拿出手机给同事发信息。
- Lý do: Câu hỏi có/không; chỉ một phương án có rõ việc lên đúng xe. Đề xuất có ba phương án đã lên xe và khác chi tiết.
- Nguồn đề xuất: auto_lab/round-19-lessons-44-51.json. `native_reviewed: false`.
- Câu hỏi: 他最后坐上车了吗？ / Cuối cùng người kể có lên được xe không?; khóa index 3, giữ nguyên: 坐上了，还有空位子.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 没有，决定走路 → 没有，车已经开走了 / Không, xe đã chạy đi
  - 1: 坐错了车 → 坐上了，但是没有座位 / Có lên xe nhưng không có chỗ ngồi
  - 2: 没有，改坐出租车 → 没有，决定等下一辆车 / Không, quyết định đợi chuyến sau
  - 3: 坐上了，还有空位子 → 坐上了，还有空位子 / Có, còn chỗ trống (khóa)
  - 4: 回家拿手机了 → 坐上了，但坐错了车 / Có lên nhưng lên nhầm xe
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

### 16. Bài 53 · `ctx_x_language_club_011` · `reading_questions[1]` — P0/C
- Căn cứ: `ctx_x_language_club_011_l03`: 老师说跟别人说话时要有礼貌，但是不用太客气。 · `ctx_x_language_club_011_l04`: 我以前连在同学面前用汉语说一句都不敢，现在能讲两分钟了。 · `ctx_x_language_club_011_l05`: 老师鼓励我，说我的表现真棒，我听了很高兴。 · `ctx_x_language_club_011_l06`: 我从来没有想到自己会这么喜欢课堂活动，从此更有信心了。
- Lý do: Nhiều nhiễu cực đoan không luyện/không đi học; khóa duy nhất thể hiện tiến bộ nói có thời lượng rõ.
- Nguồn đề xuất: auto_lab/round-20-lessons-52-59.json. `native_reviewed: false`.
- Câu hỏi: 说话人现在有什么进步？ / Hiện người kể tiến bộ gì?; khóa index 3, giữ nguyên: 能讲两分钟了.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 只会讲笑话 → 能讲半分钟了 / Đã nói được nửa phút
  - 1: 只敢说一个词 → 能讲十分钟了 / Đã nói được mười phút
  - 2: 已经不去上课 → 能写一段话了 / Đã viết được một đoạn
  - 3: 能讲两分钟了 → 能讲两分钟了 / Đã nói được hai phút (khóa)
  - 4: 完全不需要练习 → 能听懂笑话了 / Đã nghe hiểu chuyện cười
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

### 17. Bài 61 · `ctx_x_haircut_011` · `reading_questions[1]` — P0/C
- Căn cứ: `ctx_x_haircut_011_l04`: 理发以后我正好要去见客户，所以请她细心一点儿。 · `ctx_x_haircut_011_l05`: 她问我这个样子有什么缺点，我指了指耳朵旁边的头发。 · `ctx_x_haircut_011_l06`: 她又帮我改了一下，效果很好，我对她的服务很满意。
- Lý do: Tự cắt, bỏ đi, từ chối là sai lộ bối cảnh phục vụ; đưa nhiễu kiểu sửa tóc/cách phản hồi.
- Nguồn đề xuất: auto_lab/round-22-lessons-60-67.json. `native_reviewed: false`.
- Câu hỏi: 店员最后是怎么做的？ / Cuối cùng nhân viên đã làm gì?; khóa index 1, giữ nguyên: 根据意见再次修改头发.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 让顾客自行理发 → 按照图片换成很短的发型 / Đổi sang kiểu tóc rất ngắn theo ảnh
  - 1: 根据意见再次修改头发 → 根据意见再次修改头发 / Sửa lại tóc theo ý kiến (khóa)
  - 2: 拒绝继续理发 → 请顾客再选择一种发型 / Yêu cầu khách chọn lại một kiểu tóc
  - 3: 换了一张图片 → 按照原来的样子继续理发 / Tiếp tục cắt theo kiểu ban đầu
  - 4: 马上离开商店 → 根据意见换了一张图片 / Đổi một tấm hình khác theo ý kiến
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

### 18. Bài 66 · `ctx_x_work_meeting_011` · `reading_questions[1]` — P0/C
- Căn cứ: `ctx_x_work_meeting_011_l06`: 最终大家同意先试用一周，看它能否起到积极的作用，再决定怎么改。
- Lý do: Đem phương pháp công việc về nhà riêng hoặc bỏ mọi đề xuất không cần đọc cũng dễ loại; đề xuất thay bằng thứ tự/thời gian thử.
- Nguồn đề xuất: auto_lab/round-22-lessons-60-67.json. `native_reviewed: false`.
- Câu hỏi: 大家最终决定怎样处理建议？ / Cuối cùng mọi người xử lý đề xuất thế nào?; khóa index 0, giữ nguyên: 先试用一周，再决定修改方法.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 先试用一周，再决定修改方法 → 先试用一周，再决定修改方法 / Dùng thử một tuần rồi quyết định chỉnh (khóa)
  - 1: 只在一个人家里使用 → 先试用一个月，再决定怎么改 / Dùng thử một tháng rồi quyết định sửa thế nào
  - 2: 直接使用一年 → 先修改工作方法，再试用一周 / Sửa cách làm trước rồi thử một tuần
  - 3: 马上拒绝所有建议 → 先在各组使用，不再进行讨论 / Dùng ở các nhóm trước, không thảo luận nữa
  - 4: 不再讨论工作 → 先继续讨论一周，再决定是否试用 / Thảo luận thêm một tuần rồi quyết định có thử không
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

### 19. Bài 71 · `ctx_x_museum_history_011` · `reading_questions[1]` — P0/C
- Căn cứ: `ctx_x_museum_history_011_l05`: 参观者可以自己看图片，也可以请工作人员介绍这些东西的历史。
- Lý do: Đem hiện vật về nhà là sai quá lộ; khóa duy nhất hai cách cụ thể. Các phương án mới đều là hai cách tham quan, phải đối chiếu nội dung bài.
- Nguồn đề xuất: auto_lab/round-23-lessons-68-75.json. `native_reviewed: false`.
- Câu hỏi: 参观者可以怎样了解物品？ / Khách có thể tìm hiểu hiện vật thế nào?; khóa index 4, giữ nguyên: 看图片或请工作人员介绍.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 把物品带回家研究 → 看介绍牌或向其他参观者提问 / Xem bảng giới thiệu hoặc hỏi khách khác
  - 1: 只通过购买介绍的书 → 看宣传片或购买物品介绍书 / Xem phim giới thiệu hoặc mua sách về hiện vật
  - 2: 只看门口的介绍牌 → 看门口的地图或听广播介绍 / Xem sơ đồ ở cửa hoặc nghe phát thanh giới thiệu
  - 3: 必须先参加统一讲座 → 看其他参观者的笔记或参加讲座 / Xem ghi chép của khách khác hoặc tham dự buổi giảng
  - 4: 看图片或请工作人员介绍 → 看图片或请工作人员介绍 / Xem ảnh hoặc nhờ nhân viên giới thiệu (khóa)
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

### 20. Bài 76 · `ctx_x_town_tour_011` · `reading_questions[0]` — P0/C
- Căn cứ: `ctx_x_town_tour_011_l03`: 从车站向右转，有一条小路通到河边的公园。
- Lý do: Sân bay/tàu/cổng sau trường lạc bối cảnh đi bộ từ bến đến công viên.
- Nguồn đề xuất: auto_lab/round-24-lessons-76-77.json. `native_reviewed: false`.
- Câu hỏi: 从车站如何走到公园附近？ / Từ trạm đi thế nào đến gần công viên?; khóa index 1, giữ nguyên: 向右转，沿小路走.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 向左转，坐火车 → 向左转，沿小路走 / Rẽ trái đi đường nhỏ
  - 1: 向右转，沿小路走 → 向右转，沿小路走 / Rẽ phải đi đường nhỏ (khóa)
  - 2: 一直走到机场 → 一直走，沿河边走 / Đi thẳng dọc bờ sông
  - 3: 先坐高速公路上的车 → 向右转，沿大路走 / Rẽ phải đi đường lớn
  - 4: 从学校的后门走 → 向左转，沿大路走 / Rẽ trái đi đường lớn
- Khi duyệt, đồng bộ `reading` vì là bản sao Q1.
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

### 21. Bài 77 · `ctx_x_protect_team_011` · `reading_questions[1]` — P0/C
- Căn cứ: `ctx_x_protect_team_011_l05`: 大家先帮同事找到合适的时间，再把新的安排告诉每个人。
- Lý do: Hủy việc toàn bộ, đuổi công ty, mua máy tính đều lạc mục tiêu đổi giờ; khóa duy nhất hợp lý và quá dài.
- Nguồn đề xuất: auto_lab/round-24-lessons-76-77.json. `native_reviewed: false`.
- Câu hỏi: 大家是怎样帮助他的？ / Mọi người giúp anh thế nào?; khóa index 4, giữ nguyên: 帮他找合适的时间并通知大家.
- Phương án trước → ứng viên (giữ vị trí):
  - 0: 取消所有人的工作 → 帮他换了工作地点并通知大家 / Giúp anh đổi nơi làm và thông báo mọi người
  - 1: 让他马上离开公司 → 帮他找到合适的时间但没通知大家 / Giúp anh tìm giờ phù hợp nhưng không thông báo mọi người
  - 2: 请他自己解决 → 先通知大家再帮他找合适的时间 / Thông báo mọi người trước rồi giúp anh tìm giờ phù hợp
  - 3: 给他买一台电脑 → 请负责人一个人安排新的时间 / Nhờ một mình người phụ trách sắp xếp giờ mới
  - 4: 帮他找合适的时间并通知大家 → 帮他找合适的时间并通知大家 / Giúp tìm giờ phù hợp và thông báo mọi người (khóa)
- Kiểm không có đáp án đúng thứ hai; chỉ ứng viên dữ liệu.

## Điều kiện bàn giao
- Chưa gom overlay, sắp câu hoặc các sửa văn phong nhỏ. Không coi toàn bộ 441 đề xuất là P0. Không chọn B69 Q1 chỉ vì độ dài; câu hỏi đối lập trực tuyến/trực tiếp vốn có thể suy từ khái niệm, cần bài kiểm chứng riêng nếu muốn thay. Không tự tạo việc mới.
- Với bản sao câu đọc, dịch reorder, lookup: Codex kiểm source equality và đồng bộ trường trùng khi duyệt. Dữ liệu đề xuất này không sửa `dist/`, bài học thực, localStorage, MP3, FSRS hoặc baseline.
- P0 ở đây là ưu tiên **nội dung học** do chủ dự án định nghĩa, không phải lỗi kỹ thuật phát hành. Mọi ngữ liệu AI chưa duyệt bản ngữ.
