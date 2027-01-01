# Hanzi Lab v1.0 — Learning Effectiveness
Mục tiêu: cải thiện luyện chủ động HSK4, không phải cam kết điểm thi. Các mục mới do AI biên soạn từng mục; auto_checked là kiểm tra cấu trúc/liên kết, không phải xác nhận ngôn ngữ. Native review: 0. Dữ liệu learner không nằm trong source; schema hồ sơ 0.6.0 và localStorage key giữ nguyên, FSRS-7/ts-fsrs 6.0.1 không đổi.

## Tái tạo/kiểm thử
Từ thư mục gốc: `python v10/merge_validate.py`, `python v10/pack.py`, `python stamp.py`, `node v10/test-learning.cjs`, `node test.cjs`.
Các snapshot authored tier2_batch1–4, pilot_tier2, qa_batch1/qa_batch34, contexts và grammar_units có sẵn. merge_validate xác minh SHA chuẩn hóa của danh mục nguyên bản, 2.000 ID, 1.000 HSK4, liên kết chữ, 2 cụm/mục, pair refs, coverage/token, câu hỏi và cờ. pack giữ vocab_master nguồn nguyên bản, tạo v10_vocab_master / v10_hanzi_base đã bổ sung, cập nhật catalog runtime. Raw hanzi_base thêm confusing_lookalikes, không đổi trường gốc. Dữ liệu HSK1–3 giữ tra cứu nền.
- 16 mục pilot được chuẩn hóa; 984 mục còn lại biên soạn theo lô. Kiểm định chéo phân tầng 167 mục gồm mục có cờ trong 4 lô, các bản chỉnh trong QA patch. Không đồng nghĩa 1.000 mục được bản ngữ duyệt.
- Thẻ có cảnh báo ngay trên mặt trước; mặt sau đầy đủ. Sửa 降低, 指; giữ ví dụ thay thế đúng cách đọc 为 wéi từ v0.5. Câu nguồn vẫn lưu. Cụm từ, phân biệt nghĩa, đa âm, bẫy Hán-Việt được ghi khi có căn cứ.
- 10 phó từ chia 4 nhóm 2–3 điểm, 10 câu thực hành. ID gốc vẫn 94 để bảo toàn lịch.
- Phiên 8/6/6/5 phút có đồng hồ, chuyển chặng chủ động, không ép hoàn thành trần. Chưa có lượt FSRS đến hạn thì chuyển chặng. Timer trong phiên không phải nhật ký học tập; bài tự luyện không ghi lượt. Bài viết/nói tự đối chiếu, chưa chấm tự động hoặc thu âm bản ngữ.
- 33 gói có 2 câu hỏi tiếng Trung/gói; 21 gói mới; 12 bodies cũ giữ nguyên, cải thiện phương án nhiễu; câu hỏi đều đã được AI đối chiếu với đoạn. Không có đề thi chính thức sao chép; đây là bài luyện tự biên soạn.
- Các adapter v0.9 giữ snapshot 12 pack và khả năng tương thích đích chưa xác minh; không mở rộng tích hợp ngoài phạm vi.
- `needs_review.json` tiếp tục các cờ cũ, thêm tier2; cờ biến điệu theo ngữ cảnh không đồng nghĩa lỗi. `resolved_v09.json` lưu cờ nguồn đã xử lý, không xóa nguồn gốc. `summary.json` báo cáo số liệu. Không bịa tần suất hay chỉ số nhận thức. Chưa có thử nghiệm người học thật hoặc giáo viên duyệt.
