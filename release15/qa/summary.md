# v1.5 — kiểm thử trước phát hành
- Main 83401e0; data D05/D06 từ 56aeb9d + 95c6148 (snapshot R13), giữ toàn bộ dữ liệu gốc. Không lấy nhánh auto hoặc auto-depth đang chạy.
- 656 D02 legacy archived file/1.312 audio giữ từng byte; chỉ nạp 641 mục PASS/FIXED không gián tiếp vào index mới. 15 qa_indirect ẩn, 1 嗯 vốn HOLD. Bộ validator dành riêng bản v1.4.7 kiểm số 656 trước đây không thay assertion; gate v1.5 kiểm contract lọc 641 và toàn bộ 656 IDs nháp tương thích sao lưu/khôi phục. D02 data.js legacy vẫn lưu nguyên để tương thích client cũ, không nạp trong giao diện v1.5.
- D05 52 nhóm, 153/156 câu luyện; 4 patch R13 đã áp dụng vào data riêng, 3 câu có khả năng nhiều đáp án hợp nghĩa giữ ngoài runtime. 52 đề tự đặt câu. D06 13 nhóm, 39 chẩn đoán +13 viết lại, 2 patch pure-VI. 19 HOLD có ID/câu/pinyin/Vi/lý do trong hold_for_native_review.tsv ngoài dist. Không gắn native_reviewed:true. L2 text-only; không tạo audio, không reuse MP3.
- Khu Luyện bổ trợ tự chọn trên Học và Nói & Viết, vẫn đúng bốn tab. Nháp L2 giữ trong phiên trang (đổi tab app được), không lưu FSRS hoặc localStorage. Không thêm review hoặc thay phase timer.
- Raw baseline/after 46/47 mỗi lần, duy nhất v14/preserve.py lỗi hash P1 đã được chủ duyệt. So lại 512 fingerprint chỉ dist/audio/ctx_x_film_radio_011_l03.mp3 đúng new SHA c3300cec72d7f0154d34cef94c6a6a6850e3bcae75e9e7e27d8c2d911ab7734d. Không sửa baseline/test cũ.
- Test dữ liệu v1.5 PASS, 1.312 audio D02 SHA/map exact, 616 original exact, giữ catalog/FSRS boot/vendor/77 bài và cả nguồn D02/D05/D06. Audio decode đã xác minh trước đây; bản này byte-identical.
- Real Chromium 133 local: 4/4 config 390x844/1280x800 light/dark, 77 lesson routes /641 D02 links, 153 D05+52 D06 exercise routes. 4/4 original browser, 86 blind first lines, D02 session/fallback PASS, old sticky Tra Hanzii center hit-test 4/4. 0 UI console/page errors/overflow, no hidden HOLD, retains old D02 hold drafts in backup, no extra review/lost write draft. UI and test evidence under qa.
- Revision 210b657ce899, stamp idempotent. Chỉ public khi save/deploy đúng project và smoke live pass.

## Public
- Site 23 v1.5: release 7657b8b5e5df4e198cad3036ba6417eb6c97088e, deploy appgdep_6b378855ba508191ab3b5b20f5c8771a succeeded, cùng URL công khai.
- 4/4 Chrome live trên profile riêng, cả 4 tab, D05 chọn, D06 chẩn đoán/viết lại, nháp đổi màn hình, HOLD ẩn, D02 nghe/đọc/backup, không lỗi console/tràn ngang, không thêm review. Public SHA exact 9 files, 4 HTTP MP3 mapped play smoke.
