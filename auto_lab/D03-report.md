# D-03 — 94 thẻ HSK4 ↔ đề cương 11/2025 ↔ 95 hàng tra cứu
**Kết quả: GREEN về đối chiếu danh mục; native_reviewed: false.** Không sửa catalog hay đánh giá đủ năng lực học thật.

## Nguồn đã kiểm trực tiếp
- [Đề cương HSK chính thức](https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf) ghi phát hành 11/2025, thực hiện 07/2026, 406 trang PDF; HSK4 ngữ pháp trang in 392–394 (PDF 395–397). SHA-256 `d8b6646599bc9a0c9616a4cb06d4b37461f8792f70a3171016d00fcd8eda09ad`, trùng metadata đã lưu ở v05.
- [Nguồn tra cứu ofou/hsk, bản pin](https://github.com/ofou/hsk/blob/14d4612ed99766f1385bd49730aabf8a96dc145f/%E8%AF%AD%E6%B3%95.csv), bản mirror không phải cơ quan khảo thí, commit 14d4612ed99766f1385bd49730aabf8a96dc145f; CSV SHA-256 `8b30726950dae39114e3d59b0e7e28dfeb80e000fa06faf4aabab8e37dc6e6b1`. Đã so cả 95 công thức hàng 245–339 với văn bản PDF trực tiếp (không dựa duy nhất vào mirror).
- Nội bộ: `dist/catalog.js`, `v05/grammar_crosswalk.json`; giữ tất cả ID.

## Kết quả
| Nhóm | Số |
|---|---:|
| Thẻ app HSK4 | 94 |
| Hàng tra cứu HSK4 kiểm đúng văn bản trang nguồn | 95 |
| Tên khớp sau chuẩn hóa khoảng trắng/dấu câu | 70 |
| Tên rút gọn/khác tên | 23 |
| Thẻ gộp hai hàng tra cứu | 1 |
| Hàng tra cứu chưa có thẻ ánh xạ | 0 |
| Hàng tra cứu ánh xạ trùng / tên thẻ trùng y hệt | 0 / 0 |

**Vì sao 94 ≠ 95:** `g_hsk4_2025_p392_20` gộp hàng 264, 265 (cùng nhóm liên từ nối mệnh đề/câu, tổng 13 từ). Không thiếu hàng; tên đã bỏ số phân nghĩa trên một số từ. Không tự tách thẻ vì sẽ ảnh hưởng tiến độ. Hai danh sách cùng chuẩn nhưng cách phân dòng khác nhau, không nên gọi 95 là số điểm chính thức tuyệt đối.

**Ưu tiên sư phạm:** kiểm ý nghĩa từng tiểu nghĩa ở p392_13, _14, _15, _19, _20, _21 (ví dụ 由1/由2, 等1/等2 trong các chức năng khác nhau); với 叫/让 phải phân biệt bị động với sai khiến. Tên rút gọn p393_27–30 không đủ thay cho công thức/giải thích. 41/94 thẻ thực sự làm ngữ pháp mục tiêu của 77 bài, còn 53 chưa được gắn mục tiêu riêng; không kết luận rằng chúng không hề xuất hiện trong chính văn hoặc không được luyện trong tab Học. D-06 sẽ làm chẩn đoán có ví dụ và chuyển giao cho 5 nhóm ưu tiên. Không mở việc ngoài hàng đợi.

## Bàn giao
JSON và TSV gồm chính xác 94 hàng theo ID app, trang PDF, số hàng lookup, loại khớp, ghi chú, số bài gắn mục tiêu, trạng thái false. Không chép ví dụ nguồn ngoài vào dataset. Có thể gộp **tài liệu kiểm kê** vào dự án chính khi Codex duyệt; không sửa dữ liệu chạy, không merge tự động.
