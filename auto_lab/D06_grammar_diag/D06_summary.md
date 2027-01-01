# D-06 · Vòng 3 — chẩn đoán 5 nhóm ngữ pháp

**Dự thảo học liệu AI, tách rời, chưa tích hợp app; native_reviewed: false; phần nghe chờ edge-tts.**

## Hoàn thành và phạm vi

- 5/5 nhóm (把, 被, 兼语, A不如B, 双重否定). Mỗi nhóm 3 câu chẩn đoán, tổng 15 câu sai/câu lệch ý + 15 câu sửa có pinyin và nghĩa Việt đầy đủ, 15 cách diễn đạt tương đương, 5 đề viết lại mới có mẫu, dịch Việt, phương án hợp lệ và rubric linh hoạt.
- 4 câu sai do **đảo nghĩa**, vẫn có thể đúng ngữ pháp khi dùng với ý khác; 11 câu còn lại là trật tự/vai trò/thành phần hoặc cách phối hợp trong mẫu đang luyện. Các ví dụ do AI xây dựng để luyện, không phải thống kê lỗi thực của người Việt hay hồ sơ học viên thật.
- Đề tự viết: đúng nghĩa và ngữ pháp là đạt nghĩa. Nếu chưa dùng đúng cấu trúc đang học, phản hồi gợi ý làm lại mẫu; không đánh sai máy móc. Phương án mẫu chỉ minh họa cách diễn đạt, không khoá toàn bộ đáp án hợp lệ.
- Pinyin câu do AI dự thảo, chưa kiểm người bản ngữ, có khinh thanh/biến điệu tùy ngữ cảnh. Không tạo MP3.

## Đối chiếu nguồn HSK4 (main pinned d5cd71c)

| Nhóm | ID HSK4 đã map và checklist D03 | Tình trạng focus ở app |
|---|---|---|
| 把 | g_hsk4_2025_p393_23 / 24 / 25 / 26; D03 299–302 (把字句2) | 4/4 chưa focus. Thẻ g_ba_result_01 thuộc HSK3, 2 gói focus, không cộng vào HSK4. |
| 被 | g_hsk4_2025_p393_27, D03 303 (被动句2, mẫu 叫/让) | 1 chưa focus. **Không có literal 被 riêng trong 94 thẻ HSK4 của catalog**. Hai câu dùng 被 ghi bridge; 1 chẩn đoán + 1 rewrite dùng 让 đúng card. Không tự đặt ID mới/không tuyên bố 被 vắng toàn bộ đề cương. Card p392_15 liên quan từ loại, không tính là card D06 đã phủ. |
| 兼语 | g_hsk4_2025_p393_28 / 29 / 30; D03 304–306 | 3/3 chưa focus. Phân biệt 让 gây khiến với 让 bị động. |
| A不如B | g_hsk4_2025_p394_01; D03 307 | Đã có 1 gói direct focus, bổ sung chẩn đoán đảo chiều. |
| 双重否定 | g_hsk4_2025_p394_03; D03 309 | 1 chưa focus. Phân biệt 不得不 / 不得 và 没有不…的 / 都不…. |

- Đếm lại đúng nguồn: 94 HSK4 cards, 77 context packs, 41 card có target_grammar_id, 53 card chưa được gắn làm trọng tâm trực tiếp. D03 có 95 hàng chính thức đối chiếu thành 94 cards; 1 card gộp 2 hàng. **Lô D06 map 10 card thật, 9/53 card chưa focus + 1 đã focus**. Đây là đề xuất luyện tập tách rời; vẫn còn 53 card chưa focus ở runtime, không tuyên bố đã sửa phủ ngữ pháp. Trong 53 card có 44 card ngoài phạm vi đề xuất D06 này.
- D03 đã ghi nguồn HSK 2025, printed pages 392–394, PDF SHA và các hàng official verified. D06 chỉ đọc lại catalog/D03 pinned, xác minh SHA nguồn và 94/94 direct focus counts; không tải lại đề cương PDF và không tái khẳng định độc lập mọi quy tắc.

## Ví dụ chẩn đoán

- 把: 我把这段录音三遍听了 → 我把这段录音听了三遍。 Bổ ngữ số lần đứng sau động từ. Cách khác: 这段录音我听了三遍。
- Bị động: 我的手机被弄坏小王了 → 我的手机被小王弄坏了。 Cầu nối 被 có tác nhân; không gán ID 被 độc lập. Cách khác: 小王把我的手机弄坏了。
- Kiêm ngữ: 同事们选组长当小王 → 同事们选小王当组长。 Tiểu Vương là người được chọn, tổ trưởng là chức vụ; cách khác 小王被同事们选为组长。
- So sánh: 新设备不如旧设备快 có thể đúng nhưng ngược ý “máy cũ không nhanh bằng máy mới”. Sửa 旧设备不如新设备快。 Cách khác 新设备比旧设备快。
- Phủ định kép: 大家都不喜欢这个新办法 nghĩa mọi người đều không thích, không phải ai cũng thích. Sửa 大家没有不喜欢这个新办法的。 Cách khác 大家都喜欢这个新办法。

## File bàn giao và kiểm thử

- grammar_diagnosis.tsv: 15 chẩn đoán, có source_scope direct_HSK4, direct_passive_rang hoặc bridge_literal_bei.
- grammar_rewrites.tsv: 5 đề mới, mẫu và cách diễn đạt hợp lệ, rubric linh hoạt, không autograde.
- D06_focus_crosswalk.tsv: 94 rows, ID/official detail/D03 lookup refs, số gói focus và đánh dấu D06; không sửa nguồn.
- D06-grammar-diagnosis.json: cùng nội dung TSV, group-level notes, stats, SHA nguồn; native_reviewed:false.
- validate_D06.py / D06_validation.json: 94/94 đối chiếu ID/focus đúng, TSV/JSON khớp, 13 fixture âm bị chặn (ID giả, HSK3 gán HSK4, focus sai, bridge sai, fake native/audio, thiếu câu/đề, trùng ID, thiếu cách tương đương, sai khóa, chấm cứng, projection sai). D05 batch01 và batch02 validator chạy lại PASS, không chỉnh D05.
- Không kiểm runtime/learner thật, không đụng app, FSRS, 616 MP3, localStorage hoặc WORK_MAP. Chờ người bản ngữ rà câu 让 bị động, sắc thái A不如B, phủ định kép và pinyin; chưa chấm người học/chưa ghi native review.

## Mốc bàn giao

Luồng 2 hoàn thành phạm vi chủ yêu cầu D05 52 nhóm / 112 ID HSK4 / 156 câu / 52 đề tự viết và D06 5 nhóm / 15 chẩn đoán / 5 đề viết lại. Sẵn sàng để Codex/chủ dự án xem dữ liệu tách rời. Không tự merge, publish hoặc tạo audio. Không tự phát sinh vòng ngoài phạm vi; chờ chủ điều phối.
