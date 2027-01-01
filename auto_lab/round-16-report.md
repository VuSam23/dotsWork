# Vòng 16 — rà bài 20–27, đề xuất dữ liệu độc lập

**Phạm vi:** 8 bài, 48 lượt thoại, 16 câu đọc hiểu, 32 nhóm bài cuối bài; 126–143 chữ Hán/bài, 24–35 ID HSK4 xuất hiện/bài. Đây là độ phủ, không phải số từ đã thuộc. 24/74 bài trong đợt 4–77 đã rà; 136 đề xuất tích lũy (không phải 136 lỗi).

## Ưu tiên đáng xem trước khi gộp theo đợt
- **Bài 22 `ctx_officeit_010` Q1/Q2:** khóa đúng trước đây nổi bật rất ngắn; cân bằng độ dài [9,5,14]→[4,5,5] và [16,14,8]→[8,7,8]. Giữ khóa gốc. Nhiễu cùng tình huống máy in/gửi tài liệu, không lệch chủ đề.
- **Bài 23 `ctx_vacation_010` Q2:** lý do nhận phòng sớm, [15,5,13]→[5,5,5]. **Bài 27 `ctx_sale_010` Q2:** cách thanh toán khi không tiền lẻ, [17,11,6]→[6,6,6]; Q1 phân biệt 部分 với 全部 bằng các lựa chọn đồng độ dài.
- Bài 21 Q2, 24 Q1/Q2, 25 Q1/Q2, 26 Q2: điều chỉnh nhiễu gần nghĩa, giữ nguyên mọi đáp án đúng. Tổng 11 câu đọc chỉnh đề xuất. Đây chỉ là cân bằng dấu hiệu độ dài/dữ kiện, không phải điểm học viên.
- **5 bản dịch VI đề xuất:** `ctx_library_010_l05` 基本上 bổ nghĩa khả năng tự hoàn thành chứ không phải “bài văn cơ bản”; `ctx_coldweather_010_l05` 注意身体 = giữ gìn sức khỏe (nếu gộp, đồng bộ nghĩa Việt câu reorder cùng mẫu); `ctx_officeit_010_l01` 复印 là photocopy/sao chụp, khác 打印; `ctx_friend_010_l03` 诚实地 = thành thật (phân biệt 真诚); `ctx_family_010_l01` 一对母女 là hai mẹ con gồm mẹ và con gái. Không đổi chữ Hán hay MP3.
- 8 bài reorder tăng 2–3 cụm thành 5–7 cụm, ghi chỉ dẫn thứ tự. Bài 25 câu 既兴奋又高兴 cũng có thể đổi hai tính chất; yêu cầu thứ tự mẫu, không chấm câu khác sai tiếng Trung. Bài 21/27 nhãn liệt kê nhiều mục nhưng bài sắp câu chỉ thực hành 尤其/仅.
- 24 overlay: 8 nghe sát dữ kiện (mỗi bộ 2 nhiễu), 8 điền khôi phục từ đích có gợi ý, 8 viết theo tình huống + ngữ pháp. Chỉ đề xuất sau đóng băng; không tự tải vào runtime. Ví dụ điền khác là vật liệu đối chiếu, không phải khóa được duyệt.

## Giữ nguồn, cần bản ngữ/MP3
- `ctx_vacation_010_l02`: 有美丽的江 có thể làm rõ bằng 有一条美丽的江. `l06`: 想更加保护地球 có thể cân nhắc 更加重视保护地球. Không khẳng định câu gốc sai.
- `ctx_sale_010_l01`: 庆祝年底 hơi gượng; phải xác minh ý sự kiện trước khi viết lại, tránh mất từ mục tiêu 庆祝/低价. Câu thay trong JSON chỉ là ví dụ điều kiện nếu thực sự chào năm mới, **không gộp** như dữ kiện đã xác nhận. 迎接年底 trong ví dụ điền cũng chưa được xác minh.
- Câu có MP3 không thay khi chưa có bản ngữ/giáo viên, kiểm token/ID/dịch và MP3 mới. P1 bài 60 giữ nguyên.

**Bàn giao:** 51 đề xuất: 24 trường dữ liệu hiện có (11 đọc, 8 reorder, 5 VI), 24 overlay, 3 hold audio. Tất cả native_reviewed:false. Không thay runtime, catalog, FSRS, audio, main hay deploy.

## Bằng chứng
- preserve.py PASS, các ID/gói/MP3 map và khóa cũ giữ nguyên; diff với P0 không có dist/gate.
- Validator PASS 51 đề xuất; 8 fixture sai bị từ chối, gồm khóa đọc bị đổi, sai source VI, cờ regen sai. Hai ngôn ngữ của mọi đáp án đúng giữ nguyên.
- Chrome Headless 390×844: 8/8 passage khớp source, 4 loại bài xuất hiện, nghe sai không mở chữ/đúng mới hiện, cloze chỉ đối chiếu, xếp câu nguồn đúng; 0 lỗi console/tràn ngang. Hai ảnh. FSRS hồ sơ QA nguyên; không nghe tai thật, không đo hiệu quả học. Không chạy full regression vì runtime không đổi.
