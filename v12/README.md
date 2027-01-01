# Hanzi Lab v1.2 — bản vá gọn sau kiểm định 30 ngày

Phạm vi: đúng năm vấn đề đã được yêu cầu. Không viết lại UI/FSRS, không thêm tính năng ngoài yêu cầu, không đổi project ID hoặc origin, không chỉnh lịch/ID/tệp hồ sơ học. Mốc nguồn trước sửa: commit e45024200f77ae942022fedbd88d15bf4e626602 (v1.1, 77 gói).

## Kết quả
1. Xáo 88 câu đọc ở 44 gói mới bằng seed SHA256 cố định độc lập từng pack/câu. Giữ đáp án đúng và bản dịch cùng cặp, tất cả thứ tự option đổi, 12 vị trí key tình cờ trùng cũ; không còn chu kỳ 5 hoặc offset Q2 cố định. 33 gói cũ không đổi.
2. Nghe mù stage=0 không render cả panel đầu ra, thẻ details, toàn văn, câu hỏi hoặc key. Chỉ giữ nút phát TTS và hướng dẫn. Bước xem chữ/tách âm/nhại mở lại. Chặng 4 tự chuyển khỏi stage 0 nếu học viên kết thúc chặng nghe nhưng chưa mở chữ, vì vậy viết/nói không bị kẹt. Quay lại nghe mù ẩn panel ngay.
3. Drill và rewrite khi chỉnh nội dung: xóa ngay feedback/key trong DOM, không render lại textarea (giữ focus, caret, nháp). Chặn rỗng, khoảng trắng và toàn dấu câu; đổi lựa chọn cũng bỏ feedback cũ. Không thay đổi bộ rubric 46 probe và không tự chấm câu ngoài danh sách. Sửa ranh giới 三十件, 一句, 另一方面; đồng bộ rewrite salary khi câu nguồn sửa.
4. Hai ngày sau / ngày hôm sau, Q2 thuê nhà giảm tiền thuê, so sánh hai ca phù hợp, các phương án nhiễu được nêu ở 7 gói; giữ 1.000 HSK4 ID trong thân bài, giữ 77 gói/486 lượt/154 câu. Coverage token 98,22%, thấp nhất 95,05%. Những mẫu nói bị ảnh hưởng bởi câu nguồn được đồng bộ; không viết lại toàn bộ 44 bài nói.
5. 7 nhóm mẹ p392_02/03/04/05/06/07/09 → 14 nhóm nhỏ mới, 35 trọng điểm nghe/dịch riêng (70 câu bài tập). Tổng 10 nhóm mẹ / 29 nhóm nhỏ / 73 trọng điểm. Các 15 nhóm + 38 trọng điểm v1.1 và mọi khóa progress cũ giữ nguyên. Lượt thực đánh giá mẹ ghi đúng một FSRS review; tự luyện micro ghi riêng, không thêm review FSRS. Không tạo nhật ký học người thật.

## Dữ liệu / bảo toàn
- dist/catalog.js: chỉ thay contexts và thêm HS.v12; toàn bộ historical HS.v11/v10/v09 và 2.000 ID, 94 HSK4 grammar (97 tổng), 1.096 chữ, 110 clip giữ nguyên.
- dist/scheduler.js, dist/vendor-fsrs-6.0.1.js, ts-fsrs 6.0.1 / FSRS-7, 0.90 target, learner schema 0.6.0, keys hanzi-lab:study / hanzi-lab:session-v11 / hanzi-lab:micro-grammar:v1: không đổi. Vẫn ghi nhớ theo localStorage từng trình duyệt.
- dist/hsk/v12_context_packs.json, v12_grammar_units.json, v12_summary.json là bản dẫn xuất mới; các JSON v1.1 giữ baseline. Hai adapter SCT2/Listening4 cũ giữ nguyên nhãn chưa kiểm chứng.
- Không native_reviewed=true. Kiểm thử bằng dữ liệu thật, browser preview, hồ sơ thử riêng. Không đo tiếng TTS bằng tai người hoặc học viên thật; không nâng điểm chất lượng app theo cảm tính sau khi qua test.

## Tái tạo có kiểm soát
Từ checkout gốc v1.1 hoặc v1.2, chạy các lệnh theo thứ tự (Python 3 + jsonschema, Node.js):
    python v11/pack.py
    python context-expansion/build.py
    python context-expansion/pack.py
    python v12/context_patch.py
    python v12/test_context.py
    python v12/build_grammar.py
    python v12/pack.py
    python v12/patch_runtime.py
    python stamp.py
Không chạy lại các patch v11 đã áp dụng lên runtime v1.2. Chạy riêng v11/pack.py sẽ hạ catalog về 33 gói; phải chạy overlay context-expansion rồi v12.

## Test gates
    node v12/test_runtime.cjs
    node test.cjs
    node v11/test-browser-boot.cjs
    node v11/test-vocab-runtime.cjs
    node v11/test-grammar.cjs
    node v09/test-fsrs-web.cjs "$PWD/dist"
    python v09/test_tone_data.py
v11/test-session-drills.cjs viết report, vì vậy chạy từ bản sao tạm. Test v12 so sánh commit baseline e450242...; nếu chỉ có ZIP không có Git history, dùng snapshot v1.1 bàn giao để đối chiếu byte/JSON tương đương, không bỏ kiểm chứng. Test context-expansion/test.cjs và v10/test-learning.cjs khẳng định trạng thái cũ, nên chạy ở snapshot lịch sử tương ứng, không buộc v1.2 hiển thị toàn văn ở stage 0.
Xem test-results.txt, historical-test-results.txt, context_audit.json, grammar_audit.json, browser-qa.txt.

**Chốt:** Sau v1.2, tạm đóng băng phát triển để người học sử dụng 14–30 ngày, ghi lỗi nghe/nói thật. Không tự mở thêm phiên bản; không đổi mô hình học chỉ vì báo cáo test xanh.
