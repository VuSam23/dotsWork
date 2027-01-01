# Hanzi Lab v1.1 — mở rộng kho ngữ cảnh HSK4 (không phải v1.2)

- 33 gói cũ giữ nguyên nội dung, ID, thứ tự. Thêm 44 bài ngắn (6 lượt mỗi bài), 264 lượt câu, 88 câu đọc hiểu tiếng Trung, mỗi câu 1 đáp án đúng và 4 đáp án nhiễu; thêm bài viết lại và nói theo schema cũ.
- Tổng 77 gói đầy đủ (không tính gói mẫu cũ ctx_qc_001), 486 lượt, 154 câu hỏi. Từ HSK4 có ID xuất hiện trong thân bài: 567 → 1.000/1.000. 433 ID bổ sung được đối chiếu trong CSV, bao gồm các mục từ đồng hình khác cách đọc/nghĩa, và các thành tố ngữ pháp có ID như 感、性、者、之. Không tính tiêu đề, câu hỏi, câu mẫu hay chuỗi con tùy ý.
- Độ phủ token HSK1–4 toàn kho: 98,22%; mỗi gói mới ≥95,05%; trọng số riêng gói mới khoảng 97,9%. Pinyin theo nguồn có sẵn; các từ ngoài danh mục được ghi rõ và không tính phủ; các thành tố ngữ pháp được tách khi mang chức năng trong câu.
- Ngữ liệu do AI tự biên soạn, không nhập dữ liệu ngoài, chưa có người bản ngữ duyệt. Mức phủ ID không chứng minh người học nhớ 100% hay đạt HSK4.
- Giữ nguyên app.js, scheduler.js, vendor-fsrs-6.0.1.js, 2.000 ID từ, 94 ID ngữ pháp, dữ liệu profile cũ và 2 adapter chưa kiểm chứng. Không tạo log thực tế; test dùng profile ẩn danh trong bộ nhớ. Không đặt native_reviewed=true.
- new_contexts.json: 44 gói mới; audit.json: chứng cứ độ phủ từng gói; missing_before.json: chính xác danh sách thiếu trước khi làm; 433_HSK4_ID_context_map.csv: vị trí xuất hiện đầu tiên của từng ID, câu nguồn và bản dịch; packs-*.txt: nguồn biên soạn.

Tái tạo từ checkout v1.1:
    python v11/pack.py
    python context-expansion/build.py
    python context-expansion/pack.py
    python stamp.py
    node context-expansion/test.cjs

Các bài nói là mẫu kể lại nội dung bài đọc, không thêm hệ thống HSKK/chấm phát âm. Chưa đánh giá âm thanh bản ngữ hoặc kết quả ghi nhớ thật.
