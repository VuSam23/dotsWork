# Vòng 22 — rà bài 60–67 theo hàng đợi mới

8 bài, 48 lượt thoại, 16 câu đọc, 32 nhóm bài; 118–152 chữ Hán/bài; 13–36 ID HSK4/bài. 44 đề xuất (20 trường hiện có: 10 nhiễu đọc, 8 reorder, 2 VI; 24 overlay). Không đề xuất sửa câu Hán/MP3. Tổng 64/74 bài đợt 4–77, 386 đề xuất. Tất cả native_reviewed:false.

## Ưu tiên lỗi ảnh hưởng học
- **P0 bài 60 `ctx_x_film_radio_011_l04`: 男演员 = nam diễn viên, không phải nhân vật chính.** Bản VI hiện làm sai nghĩa từ. Đề xuất sửa VI và nếu gộp, đồng bộ rewrite.answer_vi. Q2 khóa 人物对家人的感情, câu nguồn 男演员/他们; cần giáo viên xác nhận sự chuyển nghĩa diễn viên–nhân vật, không tự đổi khóa. P1 `ctx_x_film_radio_011_l03` thuộc chủ/Codex, không đưa vào đề xuất hay đổi MP3.
- Bài 63 l06 真巧 = thật trùng hợp/tình cờ, không chỉ may mắn; liên kết 正好 ở l04. Đề xuất VI. Q2 ghi “cảnh sát yêu cầu nói” nhưng l05 chỉ nói người kể mô tả ví, cảnh sát kiểm tra. Khóa về xác minh bằng đồ trong ví có cơ sở suy luận, cần duyệt mức khẳng định.
- Bài 62 Q2 lời khuyên và hành động đọc hợp đồng gộp thành một khóa (l03–04); không tự diễn giải thành hướng dẫn luật. Ghi chú cần rà mức suy luận; giữ khóa.
- Nhiễu quá lộ: bài 61 Q2 có tự cắt tóc/rời tiệm; bài 65 Q1 khóa 4 chữ vs 2 chữ còn lại, cân mọi vị trí 4 chữ, Q2 đều 6 chữ; bài 66 Q2 chỉ một lựa chọn dài/tình huống đúng, nhiễu mới tập trung thời hạn/thử nghiệm; bài 67 Q1/Q2 tăng cạnh tranh giữa lý do/thao tác kiểm tra thực tế. Tổng 10 bộ đọc, giữ nguyên đáp án đúng và câu hỏi.
- 8 reorder sửa ranh giới cú pháp, không đổi mẫu; 24 overlay nghe/điền/viết đề nghị kiểm dữ kiện cụ thể và phản xạ ngắn. Không tích hợp. Không thêm sửa văn phong câu Hán lặt vặt.

## Bằng chứng
- preserve.py PASS; diff dist/gate với P0 = 0.
- Validator 44 đề xuất PASS; 8 fixture sai bị từ chối; xác nhận dòng P1 audio bài 60 không xuất hiện trong payload đề xuất.
- Chromium 390×844 8/8: passage khớp nguồn, 4 kiểu bài, nghe sai không lộ chữ/đúng mới hiển thị, điền đối chiếu, xếp nguồn đúng; 0 lỗi console/tràn ngang; FSRS hồ sơ QA nguyên; 2 ảnh. Không nghe tai người, không xác nhận hiệu quả học, không test overlay như runtime đã gộp.
