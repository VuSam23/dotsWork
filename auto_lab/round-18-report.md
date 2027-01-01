# Vòng 18 — rà bài 36–43 (không tích hợp)

8 bài, 48 lượt thoại, 16 câu đọc, 32 nhóm bài cuối bài; 111–155 chữ Hán/bài, 16–29 ID HSK4/bài. 51 đề xuất: 25 trường hiện có (12 nhiễu đọc, 8 sắp câu, 5 dịch VI), 24 overlay, 2 hold audio. Tổng 235 đề xuất, 40/74 bài đợt 4–77. Tất cả native_reviewed:false.

## Ưu tiên gộp từng mục sau duyệt
- Bài 37 Q2: bỏ nhiễu 'mang về nhà/tặng/vứt', thay bằng thao tác xếp dụng cụ sai vị trí theo bài; độ dài 7/3/4/5/4 → 7/7/7/8/7. Bài 40 Q2: phân biệt 做完 và 答对, 11/6/11/9/8 → 6/6/6/6/6; Q1 cùng vật liệu học tập. Bài 41 Q1: 9/8/7/4/6 → 4/4/4/4/4, cùng loại việc bàn giao.
- Bài 36 Q1/Q2, 39 Q1/Q2, 41 Q2, 42 Q2, 43 Q2: thay lựa chọn quá dễ bằng sai khác về trình tự, điều kiện, thời gian, thái độ hoặc dữ kiện trong đoạn. Không biến tình huống sức khỏe/an toàn thành khuyến cáo thực tế; nội dung nhiễu là câu trả lời sai của bài đọc. Không tự đánh giá hiệu quả học.
- Cần duyệt **bài 38 Q2**: dòng 5 nói điểm danh, biết số người rồi báo tình hình (说明情况), khóa 报告人数 là diễn giải có thể hợp lý nhưng không trực tiếp nêu. Giữ khóa, đề nghị xác định lại mức suy luận. **Bài 39 Q1**: khóa 身体和生活更适合白班 đảo góc nhìn, cần bản ngữ rà cách nói (白班更适合…); giữ nguyên hai ngôn ngữ của khóa trong patch.
- Dịch VI: `ctx_x_machine_layout_011_l06` 不容易弄丢 = ít làm thất lạc; `ctx_x_training_day_011_l01`, l03 工人 = công nhân; `ctx_x_doctor_visit_011_l02` 陪 = đi cùng; `ctx_x_clinic_help_011_l04` 院长 trong bệnh viện = giám đốc bệnh viện. Không đổi câu Trung/MP3. Khi gộp các dòng có liên kết UI khác, rà đồng bộ bản VI.
- 8 đề xuất sắp câu: tách đúng ngữ đoạn, giữ văn bản nguồn; bài 36/38 nhãn nhóm ngữ pháp rất rộng nhưng tập trung vào 由于/加上 và 千万不要; bài 41 来得及 và 在八点前 tách đúng chức năng.
- 24 overlay riêng: 8 nghe sát nghĩa/số/thời gian/điều kiện, 8 cloze có gợi nghĩa và ví dụ khác không tự chấm, 8 yêu cầu viết tình huống có cấu trúc bắt buộc. Không đưa overlay vào runtime trong thời gian đóng băng.

## Hold bản ngữ và audio
- `ctx_x_heat_break_011_l05`: 可以喝的水 → 饮用水, chỉ là ứng viên cách nói gọn hơn, phải đảm bảo từ mục tiêu và không đổi ý.
- `ctx_x_machine_layout_011_l02`: giảm lặp 需要的东西, cần giữ 获取 và xác nhận độ phù hợp cấp HSK. Không khẳng định câu gốc sai.
- Cả hai không áp dụng; chỉ nếu bản ngữ duyệt, giữ token/ID, dịch, tạo lại MP3. Không thay P1 audio bài 60.

## Bằng chứng
- preserve.py PASS; diff dist và 4 tệp gate so với P0 bằng 0; validator PASS 51 đề xuất, 8 fixture lỗi đều bị từ chối.
- Chromium 390×844 8/8 bài: đoạn khớp nguồn, 4 loại bài, nghe sai không lộ Trung, nghe đúng mới hiện, điền đối chiếu nguồn, xếp mẫu đúng, 0 lỗi console/tràn ngang, FSRS hồ sơ thử nguyên. 2 ảnh. Chỉ runtime nguồn; overlay chưa tích hợp, không xác nhận chất lượng audio bằng tai người, không đo điểm học thật.
