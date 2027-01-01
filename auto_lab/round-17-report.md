# Vòng 17 — bài 28–35, kiểm định nội dung, không áp dụng

8 bài, 48 lượt thoại, 16 câu đọc, 32 nhóm bài cuối bài. Đoạn 124–145 chữ, 17–34 ID HSK4/bài. 48 đề xuất (21 trường hiện có, 24 overlay, 3 hold audio), toàn bộ native_reviewed:false. Tích lũy 184 đề xuất, 32/74 bài của đợt 4–77.

## Đáng ưu tiên
- P1 bài 34 `ctx_x_factory_orders_011` Q1: đáp án hiện là 订单数量增加了, trong khi bài chỉ xác nhận nhận nhiều đơn và **số lượng hàng** tăng gấp đôi; không xác nhận số đơn tăng. Để nguyên khóa; yêu cầu Codex/giáo viên kiểm tra và đề xuất khóa tương ứng đúng dữ kiện khi được duyệt. Không tự chỉnh catalog. Đây là lỗi độ chặt bằng chứng, không khẳng định đáp án chắc chắn sai.
- Bài 34 l01: 多了一倍 = tổng lượng hàng bằng hai lần tháng trước. Bài 35 l03: 粗/细 ở đây là độ dày/chiều ngang, không phải thô ráp; xác minh chiều đo trước khi dùng. Hai bản dịch VI đề xuất; không đổi Trung hoặc MP3.
- 11 bộ nhiễu đọc: ngân hàng Q1 cân 13/10/8 → 13/12/13; mục tiêu nghề Q2 loại tín hiệu 只要; thị trường Q1 cân 7/11/11 → 7/7/7, Q2 9/8/12 → 8/8/8; sinh nhật Q1 cùng lịch trình, Q2 cả ba món; ga Q2 cùng cách liên hệ; xưởng Q2 gần quy trình và độ dài; kiểm tra số liệu Q2 gần công việc QC. Giữ nguyên đáp án đúng song ngữ.
- 8 bài xếp câu theo mẫu, tăng số cụm khi hợp lý; bài 33 mẫu 5 chữ 我自己修不了 phục vụ bổ ngữ khả năng, không kéo dài câu nguồn. Chỉ yêu cầu khôi phục thứ tự nguồn, không khẳng định mọi cách nói khác sai.
- 24 overlay (8 nghe sát dữ kiện: ví dụ 上午/晚上, 厚/薄; 8 điền có gợi nghĩa, không tự chấm khác mẫu; 8 viết tình huống HSK4). Chờ tích hợp sau đóng băng, không sửa runtime.

## Cần bản ngữ/kiểm tra audio, giữ nguồn
- `ctx_goals_010_l04` 有失败 → ứng viên 经历失败.
- `ctx_market_010_l06` 产生很大的作用: cân nhắc 产生影响 hoặc dùng 发挥作用 nếu cần giữ từ đích 作用. Không gộp nếu mất ID.
- `ctx_repair_010_l05` 价钱和费用: làm rõ giá linh kiện, tiền sửa chỉ khi xác nhận ý định; đề xuất điều kiện, không gộp tự động.
- Kiểm bài 34 Q1, chiều đo bài 35 và cách dùng 动车 ở bài 32; không tự đổi nhãn audio. Không tác động P1 bài 60.

## Bằng chứng
- preserve.py PASS; diff dist và 4 tệp gate so với P0 = 0.
- Validator PASS; 8 fixture lỗi bị từ chối.
- Chrome headless 390×844 8/8: đoạn khớp nguồn, 4 dạng bài, nghe sai không lộ chữ, nghe đúng hiển thị, điền đối chiếu, xếp đúng mẫu, 0 lỗi console/tràn ngang; FSRS QA không đổi. 2 ảnh. Kiểm runtime nguồn, không phải đã tích hợp overlay; không nghe bằng tai người, không đo hiệu quả học thật.
