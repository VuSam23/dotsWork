# Vòng 30 · D-02 lô 03 — 50 từ phản xạ theo ngữ cảnh mới

**Trạng thái:** ứng viên dữ liệu, chưa tích hợp, `native_reviewed: false`. Branch `auto`, không deploy.

## Kết quả
- 50 ID singleton kế tiếp theo thứ tự ưu tiên D01, không trùng 100 ID trước; cộng dồn **150/657**, còn 507.
- 25 tình huống đời thường / 15 công việc / 10 HSK4. Mỗi mục có câu gợi phản xạ, câu trả lời mẫu, pinyin, nghĩa Việt, cách dùng, ID gói và ID dòng nguồn, nhãn hướng nhiệm vụ D04. Không coi nhãn D04 là chứng minh bao phủ nhiệm vụ HSK. Không tự chấm điểm, không tính thời gian học giả.
- Ví dụ: 约 hẹn xem nhà; 受不了 không chịu nổi nóng; 重 chóng viết lại mã báo cáo (không phải zhòng); 数 shù con số chất lượng, phân biệt shǔ đếm; 法 trong 写法; 骄傲 tự hào về người thân (khác kiêu ngạo).
- 50 câu mẫu và 50 câu hỏi do AI viết; nguồn mới không trùng nguyên văn câu trong hội thoại gốc hoặc lô trước. Không gán/tạo MP3. Chỉ khi có audio phù hợp mới thử nghe mù thực tế.

## Nghĩa Việt pending (giữ toàn bộ 96 ID)
- 5 ID nằm trong lô: 夜, 熟悉, 受不了, 步, 法.
- 4 ID ngoài lô: 场 chǎng (lượng từ), 留, 联系, 付; không tính vào 50 từ.
- 9 đề xuất đối chiếu CVDICT có dòng trích rõ cho từng ID. Cộng dồn **22 đề xuất** / **1 hold** (嗯 từ lô 01) / **73 chưa kiểm**. Không chuyển hoặc ghi đè nghĩa nguồn.
- 熟悉 (shúxi vs shu2 xi1) và 受不了 (shòubuliǎo vs shou4 bu4 liao3) khác cách ghi khinh thanh; nghĩa khớp, giữ cách đọc nguồn và cần giáo viên xác nhận phát âm. 场 chọn chǎng, không nhập mục cháng; 法 chọn fǎ, không lấy Fa3.
- CVDICT nguồn Phong Phan (AI-translated), CC BY-SA 4.0; commit c379d909e308343a247e51619f7839a2060a271c, SHA256 4dde4b204193efa9c192d7f7daeab1bb579c8ccd7c41ed90d1b6caee22ba0948. Xem `src` trong ledger, chỉ đề xuất nghĩa ngắn, không nhập hàng loạt.
- Tham khảo cấu trúc 熟悉 + địa điểm: Tatoeba [#918557](https://tatoeba.org/en/sentences/show/918557), Martha, CC BY 2.0 FR. Ngữ cảnh chuyển nhà/hỏi chợ và lời đáp AI tự viết, không sao chép nguyên câu, không lấy audio.

## Kiểm định có bằng chứng
- 50/50 dòng JSON/TSV hợp lệ, 150 ID gộp độc lập, ID/reading/POS/meaning/pack/line đối chiếu catalog; đủ nhóm 25/15/10. Cả 50 mẫu có chữ mục tiêu và âm nguồn; 7 fixture sai bị chặn.
- Kiểm pypinyin đơn giản: 91/100 khớp chữ cái âm cơ bản; 9 khác do polyphone/trợ từ/儿化/谁, được AI đối chiếu theo ngữ cảnh (không phải native review). Khớp tone-mark thô 43/100; khinh thanh và biến điệu là khác biệt cần rà; không diễn giải kết quả này là 100% phát âm đúng.
- `python3 v14/preserve.py` PASS; diff locked files so với P0 = 0; không chạy lại UI vì vòng này chỉ dữ liệu.
- Bằng chứng trong checkpoint `v14-auto-evidence/loop-30/`: build-test.txt, independent-test.txt, pronunciation-check.txt, preserve.txt, locked-files.txt, tatoeba-reference.json.

## Bàn giao
`D02-batch-03.json/.tsv`, `D02-pending-vi-ledger.json`, báo cáo này. Codex có thể lưu ứng viên dữ liệu riêng, cần giáo viên/người bản ngữ duyệt trước tích hợp, không đưa vào bài cũ hoặc gán MP3. Vòng sau lô 04, 50 ID mới.
