# D-05 · Lô 1 — bài phục hồi Leech và từ dễ nhầm

**Đề xuất tách rời, chưa tích hợp app; native_reviewed: false; phần nghe chờ edge-tts.**

## Kết quả vòng 1
- 26 cặp/nhóm từ dễ nhầm (57 ID HSK4 khác nhau), 78 câu mới trong 78 ngữ cảnh, 26 đề tự đặt câu. Mỗi nhóm có 3 câu lựa chọn có khóa từ, pinyin dự thảo, dịch Việt và giải thích đối chiếu 1–2 câu; mỗi thành viên đều là khóa ít nhất một lần.
- Nhóm theo ưu tiên tự đánh giá: 13 giao tiếp đời thường, 9 công việc (chất lượng/sản xuất/báo cáo), 4 luyện HSK. Đây không phải bảng xếp hạng tần suất nhầm thật; chưa có dữ liệu người học thật hoặc native review.
- 及时/按时/提前; 适合/适应; 保证/保护; 办理/办事; 表示/表现/表扬; 符合/合格; 减轻/减少/降低; 联系/交流; 调查/查找/查看; 提供/提出/提到; 质量/数量; 亮/凉 (liàng/liáng); 赶/敢 và 订/定 đồng âm chính xác, cùng các nhóm khác. Từ 合适 (v_hsk25_0668), 以为 (v_hsk25_0930), 认为 (v_hsk25_0816) ở HSK3 theo catalog 2025; để dành lô riêng đối chiếu cầu nối HSK3 lên HSK4, không tính nhầm là mục HSK4.
- Cột `overlap_with_d02` kiểm đủ 200 ID: D02 lô 01–03 (150) ở origin/main; lô 04 (50) lấy projection chỉ đọc từ commit auto `82a14fe`, có SHA nguồn trong D02-overlap-readonly-b04.json. 7 nhóm, 8 từ trùng; 19 nhóm không trùng. Đây chỉ là giao ID, không phải câu lặp. Không sửa L1/D02. Đã kiểm không lặp nguyên câu mẫu D02 200 dòng và ví dụ từ vựng catalog sau chuẩn hóa dấu câu. Các lô D02 sau mốc 200 chưa thuộc phạm vi kiểm của lô này.
- Khóa là lựa chọn phù hợp nhất với cấu trúc/ngữ cảnh cho sẵn; riêng nhóm kết hợp từ gần nghĩa có thể tồn tại biến thể hợp lệ trong ngữ cảnh khác. Không coi giải thích đối chiếu là luật tuyệt đối; không chấm cứng bài tự viết. Pinyin mục tiêu khớp catalog; pinyin câu do AI soạn (có dùng biến điệu 一/不 thông dụng), chưa được xem xét bởi người bản ngữ.

## File bàn giao
| File | Nội dung |
|---|---|
| confusable_pairs.tsv | 26 nhóm, ID/pinyin gốc, kiểu nhầm, liên kết D02, cách phân biệt |
| recovery_drills.tsv | 78 dòng (3 mỗi nhóm), 26 đề tự đặt câu ở dòng cuối |
| D05-batch-01.json | phản chiếu chính xác TSV; native_reviewed: false kiểu boolean |
| D02-overlap-readonly-b04.json | 50 ánh xạ ID đọc từ L1 lô 04; SHA nguồn, không chứa câu mẫu |
| validate_D05.py / D05_validation.json | kiểm JSON/TSV, ID, nhóm, khóa, pinyin target xuất hiện, trùng, overlap và 7 fixture âm |

## Mẫu luyện 3 phút (chỉ thiết kế, không phải thời gian đã đo)
1. 0:00–0:45: nghe 3 câu khác ngữ cảnh, thử đoán từ trước khi hiện chữ. **Phần nghe chờ edge-tts**, không phát lại audio của câu khác, không gán MP3 chưa có.
2. 0:45–1:15: chọn từ phù hợp; hiện phản hồi ngắn.
3. 1:15–1:45: đọc 3 giải thích tại sao từ còn lại không hợp trong mẫu; đọc lại một câu.
4. 1:45–3:00: tự đặt câu, nói/viết và tự đối chiếu nghĩa, không chấm máy móc.
Ví dụ nhóm 及时/按时/提前: sự cố phát khói cần ngắt điện kịp thời; lương đúng ngày quy định; đến nhà máy sớm nửa giờ. Các dấu hiệu ngữ cảnh khác nhau giúp tránh đoán chỉ qua từ khóa bề mặt.

## Kiểm định và yêu cầu duyệt
- HSK4 57/57 ID và pinyin gốc, đủ 26×3 ngữ cảnh/khóa, 26 đề tự viết.
- TSV ↔ JSON chính xác; 7 fixture từ chối: ID không tồn tại, thiếu ngữ cảnh, nhóm trùng, giả duyệt bản ngữ, overlap giả, khóa/mẫu lệch, audio hoàn thành giả.
- Đây là kiểm tĩnh của lô dữ liệu, không phải kiểm UI nghe hoặc chứng minh cải thiện FSRS/Leech; không chạy hồ sơ thật, không tạo log/MP3.
- Native reviewer để trống. Ưu tiên người duyệt các kết hợp gần nghĩa có thể chấp nhận nhiều cách (减轻/减少/降低, 申请/应聘, 适合/适应, 订/定) và pinyin toàn câu. Chờ Codex rà và gộp riêng, không tự merge/deploy.
- Bước kế tiếp: khung lô 1 đã ổn về dữ liệu; lô tiếp theo ưu tiên D05 nhóm chưa có từ, chỉ bắt đầu D06 khi khung D05 hoàn tất theo kế hoạch hoặc chủ dự án điều phối rõ. Không chạy hai lô đồng thời trên cùng file.
