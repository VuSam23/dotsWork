# WORK_MAP.md — Bản đồ điều phối Hanzi Lab (Codex ↔ Dot)

> **Tệp nguồn duy nhất** để cả Codex lẫn Dot đọc trước mỗi lượt làm việc, tránh sửa chồng chéo, tránh mất dữ liệu người học và giữ bản đang học ổn định.

> **Cập nhật gần nhất:** 2027-01-01 · **Bản đang chạy thật:** `v1.5` (`Site 23`, commit `7657b8b`) · **URL:** `https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site`

---

## 1. Phân vai & Nhánh (KHÔNG ĐƯỢC VI PHẠM)

| Tác nhân | Nhánh sở hữu | Vai trò | Quyền xuất bản (deploy) | Cấm tuyệt đối |
| :--- | :--- | :--- | :--- | :--- |
| **Codex** | `main` | Giữ bản học thật ổn định (`v1.4.1`), vá lỗi khẩn (`P0`), rà diff & cherry-pick theo đợt từ `auto`, chạy full test & phát hành | **CÓ** (khi chủ dự án yêu cầu hoặc vá P0) | Không sửa trực tiếp trên `auto`; không merge mù toàn bộ `auto` |
| **Dot** (automation 30p/vòng) | `auto` | Xưởng kiểm định & làm dữ liệu bổ trợ: rà đoạn đọc, bài tập cuối bài, đáp án nhiễu, 45 âm Hán-Việt; xuất patch/overlay tách rời | **KHÔNG** (cấm deploy lên URL công khai) | Không sửa đè `main`; không tự thêm tính năng UI/CSS/FSRS mới |
| **Chủ dự án** | — | Học thật 14–30 ngày (từ Bài 1), tạo lại 1 MP3 trên máy Windows khi rảnh, duyệt gộp theo đợt 1–2 tuần/lần | Quyết định cuối | — |

**Quy tắc cập nhật chính file `WORK_MAP.md`:**
- Codex chỉ cập nhật cột/mục của `main`, trạng thái phát hành và bảng **Đã gộp (Cherry-pick log)**.
- Dot chỉ ghi vào mục **Nhật ký `auto` / Sẵn sàng gộp** (không sửa bảng khóa dữ liệu hay quy tắc nhánh).
- Khi `auto` cần đọc bản mới nhất: `git fetch origin` và chỉ **đọc** `origin/main:WORK_MAP.md`, không ghi đè mất lịch sử bên kia.

---

## 2. Vùng file & Quyền sở hữu

| Đường dẫn | Chủ sở hữu | Quy định sửa |
| :--- | :--- | :--- |
| `dist/app.js`, `dist/style.css`, `dist/v13.css`, `dist/index.html` | `Codex` (`main`) | Dot **không sửa** trực tiếp (dễ conflict UI/logic cốt lõi) |
| `dist/library.js` | `Codex` (`main`) | **P0 sao lưu** đã phát hành trên `main`. Đang đóng băng |
| `dist/course.js`, `dist/lesson.js`, `dist/book.js`, `dist/scheduler.js` | `Codex` (`main`) | Đóng băng cho vòng học 14–30 ngày |
| `dist/catalog.js` | **KHÓA** | Chỉ parse → sửa → serialize có kiểm chứng; không sửa tay/regex. Dot chỉ xuất overlay riêng |
| `dist/vendor-fsrs-6.0.1.js`, `dist/fsrs-boot.js` | **KHÓA** | Cấm sửa. Giữ `FSRS-7`, `desiredRetention: 0.90` |
| `dist/audio/` (506 MP3), `dist/media/` (110 MP3) | **KHÓA** | Tổng **616 MP3**. Không đổi chữ câu Trung đã có MP3 mà không ghi vào `regen_audio_queue.json` |
| `v13/preserve.py`, `v13/baseline.json`, `v14/preserve.py`, `v14/baseline131.json` | **KHÓA** | Cấm nới assertion, cấm sửa baseline |
| `auto_lab/` (hoặc `course14/patches/`, `v15/*.json`, `v15/*.tsv`) | `Dot` (`auto`) | Nơi Dot xuất đề xuất, bảng sửa lỗi, overlay dữ liệu tách rời để dễ gộp |
| `needs_native_review.md`, `language_review.md` | **Cả hai (chỉ nối thêm)** | Mọi ngữ liệu AI tự viết bắt buộc `native_reviewed: false` |
| `regen_audio_queue.json`, `dist/pending_audio.js` | **Chung (đồng bộ)** | Hiện có **1 mục chờ tạo lại** (`ctx_x_film_radio_011_l03`) |

---

## 3. Khóa `localStorage` bắt buộc bảo toàn (KHÔNG ĐỔI TÊN / KHÔNG XÓA)

| Khóa | Mục đích | Đã có trong Sao lưu JSON hiện tại? |
| :--- | :--- | :--- |
| `hanzi-lab:study` | Hồ sơ FSRS-7, lịch ôn, kết quả nghe/dịch, dấu trang, cài đặt | **Có** (*Xuất hồ sơ*) |
| `hanzi-lab:session-v11` | Trạng thái phiên học & nháp ngữ cảnh | **Một phần** (xem `dist/library.js`) |
| `hanzi-lab:micro-grammar:v1` | Tiến độ nhóm nhỏ ngữ pháp | **Có** (*Xuất tiến độ nhóm nhỏ*) |
| `hanzi-lab:writing-drafts:v1` | Nháp viết luyện tập | **Có** (*Xuất nháp & mục đã xem*) |
| `hanzi-lab:audio-speed:v13` | Tốc độ đọc âm thanh | Thiết bị cục bộ |
| `hanzi-lab:theme`, `hanzi-lab:effects` | Giao diện sáng/tối, âm phản hồi | Thiết bị cục bộ |
| `hanzi-lab:course-v14` | **Tiến độ 77 bài (`done`, `index`, `skipped`/"Đã biết")** | **Có** · *Xuất nháp & mục đã xem* → `course` |
| `hanzi-lab:course-v14:<pack_id>` | **Nháp điền từ và viết cuối bài** (tối đa 77 khóa con) | **Có** · *Xuất nháp & mục đã xem* → `courseDrafts[pack_id]` (`blank`, `write`) |

---

## 4. Trạng thái hiện tại & Hàng đợi công việc

### A. Nhánh `main` — Codex phụ trách
- [x] **v1.5 PUBLIC · Site 23 · `7657b8b5e5df4e198cad3036ba6417eb6c97088e`** · [Mở Hanzi Lab](https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site). Chủ cho phép phát hành học liệu đã gộp. D05 52 nhóm /153 câu (3 HOLD do nhiều đáp án khả dĩ); D06 13 nhóm/39 chẩn đoán/13 viết lại gồm 5 nhóm gốc +8 thẻ mới. Khu Luyện bổ trợ tự chọn từ Học/Nói & Viết, không thêm tab, chưa có audio riêng, chỉ tự đối chiếu. 656 D02 nguồn và 1.312 MP3 giữ nguyên, 641 hiển thị (15 QA gián tiếp ẩn, 嗯 vẫn HOLD); 19 HOLD trong hold_for_native_review.tsv ngoài dist, native_reviewed:false. D02 nháp HOLD vẫn sao lưu/khôi phục. Raw 46/47 trước/sau đúng P1; 512 khóa xác minh, 616 MP3 cũ nguyên; 4/4 mới+cũ+sticky local, 77 routes, 153+52 luyện, 4/4 live smoke PASS, không overflow/console hoặc review giả. Revision `210b657ce899`, các asset public SHA khớp. Giữ nguyên FSRS/catalog/localStorage/auto/auto-depth. Release QA dưới release15/qa.
- [x] **Luồng 2 — rà độc lập snapshot R13 5283163, gộp tư liệu, không deploy** (Dot, 01/01 17:49 ICT): commit nội dung `95c6148`, 57 mẫu/208 (seed 202701011742) + toàn bộ 32 mục mới và 2 patch D06, tổng 90 ID (84 PASS, 6 FIXED, 0 HOLD/REJECT); thêm 24 chẩn đoán +8 viết lại, 6 patch tách rời; tổng D06 39/13, 17/53 thẻ thiếu trọng tâm có proposal. Rà overlap D02 đủ 657 ID: 36 nhóm/49 ID chung, 27 nhóm cập nhật cờ, 0 câu trùng chính xác. 52 nhóm D05/156 câu gốc nguyên. 5 validator pinned PASS và validator main mới PASS; raw 46/47 trước/sau, đúng ngoại lệ P1 đã duyệt; dist/FSRS/MP3/D02 unchanged. Native false, chờ edge-tts, không tích hợp runtime. Báo cáo `auto_lab/D06_grammar_diag/L2_R13_independent_review.md`. Luồng 2 tiếp tục riêng.
- [x] **Bản công khai v1.4.7** · Site 22 · `dc61f8c0e5d3dd27b4bce52927207b5fe1498c2f` · Chủ yêu cầu tích hợp Luồng 1; Dot tiếp quản sau hạn mức Codex. Rà 657 ID: 344 PASS, 312 FIXED, 1 HOLD 嗯, 0 REJECT. 656 tình huống mới trong 76/77 bài, Tra nhanh/Tra cứu/Ngữ cảnh và tối đa 2 bài chuyển giao trong phiên 25 phút; 1.312/1.312 MP3 mới khớp nguồn/decode, 616 MP3 cũ nguyên từng byte. 46/47 hồi quy raw đúng ngoại lệ P1 bài 60, fixture lịch sử PASS, 9/9 UI, 77/77 route, 4/4 D02 local và 4/4 public, nháp/FSRS cũ nguyên. Giữ source 150 mục đã chốt; 95 nghĩa chỉ đề xuất/1 HOLD. Không gắn native_reviewed:true, không sửa catalog/FSRS/baseline, không merge Luồng 2.
- [x] Luồng 2 · D-05 và D-06 từ `aeb0f9b` trên nền `d5cd71c`. Chỉ gộp kho tư liệu. 52 nhóm dễ nhầm, 112 ID, 156 câu và 5 nhóm ngữ pháp với 15 chẩn đoán, 5 đề viết lại. Cả hai bộ chờ duyệt bản ngữ, D-05 chưa có audio. Bốn câu đảo nghĩa cần đối chiếu ý định đề bài khi chấm.
- [x] **Bản công khai v1.4.5** · Site 20 · `0c4a5e9a6e9c20e3525b0f58799775ec0365a9aa` · [Mở Hanzi Lab](https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site). Chủ yêu cầu thêm nút nghe từng lượt trong Toàn văn hội thoại: 486/486 mapped MP3, 77 gói, 4/4 Chromium, 2/2 web, nghe mù giữ kín, không đổi lượt đang học hay tạo review. Hồi quy raw 46/47 do ngoại lệ hash MP3 P1 đã duyệt; historical fixture PASS. Không đổi 616 MP3, dữ liệu, FSRS, localStorage hay auto.
- [x] **Bản công khai v1.4.6** · Site 21 · `27aa17bc8a0e50c1f7e5dcc16426c9ba4fca4c4c` · Chủ yêu cầu Tách âm sát kiểu Mandarin Bean. Pinyin 14px ngay trên Hán tự 24px/22px, gộp khoảng cách, dark bỏ nền ô, mobile 44×44. Bài 70 desktop từ 2 hàng còn 1, chiều cao token 67.84→45.56px; mobile 44px. 486/486 lượt × 2 viewport kiểm token và overflow PASS, 4/4 local + 4/4 public, tra nhanh/nghe mù PASS. 46/47 raw, chỉ ngoại lệ hash P1 đã duyệt; fixture PASS. Dữ liệu/616 MP3/FSRS/storage/auto nguyên.
- [x] **Bản vá UX15 v1.4.4** · Site 19 · `cf353e6904a30cb753d6523607ce2eeffe46c2b9` · [Mở Hanzi Lab](https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site). Dot trực tiếp theo lệnh chủ; 5 nhóm UX15 commits 5e7cd4e, 16a1f68, ab177fa, bae43a7, b8eb3d4; 20/20 cấu hình nhóm, 9/9 UI, 77 draft PASS, hồi quy raw 46/47 (duy nhất fingerprint P1 được chủ duyệt, fixture cũ PASS), revision/hash khớp, smoke public 16/16 PASS, 0 lỗi console hoặc overflow. Giữ 616 MP3, 77 bài, 150 D02 và FSRS/localStorage, không merge/chạm auto.
- [x] **Bản Stitch v1.4.3** · Site 18 · `c9cf9d73c9679f39fcec859716014f2eca3fdaa9` · [Mở Hanzi Lab](https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site). Sprint 1 `aaf8bfe`, Sprint 2 `9dd419f`, Sprint 3 đã kiểm thử & xuất bản. Hồi quy raw 46/47, một hash P1 đã duyệt; fixture lịch sử PASS; 4 cấu hình, 9 UI, 77 nháp, 486 lượt nghe mù, 0 console/overflow. 616 MP3, FSRS, catalog, localStorage, 150 câu D-02 giữ nguyên. Không merge/chạm nhánh auto.
- [x] **Bản vá hiển thị v1.4.2** · Site 16 · `11ff8d395356aff69204412d26c0b4cec6f2f7b7` · [Mở Hanzi Lab](https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site). Ngày 01/01/2027 (giờ Việt Nam), phát hành bản vá hiển thị theo yêu cầu riêng của chủ dự án. Site 16 là snapshot trước bản sửa đúng 1 MP3 Site 17.
- Hội thoại có số lượt, chữ Hán, pinyin và nghĩa Việt. Các lựa chọn có nhãn chữ cái. Tra nhanh dùng chung ở ba nơi, ẩn chú thích lượng từ kỹ thuật khi hiển thị. Nghe hết câu mới chấm ý, ghép câu có hai khung đối chiếu, bỏ qua phần viết cần xác nhận khi chưa có câu tiếng Trung.
- Tiếp tục đóng băng tính năng. Dữ liệu D-02 150 câu vẫn tách riêng và chờ duyệt bản ngữ. Giữ lịch FSRS, định dạng sao lưu, 616 MP3 và khóa lưu cục bộ. P1 bài 60 đã sửa riêng Site 17 theo xác nhận chủ. Không gộp từ `auto`.
- [x] `v1.4` (`Site 14`, `f54ffef`) đã xuất bản: 77 bài phủ 1.000 ID HSK 4, đoạn đọc 108–155 chữ, 4 bài tập cuối bài, 45 âm Hán-Việt dẫn nguồn `hvdic.thivien.net`, `dist/hsk` còn `13,73 MB`, `47/47` regression OK.
- [x] **P0 sao lưu đã phát hành** · `v1.4.1` (`Site 15`, `b2a2dc7`). `hanzi_lab_practice_backup.json` phiên bản 1 có thêm `course` và `courseDrafts`. Tệp cũ vẫn nhập được. Gộp các bài đã xong và từ “Đã biết”, ưu tiên bài đang học trên máy nhận và chỉ bổ sung các ô nháp còn trống. Định dạng `learner_state.json` giữ nguyên.
- **Trước khi đổi thiết bị**, xuất lại *Xuất hồ sơ* và *Xuất nháp & mục đã xem* trên máy cũ bằng v1.4.1. Nếu học nhóm ngữ pháp nhỏ, xuất thêm *Xuất tiến độ nhóm nhỏ*. Bản sao lưu tạo trước v1.4.1 không chứa tiến độ bài học. Kiểm tra dữ liệu trên máy mới trước khi xóa bản cũ.
- **Điều phối** · Dùng bản `work_map.md` mới nhất trong Library để cập nhật phần của mình. `WORK_MAP.md` trên `main` là bản chụp tại lần đồng bộ của Codex. Chỉ rà và chọn từng thay đổi từ `auto` khi chủ dự án yêu cầu gộp theo đợt. Chạy lại toàn bộ kiểm thử trước khi phát hành.
- [x] **P1 — Audio bài 60 đã phát hành sau xác nhận chủ 04:38:** Site 17, `f40d9c3`, cùng URL, đúng 1 MP3 `ctx_x_film_radio_011_l03` Yunxi Neural (câu hiệu lực 第二天我收听了一个节目，听众都在谈论这部电视剧里的人物。). Public SHA256 `c3300cec72d7f0154d34cef94c6a6a6850e3bcae75e9e7e27d8c2d911ab7734d` khớp. 615 MP3 còn lại, FSRS, catalog, progress và baseline nguyên; pending rỗng, regen queue giữ nguồn hiệu lực để tái tạo. 46/47 raw; hash cũ đúng 1 MP3 ngoại lệ được chủ xác nhận, không sửa test. Native_reviewed:false. ZIP nguồn xuất bản ở Library `Hanzi_Lab_v1.4.2_P1_published_source.zip`.
- [x] **Đã bật đóng băng tính năng ở v1.4.1** · Duy trì trong 14–30 ngày học thật. Không tự mở v1.5.
- **Đồng bộ tư liệu theo yêu cầu chủ dự án 02:49 ICT 01/01:** kho `auto_lab/` đến vòng 29 được lưu riêng trên main sau kiểm, không áp dụng vào catalog hoặc web. 47/47 hồi quy, 24/24 bài mẫu Chromium, course/backup 2 viewport PASS; mọi ứng viên vẫn native_reviewed:false.

- Đã chốt D-02 lô 01–03 trong kho tư liệu. 150 ID riêng biệt, 6 bản dịch Việt, 10 câu đáp gián tiếp ưu tiên duyệt và 11 ghi chú cách dùng chữ.

### B. Nhánh `auto` — Dot phụ trách (30p/vòng, không deploy)
- **Mục đang làm:** Vòng 38 GREEN L-100D ngày 31–33/100, Phase 1 đã dừng chờ chủ xác nhận. 32 bài, 719/719 due, 1.081 rating giả lập, 156 RNG fail; D:+1 P2 U:+0, 5 ref_existing, tổng 6 P2, 41 ref_existing. Backup ngày33 33/33 khóa, FSRS byte-identical. Auto commit `82a14fe`; không chạy ngày34 trước ACK. Public Site21 v1.4.6 độc lập. D02 200/657 tạm giữ.
- **Sẵn sàng để Codex cherry-pick:** `7e118c1 | P0 ứng viên độc lập | dist/library.js + 2 test | 47/47 + 77 khóa/154 trường + 390×844 & 1280×800 | không cần native review`. **Không cherry-pick trùng:** Codex đã xuất bản P0 riêng trên Site 15 (`b2a2dc7`) trong lúc Dot kiểm thử; schema trường tiến độ khác nhau, main dùng `course`, ứng viên auto dùng `courseProgress`. Chỉ lưu đối chiếu. Đã xác minh dữ liệu catalog/corrections/audio map giống từng byte. Tệp `Hanzi_Lab_v1.4_P0_report.md`, `Hanzi_Lab_v1.4_P0.bundle`, `Hanzi_Lab_v1.4_P0_course_backup.patch` ở Library; không dùng ứng viên cho hồ sơ thật.
  - `fa05351 | bài 4–11: 41 đề xuất | auto_lab/round-14-lessons-04-11.json + báo cáo, test; nối needs_native_review.md | preserve + validator 5 fixture âm + Chrome 390 8/8 | native review: CÓ`. 14 sửa trường hiện có nên xem trước; 24 overlay chờ loader/Codex duyệt; 3 câu có MP3 giữ lại. Không áp dụng tự động, không gộp runtime P0 trùng.
  - `98e567d | bài 12–19: 44 đề xuất | auto_lab/round-15-lessons-12-19.json + báo cáo/test; nối needs_native_review.md | preserve + validator 7 fixture âm + Chrome 390 8/8 | native review: CÓ`. 17 trường hiện có (ưu tiên bài sân bay Q1/Q2, thể thao Q1/Q2 và nghĩa 操场), 24 overlay chờ tích hợp/duyệt, 3 câu audio giữ lại. Không áp dụng tự động.
  - `5005537 | bài 20–27: 51 đề xuất | auto_lab/round-16-lessons-20-27.json + báo cáo; nối needs_native_review.md | preserve + validator 8 fixture âm + Chrome 390 8/8 | native review: CÓ`. 24 trường hiện có (ưu tiên nhiễu bài 22/23/27 và 5 nghĩa VI cơ bản/photocopy/sức khỏe), 24 overlay chờ duyệt, 3 hold audio. Không áp dụng tự động.
  - `5095f68 | bài 28–35: 48 đề xuất | auto_lab/round-17-lessons-28-35.json + báo cáo; nối needs_native_review.md | preserve + validator 8 fixture âm + Chrome 390 8/8 | native review: CÓ`. 21 trường hiện có (11 đọc, 8 reorder, 2 VI), 24 overlay, 3 hold audio. Bài 34 Q1: lượng hàng tăng không chứng minh số đơn tăng; giữ khóa, cần duyệt. Không áp dụng tự động.
  - `0cc0563 | bài 36–43: 51 đề xuất | auto_lab/round-18-lessons-36-43.json + báo cáo; nối needs_native_review.md | preserve + validator 8 fixture âm + Chrome 390 8/8 | native review: CÓ`. 25 trường hiện có (12 đọc, 8 reorder, 5 VI), 24 overlay, 2 hold audio. Q2 bài 38 suy luận báo số người; Q1 bài 39 cách diễn đạt khóa cần duyệt. Không áp dụng tự động.
  - `bee0d0e | bài 44–51: 52 đề xuất | auto_lab/round-19-lessons-44-51.json + báo cáo; nối needs_native_review.md | preserve + validator 8 fixture âm + Chrome 390 8/8 | native review: CÓ`. 25 trường hiện có (12 đọc, 8 reorder, 5 VI), 24 overlay, 3 hold audio. Bài 50 mất nghĩa khoảng của 左右 ở VI; bài 49 Q2 trước quá dễ đoán. Không áp dụng tự động.
  - `f8a3b2f | bài 52–59: 55 đề xuất | auto_lab/round-20-lessons-52-59.json + báo cáo; nối needs_native_review.md | preserve + validator 8 fixture âm + Chrome 390 8/8 | native review: CÓ`. 28 trường hiện có (14 đọc, 8 reorder, 6 VI), 24 overlay, 3 hold audio. Bài 57 Q2 cần phân biệt suy luận; bài 58 分开时 dịch tạm biệt chứ không kết thúc tình cảm. Không áp dụng tự động.
  - `a41c916 | D-01 kiểm kê 1.000 ID/77 gói, 657 singleton | auto_lab/D01-vocab-reuse-inventory.json/.tsv + D01-report.md, batch-14-21-handoff.md | preserve, kiểm độc lập 1000/1000, 77/77, 8 fixture lỗi, 7 validator lô cũ PASS | native review: cần ở xếp hạng và nghĩa, không có câu mới`. D-01 data-only có thể đưa vào dự án chính; không runtime, không gộp P0 trùng.
  - `968dc97 | bài 60–67: 44 đề xuất | auto_lab/round-22-lessons-60-67.json + báo cáo; nối needs_native_review.md | preserve + validator 8 fixture âm + Chrome 390 8/8 | native review: CÓ`. 20 trường hiện có (10 đọc, 8 reorder, 2 VI), 24 overlay, 0 hold audio. P0 bài 60 l04 男演员 ≠ nhân vật chính; không chạm P1 l03. Không áp dụng tự động.
  - `4405d5c | bài 68–75: 44 đề xuất | auto_lab/round-23-lessons-68-75.json + báo cáo; nối needs_native_review.md | preserve + validator 8 fixture âm + Chrome 390 8/8 | native review: CÓ`. 20 trường hiện có (10 đọc, 8 reorder, 2 VI), 24 overlay, 0 hold audio. Bài 69 Q1 khóa lộ, bài 71 Q2 nhiễu phi thực tế, bài 68 và 74 VI dễ hiểu sai. Không áp dụng tự động.
  - `05324cb | bài 76–77, mốc 74/74: 441 đề xuất | auto_lab/round-24-lessons-76-77.json, milestone-74-handoff.md | preserve + 10 validator + 8 fixture âm + Chrome 390 2/2 PASS | native review: CÓ`. 199 trường hiện có, 222 overlay, 20 hold; lọc P0 vòng tiếp, không merge nguyên lô.
  - `72cd813 | lọc P0: 21 mục | auto_lab/priority_fixes.md | preserve + kiểm chính xác 21 dòng/10 validators PASS | native review: CÓ`. 5 nghĩa rõ, 7 khóa/nghĩa cần xác nhận, 9 nhiễu lộ. Codex duyệt từng mục, không gộp hàng loạt.
  - `c4c1216 | D-03 94 thẻ ↔ 95 hàng, 0 thiếu/trùng | auto_lab/D03-grammar-crosswalk.json/.tsv + D03-report.md | PDF 95/95 + validator 6 fixture âm + preserve PASS | native review: CÓ`. 1 thẻ gộp 264+265, 41/94 thẻ gắn mục tiêu bài. Chỉ dữ liệu tham chiếu.
  - `ad80cd5 | D-04 77 bài ↔ 30 nhiệm vụ | auto_lab/D04-task-map.json, D04-lesson-map.tsv, D04-task-coverage.tsv, D04-report.md | PDF 30/30 + 162 liên kết/7 fixture âm + preserve PASS | native review: CÓ`. 20 có bài chính, 2 chỉ phụ, 8 thiếu trực tiếp; dùng định hướng D-02.
  - `36ec2ec | D-02 lô 01: 50/657, 3 VI + 1 hold | auto_lab/D02-batch-01.json/.tsv, D02-pending-vi-ledger.json, D02-batch-01-report.md | 50 ID + 7 fixture âm + 100 pinyin heuristic + preserve PASS | native review: CÓ`. 25/15/10; không gán audio.
  - `e5a12f8 | D-02 lô 02: 100/657, thêm 10 đối chiếu VI | auto_lab/D02-batch-02.json/.tsv, ledger, report, batch-22-29-handoff.md | 100 ID + 7 fixture âm + 100 pinyin heuristic + preserve PASS | native review: CÓ`. 25/15/10; 13 đề xuất/1 hold/82 chưa kiểm; tổng kết 8 vòng.
  - `97d1f46 | D-02 lô 03: 150/657, thêm 9 đối chiếu VI | auto_lab/D02-batch-03.json/.tsv, ledger, report | 150 ID + 7 fixture âm + 100 pinyin heuristic + preserve PASS | native review: CÓ`. 25/15/10; 22 đề xuất/1 hold/73 chưa kiểm; âm 熟悉/受不了 cần xác nhận khinh thanh.
  - `5108fac | D-02 lô 04: 200/657, 14 VI đối chiếu | auto_lab/D02-batch-04.json/.tsv, ledger, report | 200 ID + 9 fixture âm + 100 pinyin heuristic + preserve PASS | native review: CÓ`. 25/15/10; 36 đề xuất/1 hold/59 chưa kiểm; 4 nhãn cách dùng chữ. Codex chỉ lấy lô 04 và cập nhật ledger, giữ nguyên lô 01–03 đã chốt trên main.
- **L-100D v2 (chủ dự án 04:00 ngày 01/01):** 100 ngày mô phỏng cách ly browser, 5 ngày/vòng, 3 đợt; 30 phút/vòng. Không tạo review thật, không chạm dist/main. Đến 33/67 phải PAUSE automation chờ xác nhận; 100 kết thúc. Hàng đợi dữ liệu bên dưới tạm giữ nguyên.
  | Commit | Phạm vi | File xuất | Lỗi mới | Trạng thái |
  | :--- | :--- | :--- | :--- | :--- |
  | `fb4960e` | L-100D ngày 1–5 | auto_lab/learner_sim_100d/plan.md, daily_log.jsonl, issues_data.tsv, issues_ui.tsv, round-32-day-001-005.md, evidence | D:+1 (P2), U:+0, 3 ref_existing | phase 1 in-progress; Playwright, preserve PASS |
  | `942efaa` | L-100D ngày 6–10 | auto_lab/learner_sim_100d/daily_log.jsonl, issues_data.tsv, round-33-day-006-010.md, evidence | D:+1 (P2), U:+0, 7 ref_existing | phase 1 in-progress; 2 desktop/3 mobile, Playwright, preserve PASS |
  | `1d316b1` | L-100D ngày 11–15 | auto_lab/learner_sim_100d/daily_log.jsonl, issues_data.tsv, round-34-day-011-015.md, evidence | D:+1 (P2), U:+0, 5 ref_existing | phase 1 in-progress; Playwright, rest 12–13, bù14, preserve PASS |
  | `386d105` | L-100D ngày 16–20 | auto_lab/learner_sim_100d/daily_log.jsonl, issues_data.tsv, round-35-day-016-020.md, evidence | D:+1 (P2), U:+0, 6 ref_existing | phase 1 in-progress; Playwright, preserve PASS |
  | `47b9697` | L-100D ngày 21–25 | auto_lab/learner_sim_100d/daily_log.jsonl, issues_data.tsv, round-36-day-021-025.md, evidence | D:+1 (P2), U:+0, 7 ref_existing | phase 1 in-progress; Playwright, preserve PASS |
  | `8ef7156` | L-100D ngày 26–30 | auto_lab/learner_sim_100d/daily_log.jsonl, issues_data.tsv, round-37-day-026-030.md, evidence | D:+0 U:+0, 8 ref_existing | phase 1 in-progress; Playwright, preserve PASS |
  | `82a14fe` | L-100D ngày 31–33 | auto_lab/learner_sim_100d/phase_01_summary.md, daily_log.jsonl, issues_data.tsv, evidence | D:+1 (P2), U:+0, 5 ref_existing; 33/33 backup | phase 1 awaiting-ack; Playwright, preserve PASS; automation paused |
- **Hàng đợi D-02/D-05/D-06 tạm giữ** theo lệnh 04:00, không tiếp tục cho tới khi chủ dự án yêu cầu. Lô 01–03 đã chốt trên main; không chép đè.
- **Ưu tiên cũ trên `auto` (chủ dự án 23:03, tạm dừng):**
  1. [x] Hoàn thành 74/74 bài (4–77). P1 audio bài 60 của chủ/Codex, không chạm.
  2. [x] `auto_lab/priority_fixes.md`: chỉ lỗi P0 sai/thiếu căn cứ đáp án, nghĩa VI sai, nhiễu quá lộ; không trau chuốt văn phong.
  3. [x] D-01 đã GREEN a41c916, 1.000 ID/77 gói, 657 singleton; dùng lại.
  4. [x] D-03 đối chiếu 94 thẻ với đề cương/95 mục tra cứu; nguồn thật, chỗ không chắc giữ lại.
  5. [x] D-04 ánh xạ 77 bài ↔ 30 nhiệm vụ giao tiếp chuẩn.
  6. [ ] D-02 tình huống mới 657 từ ít lặp (200/657 đã hoàn thành), 50 từ/lô (25 đời thường/15 công việc/10 HSK, lô cuối số dư); kèm bù 96 nghĩa pending, chỉ đề xuất nguồn xác minh, không ghi đè.
  7. [ ] D-05 nhóm dễ nhầm, luyện phục hồi Leech 3 phút, không FSRS.
  8. [ ] D-06 chẩn đoán 5 mẫu ngữ pháp; không chấm sai máy móc.
- Nguồn phép đối chiếu (xác minh giấy phép, ghi src): OpenCidian/CVDICT cho 96 nghĩa pending, bezlant/hsk-3-vocabulary kiểm ID/pinyin/từ loại, Tatoeba chỉ văn bản tham khảo D-02, không audio. Cấm cào Hanzii/app thương mại. 45 Hán-Việt/9 corrections tạm treo, không tự mở việc văn phong.
- Báo mốc 74/74, priority_fixes.md, mỗi lô D-02 50 từ; Codex duyệt/gộp dữ liệu, giữ web v1.4.1. Không thay đổi mục A hoặc cherry-pick log.

---

## 5. Nhật ký bàn giao & Gộp (Cherry-pick Log)

| Ngày | Từ → Đến | Commit / Phạm vi | Trạng thái | Ghi chú kiểm thử |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-31 | Release `v1.4` → `main` | `f54ffef` (`Site 14`) | **Đã xuất bản** | `47/47` OK, `616` MP3 (`1` chờ regen bài 60), phát hiện thiếu backup `course-v14` |
| 2026-12-31 | P0 trực tiếp trên `main` | `b2a2dc7` (`Site 15`, v1.4.1) | **Đã xuất bản** | 47/47 hồi quy đạt. Kiểm tra lại 77 nháp ở 390×844 và 1280×800 đạt, giữ bản xung đột và nguyên từng byte hồ sơ FSRS. |
| 2026-12-31 | `auto` → `main` | `7e118c1` · P0 độc lập | **Không gộp** | P0 đã xử lý trên `main`. Bản thử dùng `courseProgress`, bản chính dùng `course`. Không dùng bản thử cho hồ sơ thật. |
| 2027-01-01 | `auto` → `main` | `e5a12f8` · dữ liệu vòng 14–29 | **Gộp tư liệu, không deploy** | 74 bài/441 đề xuất, 21 P0, D01/D03/D04, D02 100/657; 47/47 hồi quy + 24/24 mẫu + backup; giữ mọi đề xuất tách riêng. |
| 2027-01-01 | `auto` → `main` | `97d1f46` · D02 vòng 30 | **Gộp tư liệu, không deploy** | 150/657 ID riêng, 75 đời thường, 45 công việc, 30 HSK. Đối chiếu thêm 9 nghĩa. Hai đề nghị sửa dịch trong D02-batch-03-review.tsv chờ duyệt. |
| 2027-01-01 | Chủ dự án → `main` | D02 lô 01–03 | Đã chốt bản dịch Việt | JSON/TSV khớp 150 mục. Site 15. |
| 2027-01-01 | Phát hành trực tiếp từ `main` | `11ff8d3` · v1.4.2 · Site 16 | **Đã xuất bản** | Nền `7999ef0`. 47/47 hồi quy, 9/9 bộ giao diện bổ sung, 77 bài và 486 lượt ở 390×844, 1280×800 sáng/tối. Kiểm tra bốn tab công khai đạt. Không đổi dữ liệu học. |
| 2027-01-01 | Phát hành trực tiếp từ `main` theo lệnh chủ | `f40d9c3` · v1.4.2 P1 audio · Site 17 | **Đã xuất bản** | Đúng 1 MP3 bài 60, public SHA khớp, 615 khác + FSRS/catalog/storage nguyên. 46/47 raw, kiểm hash cũ đúng 1 MP3 ngoại lệ đã được chủ chấp thuận; không nới gate. |
| 2027-01-01 | Phát hành từ `main` theo lệnh chủ | `c9cf9d7` · v1.4.3 · Site 18 | **Đã xuất bản** | Stitch 3 Sprint; 46/47 raw (hash P1 đã duyệt), giữ 616 MP3 và 692 file khóa; 9/9 UI, 4 cấu hình, 77 nháp; public 4 tab PASS. |
| 2027-01-01 | Phát hành trực tiếp từ `main` theo lệnh chủ | `cf353e6` · v1.4.4 · Site 19 | **Đã xuất bản** | 5 nhóm UX15; 20/20 case/view, 9/9 UI; raw 46/47, P1 hash ngoại lệ cũ đã duyệt; revision/hash khớp, smoke public 16/16 PASS, 0 lỗi console hoặc overflow. |
| 2027-01-01 | Vá nghe toàn văn trực tiếp từ `main` | `0c4a5e9` · v1.4.5 · Site 20 | **Đã xuất bản** | 486 nút theo lượt, audio map exact; 4/4 local, 2/2 public, 77 blind gates; raw 46/47 ngoại lệ P1 cũ, không sửa baseline. |
| 2027-01-01 | Vá Tách âm từ `main` | `27aa17b` · v1.4.6 · Site 21 | **Đã xuất bản** | CSS-only + cache stamp; 486/486 lượt × 2 viewport, 4/4 local, 4/4 public; không thay dữ liệu. |
| 2027-01-01 | `auto-depth` → `main` | `aeb0f9b` 56aeb9d | Gộp riêng 23 tệp, không phát hành | JSON/TSV khớp, 27 ca lỗi bị chặn. Hồi quy trước và sau 46/47, ngoại lệ cũ MP3 P1 bài 60. Không đổi dist. |
| 2027-01-01 | `auto` D02 9e03aa0 → `main` (chọn lọc) | `dc61f8c` · v1.4.7 · Site 22 | **Đã xuất bản** | 657 rà; 656 runtime, 1.312 MP3 thêm, 616 cũ nguyên; 46/47 chỉ P1, 9/9 UI, 4/4 public. 1 hold 嗯; native_reviewed:false. |
| 2027-01-01 | `auto-depth` R13 → `main` | `95c6148` · 8 thẻ D06 + 6 QA overlay + đối chiếu overlap D02 | Gộp kho tư liệu, không deploy | 57 mẫu + toàn bộ mục mới, 90 ID; raw 46/47 trước/sau chỉ P1; dist nguyên, native false. |
| 2027-01-01 | Phát hành từ `main` theo lệnh chủ | `7657b8b` · v1.5 · Site 23 | **Đã xuất bản** | 641 D02, 52 D05 nhóm/153 câu, D06 39+13; 19 HOLD, 1.312+616 MP3 exact; hồi quy 46/47 duy nhất P1, 4/4 local và live PASS. |
