# Chờ tai người / bản ngữ
- 506 clip TTS neural mới: kiểm map và tệp nhị phân không chứng minh phát âm nghe tự nhiên; cần nghe mẫu bằng tai người, đặc biệt câu đa âm và biến điệu.
- Ngữ liệu nói, viết và ngữ cảnh hiện có chưa được xác nhận người bản ngữ. Không đặt native_reviewed:true.
- Chi tiết 11 gói và 44 mẫu nói: `overnight/content_audit.md`. Ưu tiên film_radio l03/l04; skin_health l01; embassy_form l02; protect_team câu phụ (thêm ca vs đổi ca), salary_discussion câu hỏi phụ, school_new_term mẫu hoạt động/cuộc thi. Không đổi câu Trung khi chưa đồng bộ lại TTS và đối chiếu khóa dữ liệu.
- R12: 31 cách diễn đạt tương đương AI thêm trong `v15/translation-variants.json`, 33 valid challenge + 46 negative và 31 negative độc lập sau sửa. Chưa duyệt người bản ngữ; ưu tiên rà các biến thể mang sắc thái 往往/通常, 只能/不得不, 责任/工作, 特别/很. Hai điền từ 尽快/快要 vẫn review vì cần phân biệt mục tiêu học, không tự chấm sai.
- R20: 40 phương án nhiễu AI ở 10 câu mới, không đổi đáp án đúng/index/câu nguồn/TTS. Xem `v15/reading-distractors.json` và 40 dòng old→new trong language_review.md; cần bản ngữ kiểm độ tự nhiên và đảm bảo không có lựa chọn đúng thứ hai. Heuristic đoán phương án dài nhất trên 88 câu giảm 29,66%→21,50%, random 20%; không đoán kết quả học viên thật.

- LOOP 1/T-02: 272 mục nghĩa VI nguồn pending, trong đó 96 HSK4. Chưa bổ sung nghĩa vì cần đối chiếu; kiểm tra có kiểm kê đúng, không giả dữ liệu.

- L-14: cần duyệt bản ngữ 60 câu bổ sung và pinyin/VI (v15/vocab-extra-examples.tsv); chú ý 着 zháo, 为 wéi, 干 gān, 种 zhòng, 嗯 ǹg, sandhi 一/不. Không ghép MP3 cũ; tất cả native_reviewed:false.

- L-01: 22 cặp/44 âm, pinyin đối chiếu catalog, nghĩa AI cần bản ngữ duyệt; giọng thiết bị đọc từng chữ có thể không chuẩn hoặc thiếu giọng. Không suy diễn chất lượng tai nghe từ kiểm thử callback. Không có MP3 mới.

- L-02: 22 cặp/44 âm thanh 2/4, pinyin khớp catalog; nghĩa Việt ngắn và giọng đọc thiết bị chưa qua bản ngữ. Không có MP3 mới, QA mô phỏng callback, không đánh giá tai người.

- L-05: 44 đề nói, câu mẫu và ghi chú tự đối chiếu ở v15/context-transfer.json; mục tiêu liên kết ID gốc, không khẳng định mọi câu tương đương đều đúng. native_reviewed:false, không có MP3 riêng.

- L-03: 22 cặp/44 chữ, pinyin khớp catalog, nghĩa Việt AI và voice từng chữ cần duyệt người bản ngữ; đặc biệt các cặp vần viết i khác âm sắc theo phụ âm đầu. QA callback mock, không đo âm thực.

- L-08: 12/44 câu phụ có bản diễn đạt khác (v15/retell-review.tsv), 32 giữ nguyên sau rà AI. Chưa duyệt bản ngữ; ưu tiên salary_discussion, film_radio, museum_history, protect_team. Không gán audio gốc cho mẫu mới. Các câu nguồn gắn audio chưa được chỉnh.

- L-04: 40 câu ngắn Trung–Việt trong v15/reflex-hsk3.tsv; kiểm pinyin/ID nguồn, native_reviewed:false. Chú ý 会 danh từ, 得 dé vs děi, 干 gàn, 起 qǐ, 可 kě nhấn mạnh; không gán tần suất riêng từng nghĩa; chưa có MP3 riêng.

- L-09: 80 phương án nhiễu mới cho 20 câu (v15/reading-distractors-l09.json), tổng 30 câu overlay cùng R20. Duyệt bản ngữ tính tự nhiên và không có đáp án đúng thứ hai, đặc biệt language_club, online_shop, skin_health; theo nội dung bài, không phải tư vấn y tế. Mốc nguồn và đáp án giữ nguyên.

- L-12: không tạo ngữ liệu hay MP3 mới; 60 clip đã có trong 20 gói. Chưa nghe tai người để đánh giá tốc độ, chất lượng phát âm và độ tự nhiên; không gắn nhãn native_reviewed:true.

## v1.4
- Rà sắc thái câu về nhân vật trong phim ở bài 60 và ví dụ 全球, nghĩa theo ngữ cảnh của các từ trong course14/gloss.txt.
- Rà âm ghép theo ngữ cảnh của 45 mục Hán Việt có dẫn nguồn, nhất là chữ đa âm và giản thể nhập chung.
- Nghe đối chiếu bản tái tạo ctx_x_film_radio_011_l03 và các từ đa âm sau khi chạy công cụ. Kiểm tra giải mã không thay thế nghe thực tế.

## Auto vòng 14 — ứng viên bài 4–11 (chưa tích hợp)
- 41 đề xuất AI ở `auto_lab/round-14-lessons-04-11.json`, toàn bộ `native_reviewed:false`; 14 trường dữ liệu hiện có và 24 overlay cần kiểm ngữ nghĩa/nhiễu và mức HSK trước gộp.
- Giữ nguyên câu có MP3, chỉ cân nhắc nếu giáo viên/bản ngữ đồng ý: `ctx_online_008_l02` (商品的号码), `ctx_online_008_l05` (商品的大小却不一样), `ctx_environment_008_l06` (重视环境). Nếu sửa chữ thì phải kiểm token/HSK ID/dịch và tạo lại đúng MP3; không thêm vào regen queue hiện tại. Không sửa P1 bài 60.

## Auto vòng 15 — ứng viên bài 12–19 (chưa tích hợp)
- 44 đề xuất AI trong `auto_lab/round-15-lessons-12-19.json`, toàn bộ `native_reviewed:false`: 17 trường dữ liệu (gồm nghĩa Việt 操场 ở `ctx_sports_010_l01`, không đổi tiếng Trung), 24 overlay và 3 hold câu chứa MP3.
- Chỉ cân nhắc sửa nếu bản ngữ/giáo viên đồng ý: `ctx_cooking_010_l06` (共同吃 vs 一起吃), `ctx_traffic_010_l01` (公路修理 vs 道路维修), `ctx_childhood_010_l05` (今年假日 vs 今年假期). Cần đảm bảo từ mục tiêu, token/dịch/mẫu sắp câu và tạo MP3 đúng nếu áp dụng. Chưa chạm audio map, queue hay P1 bài 60.

## Auto vòng 16 — ứng viên bài 20–27 (chưa tích hợp)
- 51 đề xuất AI ở `auto_lab/round-16-lessons-20-27.json`, toàn bộ `native_reviewed:false`: 24 trường dữ liệu (5 dịch VI không đổi Trung), 24 overlay và 3 hold audio.
- Giữ nguyên `ctx_vacation_010_l02` (有美丽的江), `ctx_vacation_010_l06` (想更加保护地球), `ctx_sale_010_l01` (庆祝年底). Câu mừng năm mới thay thế chỉ là ví dụ điều kiện, không xác nhận sự kiện/không gộp. Nếu sửa chữ phải rà từ đích, token/dịch/MP3 theo bản ngữ; không sửa P1 bài 60.

## Auto vòng 17 — ứng viên bài 28–35 (chưa tích hợp)
- 48 đề xuất AI trong `auto_lab/round-17-lessons-28-35.json`: 21 trường hiện có, 24 overlay, 3 hold; tất cả native_reviewed:false. Bài 34 Q1 cần xác nhận khóa: lượng hàng tăng không đồng nghĩa số đơn tăng. Bài 35 xác minh chiều đo 粗/细, bài 32 sắc thái 动车.
- Giữ nguyên `ctx_goals_010_l04` (有失败), `ctx_market_010_l06` (产生很大的作用), `ctx_repair_010_l05` (价钱和费用). Chỉ sửa khi duyệt ý định, từ đích, token/dịch, MP3. Không chạm P1 bài 60.

## Auto vòng 18 — ứng viên bài 36–43 (chưa tích hợp)
- 51 đề xuất AI ở `auto_lab/round-18-lessons-36-43.json`: 25 trường hiện có, 24 overlay, 2 hold audio. Tất cả native_reviewed:false.
- Duyệt bài 38 Q2 (说明情况 vs 报告人数) và bài 39 Q1 (身体和生活更适合白班); giữ khóa gốc. Rà nội dung an toàn/sức khỏe như bài ngôn ngữ, không coi là hướng dẫn thực tế.
- Giữ nguyên `ctx_x_heat_break_011_l05` (可以喝的水) và `ctx_x_machine_layout_011_l02` (lặp 需要的东西). Duyệt từ đích, sắc thái, token/dịch/MP3 trước nếu sửa. Không chạm P1 bài 60.

## Auto vòng 19 — ứng viên bài 44–51 (chưa tích hợp)
- 52 đề xuất AI trong `auto_lab/round-19-lessons-44-51.json`: 25 trường hiện có, 24 overlay, 3 hold. Tất cả native_reviewed:false. Ưu tiên rà bài 50 l04 nghĩa 左右 và đồng bộ đáp án VI reorder khi gộp, bài 49 Q2, bài 44 Q2.
- Giữ nguyên `ctx_x_rented_flat_011_l02` (光很好), `ctx_x_kitchen_cooking_011_l06` (功夫还要多练), `ctx_x_commute_bus_011_l02` (已经快要到了). Ứng viên có thể mất từ đích; chỉ cân nhắc khi bản ngữ duyệt, kiểm ID/token/dịch/MP3. Không chạm P1 bài 60.

## Auto vòng 20 — ứng viên bài 52–59 (chưa tích hợp)
- 55 đề xuất AI trong `auto_lab/round-20-lessons-52-59.json`: 28 trường hiện có, 24 overlay, 3 hold. Tất cả native_reviewed:false. Ưu tiên VI 分开时 bài 58 l06, phân biệt câu suy luận bài 57 Q2, nhiễu bài 52/53/56/58.
- Giữ nguyên `ctx_x_table_tennis_011_l05` (打得竟然), `ctx_x_zoo_family_011_l05` (拍图片), `ctx_x_dating_evening_011_l02` (售货的人). Duyệt token/ID, nghĩa, audio; không làm mất từ mục tiêu, không động P1 bài 60.

## Auto vòng 21 – D-01 kiểm kê và ưu tiên (chưa tích hợp)
- 1.000 ID/77 gói, 657 chỉ một gói, 96 meaning_vi null/rỗng, 7 rank source null. Không tự điền nghĩa; cần kiểm nghĩa/âm gốc theo từng tình huống của D-02, đặc biệt các ID đa âm/đồng dạng. Phân nhóm ưu tiên và 50 ứng viên đầu là phán đoán AI, native_reviewed:false, không phải tần suất mới hay bằng chứng học thật.

## Auto vòng 22 — ứng viên bài 60–67 (chưa tích hợp)
- 44 đề xuất AI, 20 trường dữ liệu hiện có, 24 overlay; không sửa chữ Trung hoặc MP3; native_reviewed:false. P0 l04 bài 60 男演员 ≠ nhân vật chính, cần đồng bộ VI reorder khi chọn sửa; giữ nguyên P1 l03. Q2 bài 60 diễn viên/nhân vật, Q2 bài 62 và bài 63 mức suy luận cần giáo viên rà.
- Bài 63 l06 真巧 nghĩa thật trùng hợp, không chỉ may. Duyệt nhiễu cùng bối cảnh bài 61/65/66/67, đảm bảo chỉ một khóa đúng.

## Auto vòng 23 — ứng viên bài 68–75 (chưa tích hợp)
- 44 đề xuất AI: 20 trường hiện có, 24 overlay; không đổi chính văn/MP3. native_reviewed:false. Ưu tiên bài 69 Q1 và bài 71 Q2 vì nhiễu lộ, bài 68 VI 羡慕 và Q2, bài 74 l05 ngôi lời đùa. Giáo viên rà nghĩa/nhiễu để tránh hai khóa đúng, nhất là tình huống y tế và giấy tờ chỉ dùng như bài ngôn ngữ.

## Auto vòng 24 — ứng viên bài 76–77 (chưa tích hợp)
- 11 đề xuất AI (5 trường hiện có, 6 overlay), tất cả native_reviewed:false; không sửa câu Trung/MP3. Rà nhiễu đường đi bài 76 và Q1/Q2 bài 77, mục tiêu điền 有着/负责人, khả năng nhiều cách sắp câu hợp lệ và đề viết. Hoàn thành 74/74 bài, chờ lọc P0; không gộp hàng loạt.

## Auto vòng 25 — lọc P0 nội dung
- `auto_lab/priority_fixes.md`: 21 mục (5 nghĩa rõ; 7 căn cứ khóa/diễn giải cần xác nhận, gồm 分开时; 9 nhiễu lộ). Toàn bộ native_reviewed:false. Bài 34 ưu tiên đối chiếu lượng hàng/số đơn; bài 60 giữ chính văn và P1 audio nguyên trạng. Codex kiểm từng bản gốc và đồng bộ bản sao nếu chọn sửa; chưa gộp.

## Auto vòng 26 — D-03 đối chiếu ngữ pháp
- `auto_lab/D03-grammar-crosswalk.json/.tsv`: 94 thẻ ↔ 95 hàng tra cứu, 95 công thức đối chiếu PDF trực tiếp; 70 tên khớp, 23 rút gọn, 1 gộp hai hàng; không thiếu/trùng hàng. native_reviewed:false. Rà số phân nghĩa các từ đa chức năng và 13 liên từ trong p392_20; các câu kiêm ngữ/bị động cần giáo viên kiểm giảng giải. 41 thẻ gắn mục tiêu ngữ pháp trong 77 bài, 53 chưa có mục tiêu riêng; không suy ra hiệu quả học.

## Auto vòng 27 — D-04 ánh xạ nhiệm vụ giao tiếp
- `auto_lab/D04-task-map.json` + 2 TSV + báo cáo: 77 bài ↔ 30 đầu mục chính thức (30/30 đối chiếu PDF), 162 liên kết AI (77 chính, 47 phụ, 38 liên quan yếu). 20 có bài chính, 2 chỉ phụ, 8 chưa có nội dung trực tiếp. Cần giáo viên duyệt nhãn và thực hành từng kỹ năng; native_reviewed:false. T21 kinh tế chỉ 1 bài chính, T22 xã hội/T28 phong tục chỉ phụ; T26 tục ngữ chưa có. Không sửa web hay sinh thêm nội dung ngoài D-02.

## Auto vòng 28 — D-02 lô 01
- `auto_lab/D02-batch-01.json/.tsv` 50 ID (25/15/10), 50 cặp hỏi-đáp mới, tất cả native_reviewed:false, không gán audio. Rà thán từ 啊/嗯 (ǹg vs en4/en5), 待 dāi, biến điệu 一/不 và khinh thanh, 证明 chuyển ngữ cảnh danh/động từ. Tự đối chiếu không chấm cứng.
- `auto_lab/D02-pending-vi-ledger.json`: giữ 96 mục pending nguồn, 3 ứng viên (一切/弄/管, dẫn CVDICT CC BY-SA 4.0), 1 hold 嗯, 92 chưa đối chiếu; không sửa nghĩa app.

## Auto vòng 29 — D-02 lô 02
- `auto_lab/D02-batch-02.json/.tsv` 50 ID mới (cộng dồn 100/657), 25/15/10, native_reviewed:false, không audio. Rà 量 liáng, 为 wéi, 假 jiǎ, 生 shēng động từ, 基本上 khinh thanh, phân biệt 分数 điểm/phân số.
- Ledger đối chiếu thêm 10 nghĩa (6 trong lô + 4 ngoài singleton, 不过/并/却/谈). Tổng 13 ứng viên/1 hold/82 chưa đối chiếu, không thay nghĩa catalog. Bản tổng kết 8 vòng nằm ở `auto_lab/batch-22-29-handoff.md`.

## D-02 · lô 01–03 sau rà soát tiếng Việt

150 mục đang chờ người bản ngữ xác nhận. Ưu tiên kiểm tra mức tự nhiên của câu đáp gián tiếp theo ngữ cảnh ở 10 mục D02-B01-006, D02-B01-014, D02-B01-027, D02-B02-028, D02-B02-042, D02-B02-048, D02-B03-022, D02-B03-027, D02-B03-031, D02-B03-038. Sáu bản dịch Việt đã được chủ dự án chốt. Nhãn is_morpheme trên 11 mục mô tả cách dạy chữ trong ví dụ cụ thể.

## D-02 · ứng viên v1.4.7
- 657 mục đã rà AI theo 14 lô (344 PASS, 312 FIXED, 1 HOLD 嗯 do âm/nguồn chưa thống nhất). Lớp luyện chỉ chứa 656 mục PASS/FIXED; vẫn giữ riêng 150 bản nguồn đã chốt và 507 ứng viên mới. Xem từng sửa đổi trong language_review_D02.md, D02_review_results.tsv và d02/review-*.json.
- Tất cả vẫn native_reviewed:false; bài nói/viết tự đối chiếu, không tự chấm, không sinh review FSRS. Audio bổ sung là Edge TTS, chỉ xác nhận decode/hash/ánh xạ văn bản, chưa được người bản ngữ nghe duyệt. 95 nghĩa Việt đề xuất, 1 hold; không tự sửa catalog.
