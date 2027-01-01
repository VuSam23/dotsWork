# D-04 — 77 bài ↔ 30 nhiệm vụ giao tiếp HSK4
**GREEN về lập bản đồ, không phải chứng nhận đạt HSK4. Native_reviewed: false.**

## Nguồn
- [Đề cương chính thức 11/2025](https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf), trang in 18–28 (PDF 21–31); SHA-256 trùng v05/D-03: `d8b6646599bc9a0c9616a4cb06d4b37461f8792f70a3171016d00fcd8eda09ad`.
- [Bảng tra cứu nhiệm vụ ofou/hsk, commit pin](https://github.com/ofou/hsk/blob/14d4612ed99766f1385bd49730aabf8a96dc145f/%E4%BB%BB%E5%8A%A1.csv), 139 hàng cấp 4 (245–383), 30 tiêu đề. Đã đối chiếu đủ 30 tiêu đề/ký hiệu và trang bắt đầu trực tiếp PDF. Mirror chỉ dùng tìm số hàng và đối chiếu; không sao chép ví dụ nguồn ngoài.
- 77 gói nguồn trong catalog, ánh xạ từng bài dựa nội dung câu nguồn, có ID câu làm căn cứ. **Nhãn bài là phân tích AI**, không phải phân loại chính thức của cơ quan HSK.

## Mức bao phủ theo chủ đề
- 20/30 nhiệm vụ có ít nhất 1 bài là chủ đề chính.
- 2/30 chỉ có nội dung phụ trực tiếp (T22 hiện tượng xã hội, T28 phong tục).
- 7/30 chỉ có nội dung liên quan yếu, không được tính là đã bao phủ.
- 1/30 hoàn toàn chưa thấy nội dung liên quan (T26 tục ngữ/danh ngôn).
- Tổng 22/30 có nội dung chính hoặc phụ trực tiếp; **8/30 thiếu chủ đề trực tiếp, 10/30 chưa có bài chủ đề chính**. Không suy ra đủ 139 tiểu nhiệm vụ hay đủ nghe/nói/đọc/viết; chưa kiểm khả năng học viên thực hiện nhiệm vụ.

## Mảng cần bù trong dữ liệu tiếp theo
| Nhiệm vụ | Bài gần nhất | Khoảng trống / hướng sử dụng trong D-02 |
|---|---|---|
| T14 Giáo dục | 14, 29, 40, 51, 69 | Quan điểm học nghề và học tập, lý do lựa chọn, so sánh ý kiến; không chỉ ôn thi. |
| T19 Công nghệ mới | 22, 27, 30, 69 | Giới thiệu một ứng dụng cụ thể trong đời sống/xưởng và cách sử dụng/lợi ích có căn cứ. |
| T20 Tỉnh/thành/dân tộc | 3, 59, 76 | Một địa phương hoặc dân tộc có tên và đặc điểm đã xác minh, không tự bịa thông tin. |
| T21 Kinh tế (mỏng) | 30 là bài chính; 10, 34, 48 gần | Nói tình hình một sản phẩm, nhu cầu và giá cả theo dữ kiện bài; không bịa số liệu kinh tế. |
| T22 Xã hội (phụ) | 10, 48, 58, 73 | Nhận xét ảnh hưởng mua sắm online, tiêu dùng, quan điểm tình cảm; hỏi đáp ý kiến. |
| T25 Hữu nghị Trung-ngoại | 54 chỉ liên quan thi tiếng Trung | Câu chuyện giao lưu thực tế hoặc tình huống hư cấu ghi rõ, không giả là sự kiện thật. |
| T26 Tục ngữ/danh ngôn | Không có | Nghĩa và tình huống sử dụng một tục ngữ xác minh được; không tự đẻ nguồn. |
| T27 Ẩm thực truyền thống | 16, 46, 47 | Giải thích ý nghĩa món/đặc điểm vùng miền hoặc phép lịch sự bàn ăn. |
| T28 Phong tục (phụ) | 19, 17, 59 | Bài 19 nhắc lì xì; cần đoạn trình bày phong tục cụ thể, nguồn chuẩn. |
| T29 Danh thắng | 23, 71, 76 | Địa điểm có tên, giới thiệu và chỉ đường, thông tin đã xác minh. |
| T30 Lịch sử | 71 | Một nhân vật/sự kiện lịch sử cụ thể, có nguồn; không đồng nhất hiện vật vô danh với lịch sử. |

Công việc T15 có 14 bài chính, T16 có 2; không mở thêm UI hay nhân số bài xưởng vô điều kiện. D-02 ưu tiên nghe và phản xạ đời thường: lô 50 từ theo tỷ lệ 25 đời thường / 15 công việc / 10 HSK4, dùng một phần 10 mục HSK để bù khoảng trống trên (chỉ khi từ đích phù hợp). Các nội dung văn hóa/lịch sử thực tế phải có nguồn; khi chưa có nguồn chỉ ghi đề xuất chủ đề.

## Bàn giao
- JSON có 77 bài, 30 nhiệm vụ, 162 liên kết (77 chính, 47 phụ, 38 chỉ liên quan); 2 TSV cho bài và danh mục. Không đổi ID, catalog, audio, FSRS hoặc dữ liệu học. Có thể gộp tài liệu khi Codex duyệt; không merge tự động.
