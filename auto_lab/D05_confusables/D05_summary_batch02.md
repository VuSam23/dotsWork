# D-05 · Lô 2 — từ dễ nhầm và phục hồi Leech (Luồng 2)

**Đề xuất tách rời, chưa tích hợp app; native_reviewed: false; phần nghe chờ edge-tts.**

- Lô 02: 26 nhóm / 55 ID HSK4 chưa dùng trong lô 01 / 78 câu trong 78 ngữ cảnh / 26 đề tự đặt câu. 14 nhóm đời thường, 8 công việc, 4 ôn HSK; không phải xếp hạng tần suất nhầm thật.
- Cộng dồn hai lô: 52 nhóm, 112 ID khác nhau, 156 câu và 52 đề tự viết; trùng ID/nhóm/câu giữa hai lô = 0. Không sửa dữ liệu lô 01, chỉ thêm file lô 02.
- Các nhóm đời thường và công việc: 不必/不得不, 不断/重新, 方式/方面, 规定/标准, 负责/负责人, 结果/效果, 禁止/允许, 继续/停止/暂停, 顺利/顺序/顺便, 任务/责任, 增加/增长, 目标/目的/目的地, 同样/同时, 收入/收费, 气候/气温. Có cặp thanh tương đồng khác thanh điệu 省 shěng / 剩 shèng.
- Mỗi nhóm đủ 3 khóa và ngữ cảnh khác nhau, thành viên xuất hiện làm khóa ít nhất một lần; phương án lựa chọn đảo vị trí. Giải thích vì sao đáp án khác không hợp trong **ngữ cảnh xác định**, không suy diễn tất cả kết hợp từ đều cấm. Ưu tiên bản ngữ rà các gần nghĩa như 继续/停止/暂停, 任务/责任, 增加/增长, 目标/目的; pinyin cả câu chưa được người bản ngữ kiểm.

## Overlap Luồng 1 chỉ đọc
- Kiểm main D02 lô 01–03 (150 ID) và L1 D02 lô 04 (50 ID) từ checkpoint Library v27 đã xác minh SHA. Read-only bare snapshot `e36f53f9919c633390a9d44b748f2f177802622d`: chỉ có lô 01–04, checksum lô 04 khớp projection đã lưu lô 01.
- 6 nhóm / 9 từ giao với 200 D02, gắn chính xác yes:<item_id>; 20 nhóm không trùng. So sánh nguyên câu chuẩn hóa dấu câu với đủ 200 câu D02 và ví dụ từ catalog, còn 156 câu hai lô không trùng nhau.
- Không sửa bất kỳ file D02, WORK_MAP hoặc Luồng 1.

## Bằng chứng
- `confusable_pairs_batch02.tsv`, `recovery_drills_batch02.tsv`, `D05-batch-02.json`: dữ liệu theo schema lô 01. `validate_D05_batch02.py`, `D05_validation_batch02.json`: TSV/JSON khớp, ID/pinyin target đúng catalog origin/main, 7 fixture âm (ID sai, thiếu ngữ cảnh, trùng nhóm, giả native, sai overlap, sai khóa/mẫu, giả audio) bị chặn. Lô 01 chạy lại validator đạt. Kiểm độc lập không trùng ID/nhóm/câu giữa 2 lô đạt.
- Kiểm tĩnh, không chạy app/profile thật; không tuyên bố hiệu quả FSRS và chưa có audio. Khung 3 phút lô 01 tiếp tục áp dụng khi được duyệt. Native reviewer trống, native_reviewed:false.

## Bước kế tiếp
Khung D05 đã qua hai lô sạch về kỹ thuật, 52 nhóm. Đề xuất bổ sung D06 theo từng nhóm nhỏ sau khi Codex/chủ dự án xem mốc này hoặc tiếp tục lô D05 mới nếu hàng đợi yêu cầu. Không tự merge/deploy; không làm D06 trong vòng 2.
