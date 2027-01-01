# Bàn giao mốc 74/74 — Hanzi Lab auto, v1.4.1 giữ nguyên
Phạm vi 74 bài số 4–77, 10 lô JSON, toàn bộ đối chiếu ID/nguồn/schema đã PASS. Không phải kiểm định bản ngữ.

## Phân loại 441 đề xuất
- 199 ứng viên trường hiện có: 97 câu hỏi đọc (giữ khóa cũ), 74 sắp câu, 28 nghĩa Việt. **Codex nên chờ priority_fixes.md** chọn P0 trước; không gộp nguyên lô.
- 222 overlay chưa tích hợp (74 nghe, 74 điền, 74 viết): cần quyết định tích hợp riêng sau đợt học thật; không bắt buộc đổi UI.
- 20 đề xuất câu có audio đang hold: giữ nguồn, không gắn MP3 cũ vào câu mới. Nếu được duyệt sửa phải tạo lại audio, đồng bộ token và từ đích. P1 bài 60 do Codex/chủ dự án xử lý riêng.
- Nghiêm trọng cần rà trước: bài 34 Q1 lượng hàng vs số đơn; bài 60 l04 男演员 vs nhân vật chính; bài 50 左右 thiếu "khoảng"; bài 58 分开时 là lúc tạm biệt trong ngữ cảnh. Nhiễu lộ như 49 Q2, 69 Q1, 71 Q2, 77 Q2. Đây là ví dụ cho đợt lọc P0 kế tiếp, không tự sửa khóa.
- D-01 đã hoàn thành riêng: 1.000 ID/77 gói, 657 chỉ ở một gói, 96 nghĩa VI pending; dữ liệu phân nhóm ưu tiên là AI, không phải tần suất mới.

## Cổng và giới hạn
Tất cả 10 lô kiểm validator với catalog gốc; 74 ID bài duy nhất, 8 fixture sai của lô cuối bị từ chối; preserve PASS, runtime khóa không đổi so với baseline auto. Kiểm Chrome gốc ở lô cuối 2/2; các lô trước 8/8 theo log từng vòng. Chưa chấm nghe bằng tai người, chưa xác nhận bản ngữ, chưa thử trên người học thật. Không gộp nhánh main, không deploy, không chạm tiến độ học/FSRS.
