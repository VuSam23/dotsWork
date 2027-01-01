# Vòng 14 — Rà bài 4–11, đề xuất dữ liệu riêng
Nguồn: v1.4 f54ffef, auto từ P0 riêng 7e118c1. Main v1.4.1 giữ nguyên. Chỉ đánh giá AI + kiểm cấu trúc/source, không phải thử nghiệm người học hay bản ngữ.

**Đã rà:** 8 bài (64 lượt thoại, 16 câu đọc hiểu, 32 nhóm bài tập cuối bài). Đoạn đọc 134–150 chữ Hán; 19–27 ID HSK4/bài. Tất cả 4 loại bài xuất hiện trên Chrome Headless thật 390×844; 8/8 nghe chọn sai vẫn không lộ chữ, chọn đúng mở câu mẫu, phản hồi điền từ đối chiếu đúng câu nguồn, không tràn ngang/lỗi console, FSRS hồ sơ QA không đổi. Không nghe tai thật.

## Phát hiện học viên
- Câu nghe chọn 3 dịch nghĩa từ 3 dòng ngẫu nhiên không phải lúc nào cũng có nhiễu gần nghĩa: có thể đoán bằng đại ý. Đề xuất 8 câu giữ nguyên MP3, mỗi câu 2 nhiễu Việt sát dữ kiện (tiền điện nước, lý do đổi giày, khả năng, điều kiện, muối/ớt, công viên, giá/chất lượng, rạp phim).
- 8/8 câu điền chọn từ nhiều chữ đầu tiên ở dòng 1. Câu thiếu từ thường có cách điền khác hợp tiếng Trung (目前/现在, 计划/打算); hiện app đã chỉ đối chiếu câu nguồn, không nói sai ngữ pháp. Đề xuất chỉ dẫn có nghĩa mục tiêu, không mở rộng khóa tự động.
- 7/8 bài sắp câu chỉ có 2 cụm có chữ Hán; tăng lên 5–7 cụm khi hợp lý, giữ mẫu gốc. Bài 8 có hai thứ tự tính chất đúng về ngữ pháp; ảnh QA xác nhận “Đối chiếu với mẫu” khi xếp 这道菜既好吃又新鲜. Ràng buộc yêu cầu khôi phục mẫu là cách ít rủi ro hơn chấm cứng.
- 8 đề viết đang chung chung; đề xuất ngữ cảnh rõ và ngữ pháp mục tiêu, rubric tự kiểm tra. Không thêm chấm điểm AI/FSRS.
- 6 câu đọc cần cải thiện: bài 4 Q2, 5 Q2, 7 Q1/Q2, 10 Q1 (减轻压力), 11 Q1. Không thay khóa đúng. Bài 7 Q1 độ dài Hanzi từ [12,20,13] thành [21,20,21]; bài 5 Q2 từ [12,8,11] thành [9,8,9]. Đây là dấu hiệu đoán theo độ dài, không phải điểm người học.

## Danh sách bàn giao
- **14 sửa trường dữ liệu hiện có** (8 rewrite + 6 câu đọc) nên review trước: ưu tiên 7 Q1, 5 Q2, bài 8 chỉ dẫn reorder. JSON ghi nguyên gốc, đề xuất, chỉ số khóa và cờ mirror reading nếu áp dụng câu đầu. Không tự áp dụng.
- **24 overlay độc lập** (8 nghe, 8 điền, 8 viết) cần Codex quyết định cách tích hợp sau thời gian đóng băng; không tự tải vào runtime, không trộn UI/CSS.
- **3 ngữ liệu giữ lại, cần bản ngữ + tạo MP3 nếu quyết sửa:** ctx_online_008_l02 (商品的号码/订单号), ctx_online_008_l05 (大小 thiếu đối tượng so sánh), ctx_environment_008_l06 (重视环境/重视环境保护). Không đưa vào regen queue hiện tại, không tự thay câu gốc; P1 bài 60 giữ nguyên. Đề xuất không khẳng định câu gốc sai.
- Tổng **41 đề xuất**, không phải 41 lỗi. Toàn bộ native_reviewed:false; bản ngữ rà trước khi gộp ngữ liệu mới. Không deploy.

## Kiểm thử
- preserve.py PASS (2.000 từ, 94/97 ngữ pháp, 77 packs, 506 clip map cũ nguyên).
- validate_content_proposals.py PASS: 41 record đối chiếu pack/ID, trường gốc, khóa đáp án song ngữ, thứ tự mẫu, 3 hold audio; 5 fixture biến đổi sai bị từ chối.
- headless_course_audit.py PASS 8 bài ở 390×844; 2 ảnh trong evidence loop-14. Bài 8 ảnh phản hồi “Đối chiếu với mẫu”; bài 7 ảnh phản hồi từ nguồn.
- git diff giữa P0 và vòng này: chỉ auto_lab/ + nối thêm needs_native_review.md. Không full regression mới vì runtime không đổi.
