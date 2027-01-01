# Hanzi Lab v1.4.1

Mở **Học → Mở bài học** để chọn một trong 77 bài. Phiên 25 phút ưu tiên lịch đến hạn. Mục mới thuộc bài đã chọn được đưa vào FSRS sau khi tự chấm, tối đa 6 mục mới/ngày với hồ sơ mới. Đã biết chỉ ẩn mục mới. Bấm Học lại để bỏ ẩn. Đã xong bài là xác nhận thủ công. Đoạn đọc ghép các lượt hội thoại. Bài viết tự đối chiếu, không tự chấm ngữ pháp.

Trong **Cài đặt**, xuất cả **Xuất hồ sơ** (learner_state.json, lịch FSRS) và **Xuất nháp & mục đã xem** (hanzi_lab_practice_backup.json). Tệp nháp v1 có thêm hai trường tùy chọn, course và courseDrafts. Tệp cũ vẫn nhập được nhưng không chứa tiến độ bài học. Xuất lại trên máy cũ trước khi chuyển máy.

Khi nhập nháp, ứng dụng gộp các bài đã xong và từ “Đã biết”, giữ bài đang học trên máy nếu đã chọn và chỉ điền trường còn trống của từng nháp. Nhập sau khi kết thúc phiên. Nếu tệp thiếu dữ liệu hoặc có lỗi lưu, giữ bản gốc và kiểm tra trước khi xóa dữ liệu máy cũ.

## Dữ liệu và âm thanh

Giữ catalog và bộ tải xuống gốc để đối chiếu lịch sử. course14/content.py đọc JSON và tạo lớp sửa dist/corrections.js cho giao diện. Xem language_review.md và course14/corrections.json. Các bản kiểm định cũ nằm ở archive14/hsk. Các script dựng dữ liệu lịch sử có thể cần các tệp này tại vị trí ban đầu trong một bản sao riêng.

Cài edge-tts bằng python3 -m pip install edge-tts. Chạy các lệnh dưới đây từ gốc thư mục. Công cụ gửi văn bản tiếng Trung tới dịch vụ giọng đọc. Không gửi tiến độ cá nhân.

- python3 tools/generate_audio_edge_tts.py --regen thay câu cũ trong regen_audio_queue.json. Tạm dùng tiếng Trung của thiết bị khi thiếu MP3 đúng.
- python3 tools/generate_audio_edge_tts.py --words tạo tối đa 1.000 MP3 theo ID, dùng cụm phân biệt cho 22 trường hợp có sẵn.
- Có thể kết hợp cả hai cờ. --index-only chỉ cập nhật chỉ mục cục bộ. Chạy python3 stamp.py sau khi đổi âm thanh. Bộ kiểm định phát hành khóa 506 MP3 gốc, chỉ chạy trên bản phát hành trước khi tạo thêm âm thanh.

## Kiểm thử từ thư mục gốc

Cần Python 3, Node, Git, FFmpeg, Playwright Python và Chrome/Chromium. Trong ZIP, khởi tạo Git và commit bản sạch trước nếu muốn chạy git diff --check.

    python3 stamp.py
    python3 v14/preserve.py
    bash overnight/check.sh
    export HANZI_CHROMIUM=/usr/bin/chromium
    export HANZI_HEADLESS_OUT="$PWD/course14/shots"
    python3 v15/browser_headless.py
    python3 course14/test.py
    python3 course14/test_audio.py
    python3 course14/ui_checks.py

Thay đường dẫn Chromium theo máy. ui_checks.py mở menu mới trước khi thao tác với các nút cũ, giữ nguyên các assertion. Chỉ dùng hồ sơ thử cô lập. Xem course14/shots và course14/logs trong gói bàn giao.

## Tài liệu phiên bản trước

# Hanzi Lab v1.3

Bản tĩnh nằm trong `dist/`. Dùng trực tiếp tại [Hanzi Lab](https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site). Để xem cục bộ, chạy `python -m http.server 8080 --directory dist` và mở `http://localhost:8080`. Trình duyệt tách hồ sơ theo địa chỉ. Muốn giữ tiến độ, dùng đúng địa chỉ và trình duyệt cũ. Tra cứu → Cài đặt → Cài đặt và sao lưu cho phép xuất/nhập hồ sơ và tiến độ nhóm ngữ pháp riêng. Bản thu của hai lượt nói chỉ ở trong trang cho tới khi đổi bài hoặc rời trang.

## Xuất MP3 tùy chọn

Từ thư mục giải nén có Python 3.10 trở lên, chạy một lệnh trong terminal có kết nối mạng.

```sh
python -m pip install edge-tts && python tools/generate_audio_edge_tts.py
```

Lệnh gửi văn bản bài học cho dịch vụ đọc của Microsoft. Hai giọng Xiaoxiao và Yunxi đọc 486 lượt của 77 gói và 20 mẫu HSKK. Có thể chạy lại để tiếp tục. Chạy `python tools/generate_audio_edge_tts.py --index-only` để lập lại danh sách từ các tệp `dist/audio/<id>.mp3` có sẵn mà không gọi dịch vụ. Trước khi tự triển khai lại, chạy `python stamp.py` rồi đưa cả thư mục dist lên máy chủ. Tạo file cục bộ không tự thay đổi web công khai. Bản phát hành giữ 110 clip cũ và dùng Web Speech zh-CN khi thiếu MP3 trong danh sách. Giọng đọc phụ thuộc thiết bị.

## Kiểm định

- `v13/regression.log` ghi 16 kiểm tra trên bản hiện tại. `v13/history.log` ghi 7 kiểm tra theo phiên bản cũ tương ứng. Chạy `bash v13/check.sh` và `bash v13/check.sh history` trong kho Git gốc, có Node 24, Python, jsonschema. Các bước đối chiếu commit trong test v1.2 và bộ lịch sử cần Git gốc. Trong ZIP độc lập có thể chạy `python v13/preserve.py`, `node v13/disclosure.cjs`, `node v13/test.cjs`, `node v13/holdout.cjs`, `node v13/audio.cjs` từ thư mục gốc.
- `v13/baseline.json` ghi dấu vân tay từ v1.2. Giữ nguyên 3 khóa cũ, schema 0.6.0, các mức Lại / Cần gợi ý / Tốt và lịch ts-fsrs 6.0.1, FSRS-7 với mục tiêu 0,90. Mức Dễ riêng không có trong định dạng cũ. Chỉ thay nhãn bài mẹ trong bài kiểm tra giao diện ngữ pháp v1.1 bằng vị trí điểm ngữ pháp thực tế. Vẫn kiểm cả câu và vòng luân phiên.
- `v13/hskk_speaking_bank_20.json` là nguồn 1.1. `v13/speaking.json` và `writing.json` là dữ liệu đã tích hợp. 12 mẫu ngữ pháp giới hạn các vị trí thay thế. 36 câu sai không được nhận đúng. Trong 24 câu đúng mới, 23 được nhận, 1 cần tự đối chiếu. Đây là phân loại theo mẫu hữu hạn. Dữ liệu chưa được người bản ngữ duyệt.
- Thử giao diện ở 390 và 1.280 px qua `kiem-tra-hien-thi.html`. Hai khung dùng cùng bộ nhớ. Chỉ thử chấm trên hồ sơ thử nghiệm. Đã kiểm tra 4 tab, mặt thẻ, nghe mù, câu phụ, ghi âm giả lập, giao diện tối, bài kể lại 44 từ gói 77 và sửa câu viết. Chưa nghe bằng tai người, đo mic vật lý hoặc đo trí nhớ của học viên. Độ phủ ID không đo mức thành thạo. Giữ bản này ổn định cho 30 ngày học thực tế.

## Ghi chú các phiên bản cũ

Các công cụ xây dựng bên dưới dành cho bản lịch sử. Chạy lại chúng trên bản hiện hành có thể thay đổi dữ liệu.

# Hanzi Lab

The Chinese Learning OS site is updated in place. Keep the project ID in .openai/hosting.json and the browser storage key stable.

The static application in dist/ works without a build step. To refresh the v0.2 study pack, run python import_data.py /path/to/Chinese_Learning_OS_v0.2. It reads only study material and QA results. A new vocabulary edition may require refreshing the font subset, narration and tests. Never include user profiles, messages, source archives, or real study events in the web bundle.

voice.py can produce Mandarin clips from the sherpa-onnx vits-melo-tts-zh_en model directory. normalize.py adjusts levels after generation. Reuse existing normalized audio when it hasn't changed. scenery.py produces the original SVG landscape. Run python stamp.py after any change to dist/, then node test.cjs before republishing to the same site. Existing tabs check revision.txt and prompt before refreshing. The app stores progress in localStorage for this origin.

For version 0.3 use v03/README.md. The published catalog is public. Only learner state and private reviews remain local.
