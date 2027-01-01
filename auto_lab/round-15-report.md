# Vòng 15 — kiểm định bài 12–19, dữ liệu ứng viên
**Phạm vi:** 8 bài, 50 lượt thoại, 16 câu đọc hiểu, 32 nhóm bài cuối bài. 115–146 chữ Hán mỗi bài; 18–33 ID HSK4 xuất hiện/bài. Đó là độ phủ trong ngữ cảnh, không đồng nghĩa người học phải nhớ ngay toàn bộ; 30+ ID trong một số bài cần chia lượt/ưu tiên đã có trong luồng hiện tại, không tự thiết kế thêm UI.

## Điểm đáng gộp trước sau khi được duyệt
1. **Bài 13 sân bay `ctx_airport_010`, Q1/Q2**: nơi xem thông tin nối chuyến, giờ lên máy bay. Nhiễu cũ Q2 dài 15 chữ trong khi hai lựa chọn còn lại 6 chữ; chỉnh 6/6/6 với phân biệt 登机 và 起飞. Không sửa audio hay khóa.
2. **Bài 15 thể thao `ctx_sports_010`, Q1/Q2 và l01 VI**: Q1 từ 5/8/10 sang 5/5/5, các lựa chọn đều là lời khuyên; Q2 14/10/15 sang 9/10/9. 操场 dịch “sân thể thao của trường”, tránh nhầm 体育场. Chỉ đề xuất đổi VI, giữ câu Trung và MP3.
3. **Bài 17 rạp hát Q2, bài 18 giao thông Q1, bài 14 học bổng Q2, bài 12 công sở Q2**: cân đối lựa chọn theo dữ kiện nguồn. Không đổi bất kỳ khóa đúng.
4. Tất cả 8 bài có câu điền mở từ đầu tiên ở dòng 1; ví dụ 目前/现在 ở vòng trước, lần này 此次/这次, 老家/家乡. App hiện chỉ đối chiếu từ gốc, không chấm sai ngữ pháp. Gợi ý nghĩa đích và ghi rõ khôi phục mẫu.
5. Bài sắp câu hiện 2–3 cụm, đề xuất 5–7 cụm và chỉ dẫn trật tự theo mẫu. Bài 13 prompt liệt kê 各、各位、各种、任何、此 dù câu chỉ dùng 各位: cần hướng dẫn rõ.
6. 8 bộ nghe sát nghĩa (giữ đúng MP3 hiện có) + 8 đề viết cụ thể dùng ngữ pháp bài, rubric tự soát. Không tự chấm; các overlay này chưa được app nạp.

## Cần giữ nguyên chờ bản ngữ
- `ctx_cooking_010_l06`: 共同吃了一顿晚餐 hơi trang trọng; 一起 thường tự nhiên hơn. Nhưng từ mục tiêu 共同 cần bảo toàn. Không tự thay.
- `ctx_traffic_010_l01`: 公路修理 hiểu được; 道路维修/施工 có thể hợp thông báo hơn. Đổi có thể làm mất từ mục tiêu 修理. Không tự đổi.
- `ctx_childhood_010_l05`: 今年假日 có thể không tự nhiên bằng 今年假期; phải rà cả bài sắp câu, ID, nghĩa và MP3 nếu sửa. Không tự đổi.
- Bài sân bay l01 sắp hạ cánh rồi thông báo nối chuyến/lên máy bay: cần giải thích hai chuyến nối tiếp, không đủ bằng chứng để đổi câu. Bài học bổng 学院 có thể là khoa/viện, chưa quyết định cách gọi. Bài rạp hát 著名歌手 có thể là số ít/nhóm; không kết luận sai số.

**Bàn giao:** 44 đề xuất, không phải 44 lỗi: 17 trường dữ liệu hiện có (8 câu đọc, 8 sắp câu, 1 dịch VI), 24 overlay độc lập (nghe/điền/viết), 3 hold audio. Mọi đề xuất native_reviewed:false; không gộp tự động. 16/74 bài 4–77 đã rà (85 đề xuất trong 2 vòng). Không sửa dist, catalog, FSRS, audio, P1 bài 60, hoặc main.

## Bằng chứng
- preserve.py PASS; 2.000 ID, 77 gói, 506 clip map và 3 khóa cũ nguyên.
- Validator PASS cả lô 14 và 15; 7 fixture sai bị từ chối (pack, khóa nghe, native_reviewed, thứ tự, trường gốc, nguồn VI, yêu cầu regen).
- Chromium Headless thực 390×844: 8/8 bài có 4 loại bài; passage khớp source, chọn nghe sai không mở chữ/đúng mới mở, đối chiếu câu điền, xếp câu gốc đúng, 0 lỗi console, 0 tràn ngang; FSRS hồ sơ QA byte nguyên. Hai ảnh nguồn. Chưa nghe bằng tai, không đo hiệu quả học thật. Không chạy full regression vì runtime không đổi.
