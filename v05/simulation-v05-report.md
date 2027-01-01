# Mô phỏng lịch Hanzi Lab v0.5 — 365 ngày

**Đây là mô phỏng kỹ thuật, không phải kết quả học tập thực tế.** Dữ liệu đúng/sai được tạo giả lập có seed. Mở một mục không đồng nghĩa nhớ được hoặc đạt HSK4.

## Điều kiện thử

- 365 ngày bắt đầu từ 01/01/2027 (UTC), 2 kỹ năng nghe/dịch cho mỗi mục, 35 lượt học/ôn gộp mỗi ngày.
- Dùng thuật toán v0.4 thực: lịch 1–3–7–14–30–60–120 ngày, sai reset streak, leech 4 lần liên tiếp hoặc 3/6 gần nhất.
- Trước mỗi ngày học giả định người học tự khôi phục tới 3 kỹ năng đang tạm dừng; không khôi phục trong 5 ngày nghỉ. Việc khôi phục và hoàn thành toàn bộ số lượt theo lịch là giả định tuân thủ khá lý tưởng.
- Kịch bản ngẫu nhiên đúng 95%, 85%, và nghe 95%/dịch 65% được chạy 5 seed (42, 101, 1729, 2027, 2026); kịch bản 100% và luân phiên là xác định. Đúng/sai độc lập với độ trễ và nội dung bài, không dự đoán năng lực cá nhân.
- So sánh 1.000 mục HSK4 từ vựng và 904 mục có thẻ v0.4. Mô phỏng v0.5 gồm đúng 1.000 từ + 94 mục ngữ pháp HSK4, 3 mục ngữ pháp HSK3 cũ không được tự đưa vào hàng đợi.
- Hai lần thử một mục không phải hai từ khác nhau. Mục đã giới thiệu = có ít nhất một lần trả lời ở một kỹ năng. Không tính việc đọc thẻ hoặc ôn ngoài lịch.
- Không tính người học chủ động ôn thêm HSK1–3; những mục này có thể làm tải thực tăng.

## 1. Baseline 1.000 từ vựng, chưa tính grammar

| Kịch bản | Cap mới | Số mục mở TB | Mở/ngày học TB | Ngày đạt cap35 TB | Đọng due cuối kỳ TB | Đọng due đỉnh (max) | Leech cuối kỳ TB | Khôi phục TB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nhớ 100% | 2 | 728 | 1,99 | 9 | 0 | 0 | 0 | 0 |
| Nhớ 100% | 5 | 863 | 2,36 | 261 | 19 | 41 | 0 | 0 |
| Nhớ 100% | 8 | 883 | 2,42 | 319 | 14 | 42 | 0 | 0 |
| 95% đúng | 2 | 645,2 | 1,77 | 98,4 | 0,8 | 10 | 0 | 11,4 |
| 95% đúng | 5 | 725,6 | 1,99 | 299 | 12,8 | 32 | 0 | 12 |
| 95% đúng | 8 | 742,8 | 2,04 | 343 | 18,4 | 50 | 0,2 | 11,8 |
| 85% đúng | 2 | 453,6 | 1,24 | 214,2 | 2,6 | 26 | 0,4 | 180 |
| 85% đúng | 5 | 472,8 | 1,3 | 344,6 | 5,2 | 28 | 0,2 | 188 |
| 85% đúng | 8 | 482,6 | 1,32 | 361,2 | 7 | 29 | 0,6 | 197,4 |
| 85%, nghỉ 5 ngày | 2 | 447 | 1,24 | 203,2 | 3,4 | 51 | 0,2 | 180,2 |
| 85%, nghỉ 5 ngày | 5 | 475,8 | 1,32 | 334,8 | 7,4 | 77 | 0,6 | 194,6 |
| 85%, nghỉ 5 ngày | 8 | 475,6 | 1,32 | 355 | 5,8 | 79 | 0,8 | 197,4 |
| Xen kẽ đúng/sai | 2 | 522 | 1,43 | 356 | 0 | 0 | 1012 | 1077 |
| Xen kẽ đúng/sai | 5 | 531 | 1,45 | 362 | 0 | 6 | 1029 | 1077 |
| Xen kẽ đúng/sai | 8 | 532 | 1,46 | 363 | 0 | 9 | 1032 | 1077 |
| Nghe 95%, dịch 65% | 2 | 269,6 | 0,74 | 289,8 | 7,4 | 24 | 3,6 | 799,8 |
| Nghe 95%, dịch 65% | 5 | 271,4 | 0,74 | 357,6 | 13,6 | 28 | 1,8 | 838,2 |
| Nghe 95%, dịch 65% | 8 | 273,8 | 0,75 | 362,8 | 13,2 | 36 | 2,8 | 843,2 |

Không một lần chạy nào mở hết cả 1.000 từ trong 365 ngày. Với 85% đúng và nghỉ 5 ngày, tăng cap2→5 thêm khoảng 29 mục, đổi lại ~132 ngày chạm trần; cap8 không tăng đáng kể tổng mở. Nếu đúng/sai luân phiên, phần lớn kỹ năng đang tạm dừng, nên backlog due bằng 0 không đồng nghĩa tình hình tốt.

## 2. Grammar không được bỏ đói

Hàng đợi cũ sắp từ mới theo tần suất; bài ngữ pháp không có SUBTLEX rank. Khi thêm ngữ pháp không rank vào hàng đợi cũ, trong kịch bản thử seed42 không bài ngữ pháp nào được tự giới thiệu. Đổi DUY NHẤT thứ tự unseen: ưu tiên mục thêm thủ công, sắp từ vựng theo tần suất rồi chèn 1 ngữ pháp sau 5 từ, theo thứ tự danh sách. Không sửa ưu tiên due, cap35, thời gian ôn hay chấm.

## 3. Mô phỏng v0.5 với 1.094 mục thật và thứ tự trộn mới

Dùng đúng 94 ID HSK4 từ /tmp/hanzi-v5/grammar.json tại lúc thử (giữ g_jishi_ye_01 đầu tiên và 93 mục mới theo thứ tự file); 1.000 từ HSK4. Thứ tự items mô phỏng khớp luồng app gốc: 16 từ công xưởng HSK4 trước, grammar HSK4 rồi phần từ vựng còn lại.
Kịch bản đúng 85% + nghỉ ngày 21–25, 5 seed.

| Cap mới | Tổng mở TB (min–max) | Từ vựng TB | Ngữ pháp TB | Mở/ngày học TB | Lượt TB/ngày học | Ngày chạm 35 TB | Due ngày trở lại TB | Đọng due sau ngày trở lại TB | Đọng đỉnh max | Đọng cuối TB | Leech cuối TB | Khôi phục TB |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 445,4 (436–456) | 371,6 | 73,8 | 1,24 | 32,02 | 202,2 | 51,8 | 17,6 | 48 | 0,6 | 0,2 | 179 |
| 5 | 474,4 (454–493) | 395,6 | 78,8 | 1,32 | 34,67 | 337,4 | 80,4 | 46,2 | 76 | 6,6 | 0,8 | 193 |
| 8 | 476,4 (459–486) | 397,2 | 79,2 | 1,32 | 34,91 | 355,2 | 82 | 47 | 77 | 3,6 | 0,2 | 189,8 |

Không seed nào mở hết 1.094 mục. Lịch 35 lượt/ngày không bảo đảm mục tiêu 6 tháng. Phương án grammar mix giúp thực sự có bài học ngữ pháp trong năm thay vì chờ qua toàn bộ từ vựng.

## 4. Đề xuất

- Giữ mặc định 2 mục mới/ngày để tránh tạo áp lực giả. Người học đặt cap5/8 nếu tự nguyện, nhưng cap chỉ là giới hạn trên và không bảo đảm học 5/8 mục mới mỗi ngày.
- Ưu tiên giảm dồn bài và đo dữ liệu học thật (tỉ lệ đúng theo kỹ năng, số ngày nghỉ, thời gian làm/lượt, mục khó) trước khi thay trần 35, tích hợp FSRS hoặc đặt mục tiêu 6 tháng.
- Giữ giới hạn khôi phục 3 kỹ năng/ngày; không coi due thấp là tốt khi nhiều leech đang bị tạm dừng. Điều cần đo là cả due và paused.
- Muốn 1.000 từ trong 6 tháng cần thực sự mở khoảng 5,5 từ/ngày, cộng ngữ pháp và 2 kỹ năng mỗi mục. Không có căn cứ để hứa điều này với trần hiện tại.

## 5. Tái lập

Chạy trong thư mục dữ liệu đã lưu:

```bash
node simulate-v05.cjs                   # 5-seed baseline và sensitivity
MIX=1 ACTUAL=1 APP_ORDER=1 node simulate-v05.cjs # 94 lesson IDs, exact app-order cohort
```

Mã mô phỏng sử dụng scheduler.js bản sao từ v0.4; variant scheduler-mix-sim.js chỉ thay thứ tự unseen. Báo cáo JSON chứa số liệu theo seed, phạm vi, giả định và ID grammar. Không chỉnh repo trực tiếp trong nhiệm vụ mô phỏng.
