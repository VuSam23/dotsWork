# Hanzi Lab v1.1 — Bản vá kiểm định 30 ngày

Phạm vi: 5 hạng mục đã yêu cầu, giữ 2.000 ID từ, 94 ID ngữ pháp HSK4 và toàn bộ dữ liệu gốc. Không sửa ts-fsrs 6.0.1 / FSRS-7, không thay khóa hồ sơ FSRS và schema 0.6.0. Không tạo review log giả trong hồ sơ người học. Các test sử dụng hồ sơ ẩn danh trong VM/bộ nhớ giả lập, không phải đo học thật.

## Kết quả
- PASS luồng 25 phút: sau lật thẻ, nút truy hồi Nghe -> tự đánh giá -> Dịch -> tự đánh giá -> tự chuyển mục mới. 30 ngày ảo với 60 ID mới riêng biệt (50 từ / 10 ngữ pháp), mỗi lượt chỉ ghi sau tự đánh giá. 30 ngày chỉ lật/bỏ qua: 60 ID khác nhau, 0 review log. Ghi thời gian vượt chặng; kiểm thử 27:10 gồm vượt 2:10, không tính một phút tạm dừng.
- PASS lưu nháp 33 gói qua lượt, bước, đổi chủ đề và khôi phục từ bộ nhớ riêng.
- PASS 22 tuyến TTS theo ID/cụm, 32 nhãn thanh gốc/đọc theo nguồn tách biệt; kiểm thử dữ liệu và HTML. Chưa đo âm thực của TTS từng thiết bị. Không duyệt bản ngữ.
- PASS 12 bản dịch Việt, 1 bản dịch Anh 降低, ghi chú 费用 giữ hai nguồn không tự chốt. Nguồn v1.0 vẫn được lưu trong overlay. 10 context đã hiệu chỉnh, 33 gói / 222 lượt / 66 câu hỏi. HSK4 duy nhất 567 thay vì 568 vì 天气 thay 气候 (đúng nghĩa thời tiết), độ phủ 98,69%, thấp nhất 96,43%.
- PASS 15 nhóm nhỏ và 38 trọng điểm ở ba bài mẹ; mỗi điểm có nghe/dịch riêng. Tách 从不 với 从 + mốc; quiz mẹ luân chuyển sau đánh giá thật, trạng thái micro lưu riêng, không thêm log FSRS khi luyện micro độc lập. Sửa 来得及/来不及 (+ V).
- PASS 46 probe: 27 khớp, 7 phương án tương đương, 9 lỗi có phản hồi cụ thể, 3 trường hợp cần đối chiếu ngữ cảnh. Không chấm sai câu tự do chưa có trong danh sách; đây là rubric AI biên soạn hữu hạn, không phải bộ chấm mọi câu Trung.
- PASS hồi quy: schema, 2.000 ID, chữ Hán/token, 17 bài quy tắc biến điệu, import/export, lịch cũ, cap, leech, quota. Test v1.0 gốc chạy trên snapshot v1.0; test v1.1 thay tiêu chí quiz cố định 从来 bằng luân chuyển trọng điểm. Không thay engine hoặc vendor.

## Dữ liệu tiến độ
- Hồ sơ cũ vẫn ở localStorage hanzi-lab:study, JSON schema 0.6.0. Đọc, nhập, xuất và giữ lịch đúng như cũ.
- Trạng thái đã xem và nháp là localStorage hanzi-lab:session-v11, không chứa điểm nhớ hay log. Tồn tại trên trình duyệt này; không nằm trong JSON FSRS cũ.
- Tiến độ micro là localStorage hanzi-lab:micro-grammar:v1 và có nút xuất/nhập riêng. Thời gian phiên là số liệu đồng hồ của phiên đang dùng, không giả lập vào profile.

## Tái tạo dữ liệu / test
Mã runtime trong dist đã tích hợp. Tại gốc chạy:
    python v11/build_contexts.py
    python v11/build_drills.py
    python v11/pack.py
    python stamp.py
    node v11/test-browser-boot.cjs
    node v11/test-vocab-runtime.cjs
    node v11/test-grammar.cjs
    node v11/test-session-drills.cjs
    node test.cjs
    node v09/test-fsrs-web.cjs "$(pwd)/dist"

Các patch_*.py/wire_vocab.py là recipe công việc trên mã v1.0 ban đầu, không chạy lại trực tiếp lên mã v1.1 đã tích hợp. test-results.txt ghi gate thực tế và session_test_results.json ghi kết quả 30 ngày mô phỏng; không chứa hồ sơ thật. audit_probes_source.json chứa prompt từ báo cáo kiểm định, không phải lịch ôn.
