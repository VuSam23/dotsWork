# D-01 – vòng 21 | Thống kê lặp lại 1.000 ID HSK4

**Kết quả kiểm kê từ catalog v1.4 (không thay runtime):**
- 1.000/1.000 ID HSK4 gắn trong 77/77 bài; 657 (65,7%) chỉ gắn trong đúng 1 gói; 186 gắn 2 gói; 83 gắn 3 gói; 25 gắn 4; 24 gắn 5; 11 gắn 6; 5 gắn 7; 3 gắn 8; 2 gắn 9; 1 gắn 10; 1 gắn 11; 2 gắn 12.
- 1.686 liên kết ID–gói, 1.909 token có ID HSK4. Đã đối chiếu tập gói cho mỗi ID theo vocab_ids, token v_id, token chữ khớp chính xác hanzi và chữ trong dòng. Các tập gói giống nhau 1.000/1.000; không tính trùng chữ không gắn ID (đặc biệt từ đa âm/đồng dạng).
- 96 nghĩa VI ở kho word là null/rỗng; 7 ID không có rank SUBTLEX. Giữ nguyên, không điền giả. Mỗi dòng giữ token/pinyin/câu gốc theo line_id để đối chiếu nghĩa ngữ cảnh. Đây là ID đã xuất hiện, không phải đã thuộc, nghe hiểu hoặc dùng chủ động.
- 657 từ một gói nếu muốn mỗi từ đạt 3 gói khác nhau cần tối thiểu thêm 1.314 liên kết; D-02 hiện yêu cầu một tình huống mới/từ trước, không tuyên bố đã xong cả 1.314.
- Nhóm ưu tiên theo proxy hiện có trong 657 ID: 451 đời thường, 122 công việc, 84 HSK. Đây là phân nhóm gợi ý, không phải tỷ lệ nguồn chính thức. Tỷ lệ 50/30/20 là **chủ đề của ngữ liệu bổ sung**, không phải bắt buộc thay đổi tỷ lệ từ gốc. Lô sau khi nhóm công việc/HSK proxy thiếu từ, chọn từ chưa xử lý có thể chuyển sang ngữ cảnh đó và xác nhận ý nghĩa; không thêm ID giả.

## Phương pháp xếp thứ tự
1. Từ một gói trước; nhóm giao tiếp đời thường → công việc → HSK.
2. Trong nhóm ưu tiên các từ có tính ứng dụng tương đối rõ do AI chọn thủ công (hội thoại thông dụng, báo cáo, ngữ pháp/đọc). Tiếp đến rank SUBTLEX **sẵn trong nguồn** tăng dần, null ở cuối; tie-break số gói rồi ID. Rank chỉ là proxy một mục từ, không hề đo tần suất nghĩa cụ thể hay trí nhớ người học. Không đặt rank mới.
3. Proxy chủ đề theo 77 bài, danh sách bài được gắn work: 1,6,12,22,29,34–41,50,62,66,67,75,77; HSK: 7,14,20,30,51–54,69,71,74; còn lại daily. Với nhiều gói, ưu tiên daily nếu có, sau đó work. Một danh sách từ dùng chung được chọn là daily bất kể gói nguồn nếu hanzi duy nhất trong kho HSK4 (không tự suy ra nghĩa cho đồng dạng). Các flag và lý do nằm trong mọi row JSON/TSV.
4. Đề cử 50 ID đầu cho D-02: 25 daily (啊、嗯、就是、一切、棒、弄、算、完全、到底、永远、从来…); 15 work (定、管、出现、整个、之间、作为、提、目标、全部、超过…); 10 HSK (证明、研究、答案、关键、复杂、社会、记者、条件、产生、科学). Đây chỉ là đề cử; ngữ liệu mới phải có khác tình huống gốc, giữ đúng ID/âm/nghĩa. Các null như 嗯、一切、弄、管 cần đối chiếu câu nguồn; không tự thay trường nghĩa catalog.

## Sản phẩm và kiểm thử
- `D01-vocab-reuse-inventory.json`: 1.000 bản ghi, 77 gói, danh sách 50 ứng viên lô đầu; source_pack IDs, line IDs, exact token/readings, rank gốc, cờ review.
- `D01-vocab-reuse-inventory.tsv`: bảng 1.000 dòng để lọc Excel/Codex. Bảo toàn dữ liệu gốc và ID, không thêm ngữ liệu hoặc audio.
- Kiểm độc lập: 1.000/1.000, 77/77, số gói/tokens, pinyin/meaning/rank source, TSV cùng thứ tự, lô 50/25–15–10. 8 fixture sai bị từ chối. preserve PASS; dist và 4 gate không đổi. Không kiểm UI vì thuần dữ liệu.
- Chưa có bản ngữ đánh giá tính ưu tiên/nghĩa; native_reviewed:false. Không sửa FSRS, không ghi learner state/review.
