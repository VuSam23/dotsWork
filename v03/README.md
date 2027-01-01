# Hanzi Lab · v0.3

## Sử dụng

Vào Kho dữ liệu để tìm theo chữ, pinyin hoặc nghĩa và chọn cấp. Mở Cần duyệt để xem nghĩa theo ngữ cảnh, đối chiếu bằng nút Tra Hanzii, chọn hoặc gõ nghĩa chính xác rồi lưu. Không có lệnh tự động truy cập Hanzii. Quyết định cá nhân nằm ở reviews trong hồ sơ trình duyệt. Tải hàng đợi gốc từ Kiểm thử. Xuất hồ sơ tại Tiến độ hoặc Cài đặt để giữ cả quyết định cá nhân.

1.728 mục có thẻ với nghĩa tham khảo của CVDICT (trong đó 17 mục cũ ưu tiên giữ ngữ liệu công xưởng). 272 mục chờ xác nhận. Học tự do được phép cả khi đạt trần. Chọn Tiến độ để bắt đầu phiên có lịch. Phần mở rộng dùng giọng đọc thiết bị cho từ và ví dụ, phụ thuộc hỗ trợ zh-CN. Cần kiểm tra phát âm đa âm tiết, chữ đa âm và nhịp bằng nguồn người thật. Hai lượt hội thoại, 4 bài ngữ pháp và âm thanh công xưởng được giữ riêng.

## Đối chiếu nguồn

- hsk-tutor.com, uranbekanarbaev/hsk-3.0-vocabulary-dataset tại 6859875b. Giữ source_id, homograph, entry, part_of_speech. Giữ nguyên ID học của 17 mục cũ để tiến độ tiếp tục hoạt động. 475 chỉ số khác thứ tự PDF. Không nhập nguyên bản đề cương.
- HSK 3.0 word data: hsk3-vocabulary by Yujay (https://hanzidrill.com/open-data), CC BY 4.0. Tách ví dụ, phiên âm, giải nghĩa Anh. Chuẩn hóa chữ và pinyin, dùng cấp và số đồng hình trước khi đối chiếu lại thứ tự chính thức. Không dùng ID của nguồn này làm ID của nguồn kia.
- CC-CEDICT do MDBG phát hành và ph0ngp/CVDICT của Phong Phan, CC BY-SA 4.0. Tách nghĩa và lưu số dòng. Nghĩa có thể được dịch máy. Khớp một bản ghi không đảm bảo chỉ có một nghĩa.
- OpenCidian by Perxel, CC BY-SA 4.0. Hán Việt từ Thiều Chửu qua OpenCidian. Kai Hanzi (binhbuithithanh/hanzi-sino-vietnamese, CC BY 4.0) được đối chiếu riêng. kVietnamese của Unihan có thể là cách đọc Nôm. Bốn ứng viên chỉ có từ Unihan được tách riêng. 568 mục khớp tại từng chữ với hai nguồn, chưa phải xác nhận nghĩa và cách đọc toàn từ bởi người bản ngữ.
- Phân rã chữ Make Me a Hanzi theo LGPL 3+, nguồn và quyền trong dist/licenses. SUBTLEX-CH-WF của Cai & Brysbaert (2010) dùng số lượt, hạng đồng hạng theo mặt chữ. URL và mã kiểm tra từng nguồn trong dist/hsk/sources.json. Dữ liệu từ điển phái sinh theo CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/.
- Tham khảo cấu trúc phucbm/hieu-chu-han. Không phân phối lại kho tổng hợp chưa rõ quyền. Không tự động gán nhãn chính thức cho tài liệu tham khảo ngữ pháp.
- verified.pinyin được biểu diễn bằng audit.pinyin.verified, nghĩa là có ít nhất một cách đọc HSK khớp CC-CEDICT. Cờ han_viet đánh dấu kiểm tra máy, không thay thế native_review. meaning_vi và grammar chưa được duyệt độc lập. Các lý do trong hàng đợi có thể trùng nhau. Các mục nhiều nghĩa cùng bản ghi vẫn mang cờ nghĩa chưa xác minh.

## Chạy từ thư mục gốc dự án

Cần Python 3.12, PyMuPDF, jsonschema và Node.js. Chuẩn bị tệp đúng tên và SHA-256 theo dist/hsk/sources.json trong thư mục refs. Chép v03/urls.json và v03/hskrefs.json vào refs cùng các nguồn.

    python v03/build.py refs v03/legacy dist/hsk
    python v03/schemas.py
    python v03/check.py
    node test-v03.cjs
    python v03/pack.py
    python stamp.py
    node test.cjs

Bộ giả lập dùng cùng mã lịch với web. Mỗi mục có hai kênh, mỗi ngày tối đa 35 lượt, tối đa hai mục mới, ưu tiên ôn quá hạn lâu rồi tần suất. Sau đó mới đến kênh còn thiếu và mục mới. Ngày 21–25 được bỏ qua trong các ca nghỉ học. Xác suất đúng 85% với hạt giống cố định hoặc đúng sai xen kẽ. Kỹ năng tạm ngưng không được tự mở lại trong mô phỏng. Lịch giãn cố định không phải FSRS.

Hồ sơ cũ lưu số đếm tổng hợp, nên không thể phục dựng lịch sử 6 lượt trước khi nâng cấp. Khi chuyển, giữ số lần thử, số đúng, chuỗi và hạn cũ, khởi tạo cửa sổ mới. Tệp nhập cần đúng schema 0.3.0. Dữ liệu và hành vi đã kiểm tra bằng mã. Chưa xác nhận giao diện trực quan trên máy tính hoặc điện thoại.
