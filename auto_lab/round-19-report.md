# Vòng 19 — rà bài 44–51 (không tích hợp)

8 bài, 48 lượt thoại, 16 câu đọc, 32 nhóm bài cuối; 108–143 chữ Hán/bài; 13–23 ID HSK4/bài. 52 đề xuất: 25 trường hiện có (12 đọc, 8 reorder, 5 VI), 24 overlay, 3 hold audio. Tích lũy 287 đề xuất, 48/74 bài trong đợt 4–77. Tất cả native_reviewed:false.

## Ưu tiên trước khi gộp
- Bài 50 `ctx_x_business_trip_011_l04`: ba tiếng **khoảng** (三个小时左右), VI hiện mất sắc thái xấp xỉ, chính là mục tiêu ngữ pháp. Đề xuất đồng bộ câu VI và bản VI ở rewrite.answer_vi nếu chọn gộp; không đổi số liệu/chữ Trung/MP3. Q1 chỉ nêu phương án đổi phương tiện dự kiến vì mưa, không suy ra đã đi.
- Bài 49 Q2 `ctx_x_commute_bus_011`: khóa trước là lựa chọn duy nhất trả lời có đi được xe. Nhiễu mới có cả lên xe nhưng sai chỗ ngồi/nhầm xe, buộc đọc l04–l05. Bài 46 Q1: 5 lựa chọn cùng 5 chữ, phải phân biệt việc trước và sau; bài 47 Q1: 5 lựa chọn đều 4 chữ, phải đọc 稍高. Bài 44 Q2: khóa dài, các nhiễu cũ là thói quen hiển nhiên xấu; chuyển sang 4 mô tả thay đổi gần chủ đề nhưng không được xác nhận trong bài. Không coi nội dung sức khỏe trong bài là tư vấn.
- Bài 45 Q1/Q2, 47 Q2, 48 Q1/Q2, 50 Q1, 51 Q1/Q2: nhiễu cùng tình huống, cân độ dài, đối chiếu nguồn. 12 bộ đọc; giữ nguyên câu hỏi/khóa/explanation gốc.
- 5 VI: `ctx_x_rented_flat_011_l06` 估计 là nhận định, 过两天 khoảng hai hôm; `ctx_x_market_trip_011_l05` làm rõ so sánh món giống như cửa hàng trước; `ctx_x_online_shop_011_l05` 小心买到 = coi chừng mua phải; `ctx_x_business_trip_011_l04` 左右; `ctx_x_school_exams_011_l03` 完成功课 = hoàn thành bài vở. Rà đồng bộ những vị trí cùng câu nếu chọn gộp.
- 8 reorder tách theo cấu trúc, nhấn mạnh 不光/还, 尽管/但是, 先/再, 稍, 难道, 正好, 大约/左右, 千万不要. Chỉ khôi phục câu mẫu, không kết luận mọi biến thể khác sai.
- 24 overlay nghe/điền/viết, chưa tích hợp. Nghe kiểm số lượng khuyến mãi, thời gian và thứ tự, ghi nhãn sai dữ kiện; không nghe tai thật. Viết buộc dùng ngữ pháp, không tự đánh giá kết quả.

## Hold bản ngữ/MP3
- `ctx_x_rented_flat_011_l02`: 光很好 → 采光很好; kiểm từ mục tiêu 光.
- `ctx_x_kitchen_cooking_011_l06`: 功夫还要多练 hơi gượng; ứng viên 厨艺还需要多练 có thể mất từ mục tiêu, **không gộp** khi chưa tìm cách giữ ID.
- `ctx_x_commute_bus_011_l02`: 已经快要到了 có thể rút 快要到了 nhưng không chắc là lỗi; giữ nguồn.
- Bài 45 l03 loại phí chưa xác định, không tự diễn giải. Nếu sửa Trung phải duyệt bản ngữ, token/ID/dịch và MP3. Không chạm P1 bài 60.

## Bằng chứng
- preserve.py PASS, diff dist/gate với P0 = 0; validator PASS 52 đề xuất, 8 fixture lỗi bị từ chối.
- Chrome headless 390×844 8/8: đoạn khớp nguồn; 4 loại bài; nghe sai không lộ chữ, đúng mới hiện; điền đối chiếu, xếp mẫu đúng; 0 lỗi console/tràn ngang; FSRS QA nguyên, 2 ảnh. Không kiểm overlay như runtime đã tích hợp, không có dữ liệu học thật.
