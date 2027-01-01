# Bàn giao D-02 — đủ 657/657 từ HSK4 ít lặp
## Kết quả
- 14 lô (13 × 50 + 7), 657 cặp hỏi/đáp bổ sung = 1.314 câu Trung duy nhất.
- 329 tình huống giao tiếp đời thường (50,08%), 197 công việc (29,98%), 131 HSK4 (19,94%). Nhóm nguồn D01 được giữ nguyên; nhóm luyện là bộ phân loại ngữ cảnh, không phải tần suất.
- 96 nghĩa Việt pending đã đối chiếu nguồn CVDICT được phép: 95 đề xuất riêng, 1 giữ hold do xung đột cách đọc 嗯, 0 chưa đối chiếu. Không ghi đè nghĩa app. Nguồn và giấy phép trong ledger.
- Tất cả ứng viên native_reviewed:false, audio_file:null. Đây là dữ liệu luyện phản xạ tự đối chiếu, không chấm tự động, chưa đo kết quả học thật.
## Kiểm định kỹ thuật
- Tổng kiểm 14 JSON/TSV, exact theo schema từng lô, đủ 657 ID singleton D01, 657 item ID duy nhất; source word ID / pinyin nguồn / từ loại / nghĩa gốc / pack / line / task đều khớp; 0 trùng câu nguyên văn nội bộ hoặc catalog; 0 thiếu trường, 0 sót Hán trong nghĩa câu, 0 thiếu target; 657/657 native=false và audio=null.
- Lô 14: 12 fixture âm đạt, 13/14 đối chiếu chữ cái pinyin + 1 erhua (点儿); đây không phải kiểm bằng tai.
- preserve.py PASS và diff khóa bằng 0: dist, v13, v14, v15, course14, L100D, WORK_MAP và D05/D06 không thay đổi. Không chạy UI vì không có thay đổi runtime.
- 3 lô đầu trên snapshot main v1.4.6 d5cd71c có cùng chính xác 150 word_id và tất cả native=false; các file main đã có chỉnh sửa/nhãn riêng. Không dùng bản auto cũ để ghi đè.
## Gói Codex duyệt gộp
1. Giữ nguyên 150 dòng main (lô 01–03 đã chốt kỹ thuật); chỉ chọn lô 04–14 (507 ID) JSON/TSV/report từ auto, đối chiếu ID trước khi nhập. Không merge mù toàn nhánh.
2. D02-pending-vi-ledger.json: chọn riêng 95 đề xuất có nguồn; không ghi đè các nghĩa đã đối chiếu trên main, giữ 1 hold. Giữ chỉ dẫn native_review và ghi chú morpheme/qa_indirect đã có ở main.
3. Rà bản ngữ theo đợt, nhất là câu trả lời gián tiếp, âm nhẹ/đa âm và chữ chủ yếu dùng trong từ ghép; chỉ sau khi chốt câu mới tạo audio edge-tts, không giả gắn clip cũ hoặc native=true.
4. Chưa đưa vào app, chưa đổi catalog/FSRS/localStorage, chưa xuất bản; cần Codex rà và chủ quyết định. L100D vẫn dừng ở ngày 38/100. Luồng 2 độc lập tiếp tục.
