# Vòng 20 — rà bài 52–59 (không tích hợp)

8 bài, 48 lượt thoại, 16 câu đọc, 32 nhóm bài; 114–144 chữ Hán/bài; 13–21 ID HSK4/bài. 55 đề xuất: 28 trường hiện có (14 đọc, 8 reorder, 6 VI), 24 overlay, 3 hold audio. Tích lũy 342 đề xuất/56 trong 74 bài cần rà. Tất cả native_reviewed:false.

## Đáng xem trước
- Bài 58 `ctx_x_dating_evening_011_l06` 分开时 cuối buổi hẹn = lúc tạm biệt nhau/ra về, không phải chia tay tình cảm. VI hiện “khi sắp chia tay” dễ hiểu sai. Câu nguồn giữ nguyên.
- Bài 52 Q1: nhiễu cũ không trả lời cùng câu hỏi cách chọn hoạt động; sửa thành các cách chọn nội dung khác. Q2 9/9/10/5/9 → 6/6/6/5/6; bài 53 Q2 mọi phương án 6 chữ, phân biệt thời lượng và khả năng thật. Bài 56 Q2 tất cả 12 chữ, xoá dấu hiệu khóa dài và đưa các diễn biến cạnh tranh. Bài 58 Q1 2/5/6/8/5 → 2/3/2/2/3, các phương án đều là quà có thể mua.
- Bài 53 Q1, 54 Q1/Q2, 55 Q1/Q2, 57 Q1, 58 Q2, 59 Q1/Q2: các nhiễu gần nghĩa, sai dữ kiện, mục tiêu học, diễn biến hoặc thời điểm. Giữ nguyên khóa song ngữ.
- **Bài 57 Q2:** l05 chỉ ghi dặn yên lặng, không huýt sáo/la lớn; 不打扰动物 là suy luận hợp lý, không phải lý do được nói thẳng. Đề nghị làm rõ loại câu hỏi suy luận; không đổi khóa trong patch.
- 6 bản VI: `ctx_x_language_club_011_l05` 表现 = thể hiện; `ctx_x_football_fans_011_l01` 球迷 ngữ cảnh bóng đá và l06 看比赛 = xem trận đấu; bài 58 l06; `ctx_x_family_homecoming_011_l01` 小城 = thành phố nhỏ, 兄弟 = anh em trai và l03 小吃 = đồ ăn vặt. Không sửa tiếng Trung/MP3.
- 8 reorder nhấn ranh giới cấu trúc; bài 54 giữ 可惜是可惜 liền cụm tránh hai token 可惜 giống nhau bị phân biệt máy móc; bài 57 câu cảm thán ngắn không kéo dài; bài 58 既美又浪漫 đảo hai tính từ có thể hợp ngữ pháp, chỉ yêu cầu thứ tự mẫu.
- 24 overlay: nghe phân biệt trước/sau, số phút, bên ghi bàn, kết quả; điền nhớ từ mục tiêu; viết một tình huống khác dùng ngữ pháp. Không nạp overlay lên app, không tuyên bố hiệu quả học.

## Hold bản ngữ và MP3
- `ctx_x_table_tennis_011_l05`: cân nhắc 竟然 đặt trước 打得.
- `ctx_x_zoo_family_011_l05`: 拍图片 → 拍照片, nguy cơ mất từ đích 图片, không gộp khi chưa bảo toàn ID.
- `ctx_x_dating_evening_011_l02`: 售货的人 → 售货员, xem lại mức độ HSK và từ đích.
- Không khẳng định nguồn sai. Nếu áp dụng, duyệt nghĩa/ID/token/dịch và MP3 mới. Không chạm P1 audio bài 60.

## Bằng chứng kiểm thử
- preserve.py PASS, diff dist/gate so với P0 = 0; validator PASS 55 đề xuất, 8 fixture sai bị từ chối.
- Chrome headless 390×844 8/8, passage khớp, 4 dạng bài, nghe sai không lộ chữ/đúng mới lộ, cloze đối chiếu, reorder nguồn đúng, 0 lỗi console/tràn ngang, FSRS thử nguyên; 2 ảnh. Runtime nguồn chưa tích hợp patch, không nghe tai người, không đo kết quả học thật.
