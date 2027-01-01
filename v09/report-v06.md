# Hanzi Lab v0.6 — kiểm định FSRS và tải học 365 ngày

**KẾT LUẬN: GATE TỔNG FAIL. Giữ lịch v0.5 live; chưa triển khai prototype vào tiến độ học thật.** Một số cấu hình 85% qua 5/5 seed; mọi cấu hình 80% đều không đạt mốc 900 từ + 85 ngữ pháp trước ngày 270. Không hạ desiredRetention .90, tăng cap vượt 80, hay đổi tiêu chí sau khi chạy. Đây là mô phỏng kỹ thuật, không phải học thử thực tế.

## 1. Thư viện và nguồn dữ liệu

- Gói chính chủ ts-fsrs 6.0.1 (MIT), phụ thuộc srs-kit 1.0.1 (BSD-3-Clause), model FSRS-7, Node 24.24.0. Pin phiên bản và SHA512 npm trong package-lock.json; LICENSES/ giữ cả giấy phép. Nguồn: https://github.com/open-spaced-repetition/ts-fsrs và https://github.com/open-spaced-repetition/ts-fsrs/blob/main/packages/fsrs/README.md.
- DefaultScheduler version FSRS-7, desiredRetention .90 (runtime mọi grade .90), preset weights, enableShortTerm=true, learningSteps=[], relearningSteps=[], allowModelOverride=false, enableFuzz=false, maximumInterval=36500. Không phải toàn bộ mặc định: bỏ explicit minute steps cho ca học một lần/ngày, vẫn sử dụng memory short-term. Dùng official newCard/review, giữ nguyên card.dueAt (không tự viết/hạ công thức).
- Fail/Hint chưa tự nhớ=Again, Pass=Good. Mô phỏng chỉ Bernoulli đúng/sai 80/85%, không gán Hard/Easy giả.
- Source v0.5 đủ 1000 vocab HSK4 (904 matched + 96 AI-ready qua overlay), 94 grammar HSK4; 3 grammar HSK3 loại khỏi hàng đợi tự động. AI-ready không đồng nghĩa bản ngữ duyệt. Thứ tự v0.5 từ vựng theo SUBTLEX, chèn một grammar sau năm từ.
- Top300 rank≤1274 (67,01 lần/triệu; từ ranh 关键), top400 rank≤1676 (47,84/triệu; từ ranh 心情). 7 từ thiếu rank xếp cuối. SUBTLEX là tần suất chung, không suy ra độ quan trọng ngành nghề cá nhân.

## 2. Thiết kế và gate định nghĩa trước

- 365 ngày, một ca mỗi ngày, nghỉ ngày91–95; stress nghỉ ngày121–125. 5 seed (42,101,1729,2027,2026), 2 xác suất đúng 80/85%, cap lượt 35/60/80, cap mới 4/6/8; cap mới là ngưỡng tối đa, không phải tốc độ thật. Mọi lượt mới và ôn đều tính vào cap. Giả định người học tuân thủ, hoàn thành queue tới cap và chủ động khôi phục ≤3 kỹ năng tạm dừng/ngày. Không tính tải người học chủ động mở thêm HSK1–3.
- fixed-v05: actual Engine.queue/apply/release, lịch cố định 1–3–7–14–30–60–120 ngày, tất cả hai kỹ năng. Candidate selective: top300/400 + mọi grammar dùng hai kỹ năng ngay, từ còn lại mở nhận diện trước, production mở khi streak nhận diện 3 lần tự làm đúng liên tiếp và true due-last≥7 ngày; FSRS thêm stability dài hạn≥7 ngày. Một khi bật thì giữ mở, có tùy chọn bật thủ công nhưng không dùng opt-in trong phép thử. Đây là mở khóa kỹ năng, KHÔNG phải thành thạo. Mọi protocol giữ leech 4 sai liên tiếp hoặc ≥3/6, khôi phục tối đa3/ngày.
- Candidate dùng lại Engine.apply/check/release/parse bookkeeping; FSRS chính thức luôn override interval bằng dueAt, ký ức độc lập mỗi kỹ năng. Khôi phục chỉ đổi effective due app, không bịa FSRS card. Kiểm tra exact equivalence fixed-both candidate queue vs fixed-v05 Engine.queue cũ (seed42/85%/80/8) tất cả kết quả khớp.
- Gate: ≥900 vocab đã thử nhận diện và ≥85 grammar đã thử cả hai kỹ năng tới d270, theo mọi seed; đo d180, mốc mở không phải mastery. Sau nghỉ phải review mọi due lúc quay lại và đưa backlog active về ≤ trước nghỉ trong ≤10 ngày học. Backlog cuối ≤10, trung bình 30 ngày cuối ≤30 ngày trước +2; báo paused riêng. Không vượt cap lượt/cap mới/khôi phục. Không chấp nhận full gate nếu 80% fail.
- Mỗi ca đúng 12h UTC; giữ true dueAt intraday, thẻ đến hạn trong ngày sau phiên đợi phiên ngày sau. Bernoulli độc lập không phản ánh khả năng cá nhân, dự đoán R model và synthetic delayed recall không chứng minh retention thật.

## 3. Kết quả chính, ablation và stress

270 lần chính (3 protocol ×2p ×9 cấu hình ×5 seed), 60 ablation (fixed-priority300 và FSRS-both, cap80, 3 cap mới ×2p ×5 seed), 20 stress (top300/400 cap80/new8 ×2p ×5 seed). Tổng 350 lần không tính smoke và equivalence.

### Kết quả cap80/new8 (nghỉ ngày91–95)
| Chính sách | Đúng % | Cap lượt | Cap mới | Vocab d180 TB(min–max) | Vocab d270 TB(min–max) | Grammar both d270 min–max | Production d270 TB(min–max) | Bật production d270 TB | % production đã thử / vocab mở | % production bật / vocab mở | Ngày đạt 900+85 (365 ngày; số seed) | Đạt trước d270 | Hồi phục max | Due cuối max | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fixed-v05 | 80 | 80 | 8 | 446,4 (436–458) | 601,4 (576–623) | 94–94 | 601 (576–622) | 601,4 | 99,9 | 100 | — (0/5) | 0/5 | 8 | 32 | 0/5 |
| fixed-v05 | 85 | 80 | 8 | 559,2 (548–571) | 782,2 (769–800) | 94–94 | 782,2 (769–800) | 782,2 | 100 | 100 | 318–332 (5/5) | 0/5 | 8 | 10 | 0/5 |
| fsrs-priority300 | 80 | 80 | 8 | 462 (435–491) | 575 (550–607) | 94–94 | 539 (509–559) | 540 | 93,8 | 93,9 | — (0/5) | 0/5 | 10 | 7 | 0/5 |
| fsrs-priority300 | 85 | 80 | 8 | 726,4 (687–763) | 950,8 (923–981) | 94–94 | 880 (862–912) | 880 | 92,6 | 92,6 | 234–264 (5/5) | 5/5 | 7 | 0 | 5/5 |
| fsrs-priority400 | 80 | 80 | 8 | 472,8 (435–504) | 584,8 (543–610) | 94–94 | 537,6 (498–571) | 540 | 91,9 | 92,3 | — (0/5) | 0/5 | 9 | 6 | 0/5 |
| fsrs-priority400 | 85 | 80 | 8 | 716,8 (681–749) | 953,8 (919–1000) | 94–94 | 884,2 (858–938) | 886,6 | 92,7 | 93 | 225–262 (5/5) | 5/5 | 7 | 0 | 5/5 |
| fixed-priority300 | 80 | 80 | 8 | 450 (440–455) | 607,8 (592–634) | 94–94 | 597,6 (578–618) | 598,4 | 98,3 | 98,5 | — (0/5) | 0/5 | 8 | 21 | 0/5 |
| fixed-priority300 | 85 | 80 | 8 | 564 (560–573) | 776,8 (762–790) | 94–94 | 765,4 (758–771) | 768,2 | 98,5 | 98,9 | 319–333 (5/5) | 0/5 | 8 | 16 | 0/5 |
| fsrs-both | 80 | 80 | 8 | 448,4 (430–471) | 566,8 (539–598) | 94–94 | 566,2 (539–597) | 566,8 | 99,9 | 100 | — (0/5) | 0/5 | 9 | 12 | 0/5 |
| fsrs-both | 85 | 80 | 8 | 704,4 (671–730) | 936 (900–997) | 94–94 | 935,2 (899–996) | 936 | 99,9 | 100 | 235–267 (5/5) | 5/5 | 7 | 0 | 5/5 |

85%: fixed-v05 TB782,2 vocab tới d270, 0/5 gate. FSRS-both TB936 vocab và 935,2 production, 5/5 gate ngày235–267. FSRS-top300 TB950,8 vocab (+14,8 so với FSRS-both), nhưng 880 production (−55,2), 5/5 gate ngày234–264. FSRS-top400 TB953,8 vocab và 884,2 production, 5/5 gate ngày225–262. Phần lớn cải thiện scheduling đến từ FSRS; tiering đổi tốc độ mở thêm nhỏ lấy giảm production exposure, vì vậy KHÔNG kết luận tiering tốt hơn khi ưu tiên học sâu.
80%: cap80/new8 FSRS-both TB566,8 vocab; top300 TB575; top400 TB584,8. Không seed đạt mốc 900+85. Mọi cấu hình p80 trong ma trận chính fail, nên full gate fail.

### Stress nghỉ ngày121–125
| Chính sách | Đúng % | Cap lượt | Cap mới | Vocab d180 TB(min–max) | Vocab d270 TB(min–max) | Grammar both d270 min–max | Production d270 TB(min–max) | Bật production d270 TB | % production đã thử / vocab mở | % production bật / vocab mở | Ngày đạt 900+85 (365 ngày; số seed) | Đạt trước d270 | Hồi phục max | Due cuối max | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fsrs-priority300 | 80 | 80 | 8 | 456,4 (428–484) | 576,8 (554–598) | 94–94 | 527,4 (495–555) | 529,4 | 91,4 | 91,8 | — (0/5) | 0/5 | 7 | 11 | 0/5 |
| fsrs-priority300 | 85 | 80 | 8 | 740,6 (721–779) | 969 (940–1000) | 94–94 | 879,4 (854–941) | 885,4 | 90,8 | 91,4 | 222–254 (5/5) | 5/5 | 10 | 0 | 5/5 |
| fsrs-priority400 | 80 | 80 | 8 | 465,6 (441–487) | 576,2 (542–623) | 94–94 | 529,6 (498–569) | 533,8 | 92 | 92,7 | — (0/5) | 0/5 | 9 | 13 | 0/5 |
| fsrs-priority400 | 85 | 80 | 8 | 738,8 (703–772) | 976,4 (944–1000) | 94–94 | 883,6 (848–936) | 889,4 | 90,5 | 91,1 | 225–255 (5/5) | 5/5 | 8 | 0 | 5/5 |

85% top300 vẫn 5/5 ngày222–254, hồi phục 7–10 ngày; top400 5/5 ngày225–255, hồi phục 6–8 ngày. 80% cả hai vẫn 0/5.

## 4. Proxy chất lượng (cap80/new8)

| Chính sách | p% | Production thử d270 TB | Production bật d270 TB | Vocab nghe có pass sau ≥7 ngày d270 TB | Vocab nghe delayed-pass gần nhất d270 TB | Grammar pass delayed cả 2 skills TB | Synthetic delayed-pass % min–max | R model trước review TB% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| fixed-v05 | 80 | 601 | 601,4 | 578,4 | 538,4 | 94 | 79,3–80,8 | — |
| fixed-v05 | 85 | 782,2 | 782,2 | 754,2 | 719,8 | 94 | 84,7–85,5 | — |
| fsrs-priority300 | 80 | 539 | 540 | 532,4 | 483,8 | 92,8 | 79,6–81 | 84,8 |
| fsrs-priority300 | 85 | 880 | 880 | 870 | 830,4 | 94 | 84,8–85,3 | 86,4 |
| fsrs-priority400 | 80 | 537,6 | 540 | 535 | 488,8 | 92,4 | 79,7–80,9 | 84,7 |
| fsrs-priority400 | 85 | 884,2 | 886,6 | 877,6 | 839,6 | 94 | 84,7–85,5 | 86,4 |
| fixed-priority300 | 80 | 597,6 | 598,4 | 585,2 | 547,4 | 94 | 79,8–80,8 | — |
| fixed-priority300 | 85 | 765,4 | 768,2 | 749,4 | 713,2 | 94 | 84,7–85,5 | — |
| fsrs-both | 80 | 566,2 | 566,8 | 512,2 | 467,8 | 92 | 79,5–80,5 | 84,8 |
| fsrs-both | 85 | 935,2 | 936 | 854,6 | 814,2 | 94 | 84,8–85,4 | 86,4 |

R model trước review khoảng 85–86% dù desiredRetention config .90: ca hằng ngày, cap, ngày nghỉ và p synthetic độc lập có thể khác mô hình. Không diễn giải thành người học nhớ 90% hoặc thuật toán kém. Delayed proxy đếm synthetic pass sau ≥7 ngày, chưa chứng minh người dùng nhớ thật.

## 5. Ma trận chính đầy đủ

| Chính sách | Đúng % | Cap lượt | Cap mới | Vocab d180 TB(min–max) | Vocab d270 TB(min–max) | Grammar both d270 min–max | Production d270 TB(min–max) | Bật production d270 TB | % production đã thử / vocab mở | % production bật / vocab mở | Ngày đạt 900+85 (365 ngày; số seed) | Đạt trước d270 | Hồi phục max | Due cuối max | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fixed-v05 | 80 | 35 | 4 | 199,2 (194–205) | 258,2 (251–273) | 50–54 | 257,6 (250–272) | 258,2 | 99,8 | 100 | — (0/5) | 0/5 | 11 | 14 | 0/5 |
| fixed-v05 | 80 | 35 | 6 | 200,2 (195–205) | 257,8 (248–268) | 49–53 | 257,6 (248–267) | 257,8 | 99,9 | 100 | — (0/5) | 0/5 | 7 | 26 | 0/5 |
| fixed-v05 | 80 | 35 | 8 | 202,4 (196–214) | 260,2 (252–279) | 50–55 | 259,8 (251–278) | 260,2 | 99,8 | 100 | — (0/5) | 0/5 | 12 | 12 | 0/5 |
| fixed-v05 | 80 | 60 | 4 | 327,6 (320–343) | 431,6 (418–451) | 83–90 | 431 (417–450) | 431,6 | 99,9 | 100 | — (0/5) | 0/5 | 8 | 15 | 0/5 |
| fixed-v05 | 80 | 60 | 6 | 337,4 (329–355) | 438,2 (429–450) | 85–89 | 437,6 (429–449) | 438,2 | 99,9 | 100 | — (0/5) | 0/5 | 10 | 20 | 0/5 |
| fixed-v05 | 80 | 60 | 8 | 338,8 (325–354) | 440,8 (427–465) | 85–93 | 440,6 (427–465) | 440,8 | 100 | 100 | — (0/5) | 0/5 | 9 | 5 | 0/5 |
| fixed-v05 | 80 | 80 | 4 | 418,8 (404–427) | 572,8 (545–588) | 94–94 | 572,6 (545–588) | 572,8 | 100 | 100 | — (0/5) | 0/5 | 7 | 6 | 0/5 |
| fixed-v05 | 80 | 80 | 6 | 439 (432–447) | 592,4 (579–604) | 94–94 | 592,4 (579–604) | 592,4 | 100 | 100 | — (0/5) | 0/5 | 7 | 18 | 0/5 |
| fixed-v05 | 80 | 80 | 8 | 446,4 (436–458) | 601,4 (576–623) | 94–94 | 601 (576–622) | 601,4 | 99,9 | 100 | — (0/5) | 0/5 | 8 | 32 | 0/5 |
| fixed-v05 | 85 | 35 | 4 | 237 (230–243) | 316 (307–327) | 61–65 | 315,8 (307–326) | 316 | 99,9 | 100 | — (0/5) | 0/5 | 7 | 14 | 0/5 |
| fixed-v05 | 85 | 35 | 6 | 243,8 (242–247) | 323,4 (318–335) | 63–66 | 323,2 (317–335) | 323,4 | 99,9 | 100 | — (0/5) | 0/5 | 10 | 16 | 0/5 |
| fixed-v05 | 85 | 35 | 8 | 245,2 (240–247) | 325,4 (320–339) | 63–67 | 324,8 (319–339) | 325,4 | 99,8 | 100 | — (0/5) | 0/5 | 8 | 9 | 0/5 |
| fixed-v05 | 85 | 60 | 4 | 388 (383–393) | 541,8 (537–551) | 94–94 | 541,6 (537–551) | 541,8 | 100 | 100 | — (0/5) | 0/5 | 7 | 9 | 0/5 |
| fixed-v05 | 85 | 60 | 6 | 405,4 (397–420) | 557,8 (554–563) | 94–94 | 557,6 (554–563) | 557,8 | 100 | 100 | — (0/5) | 0/5 | 7 | 10 | 0/5 |
| fixed-v05 | 85 | 60 | 8 | 412,8 (406–424) | 569,2 (560–583) | 94–94 | 569 (560–583) | 569,2 | 100 | 100 | — (0/5) | 0/5 | 8 | 7 | 0/5 |
| fixed-v05 | 85 | 80 | 4 | 484 (477–489) | 711,4 (700–734) | 94–94 | 711,4 (700–734) | 711,4 | 100 | 100 | 348–355 (4/5) | 0/5 | 6 | 8 | 0/5 |
| fixed-v05 | 85 | 80 | 6 | 542,2 (536–553) | 759,8 (751–771) | 94–94 | 759,8 (751–771) | 759,8 | 100 | 100 | 329–338 (5/5) | 0/5 | 7 | 24 | 0/5 |
| fixed-v05 | 85 | 80 | 8 | 559,2 (548–571) | 782,2 (769–800) | 94–94 | 782,2 (769–800) | 782,2 | 100 | 100 | 318–332 (5/5) | 0/5 | 8 | 10 | 0/5 |
| fsrs-priority300 | 80 | 35 | 4 | 200,2 (190–205) | 246,6 (239–263) | 47–52 | 246 (238–263) | 246,6 | 99,8 | 100 | — (0/5) | 0/5 | 15 | 20 | 0/5 |
| fsrs-priority300 | 80 | 35 | 6 | 202,6 (199–210) | 246,4 (240–261) | 47–52 | 246 (239–261) | 246,4 | 99,8 | 100 | — (0/5) | 0/5 | 11 | 17 | 0/5 |
| fsrs-priority300 | 80 | 35 | 8 | 205,4 (200–208) | 247,6 (236–264) | 47–52 | 247 (236–264) | 247,6 | 99,8 | 100 | — (0/5) | 0/5 | 7 | 12 | 0/5 |
| fsrs-priority300 | 80 | 60 | 4 | 336,2 (313–365) | 418 (405–440) | 80–87 | 390,4 (373–406) | 393,4 | 93,4 | 94,1 | — (0/5) | 0/5 | 6 | 17 | 0/5 |
| fsrs-priority300 | 80 | 60 | 6 | 347 (325–381) | 418 (383–456) | 76–91 | 394,2 (379–415) | 398 | 94,4 | 95,3 | — (0/5) | 0/5 | 6 | 16 | 0/5 |
| fsrs-priority300 | 80 | 60 | 8 | 355 (345–377) | 427 (392–455) | 78–90 | 398,4 (384–423) | 406,8 | 93,4 | 95,3 | — (0/5) | 0/5 | 9 | 30 | 0/5 |
| fsrs-priority300 | 80 | 80 | 4 | 430,8 (412–445) | 541,6 (516–604) | 94–94 | 504 (470–545) | 506,2 | 93,2 | 93,5 | — (0/5) | 0/5 | 6 | 6 | 0/5 |
| fsrs-priority300 | 80 | 80 | 6 | 452,2 (429–479) | 564,2 (534–590) | 94–94 | 534,8 (495–568) | 538,2 | 94,8 | 95,4 | — (0/5) | 0/5 | 6 | 18 | 0/5 |
| fsrs-priority300 | 80 | 80 | 8 | 462 (435–491) | 575 (550–607) | 94–94 | 539 (509–559) | 540 | 93,8 | 93,9 | — (0/5) | 0/5 | 10 | 7 | 0/5 |
| fsrs-priority300 | 85 | 35 | 4 | 294,4 (285–306) | 389,4 (370–396) | 74–79 | 360 (352–373) | 363 | 92,5 | 93,3 | — (0/5) | 0/5 | 6 | 8 | 0/5 |
| fsrs-priority300 | 85 | 35 | 6 | 308 (294–325) | 399 (383–416) | 76–83 | 365 (351–388) | 370,2 | 91,5 | 92,8 | — (0/5) | 0/5 | 9 | 7 | 0/5 |
| fsrs-priority300 | 85 | 35 | 8 | 309,8 (298–318) | 400,6 (382–420) | 76–84 | 374 (360–386) | 376,2 | 93,4 | 94 | — (0/5) | 0/5 | 9 | 16 | 0/5 |
| fsrs-priority300 | 85 | 60 | 4 | 468,4 (453–480) | 656 (628–685) | 94–94 | 601 (586–621) | 604,6 | 91,7 | 92,2 | — (0/5) | 0/5 | 6 | 5 | 0/5 |
| fsrs-priority300 | 85 | 60 | 6 | 510,6 (486–540) | 693,4 (677–717) | 94–94 | 639,2 (622–673) | 647,6 | 92,2 | 93,4 | 356–356 (1/5) | 0/5 | 6 | 17 | 0/5 |
| fsrs-priority300 | 85 | 60 | 8 | 537,4 (513–562) | 704,8 (687–747) | 94–94 | 657,4 (633–686) | 662,2 | 93,3 | 94 | 353–362 (2/5) | 0/5 | 7 | 31 | 0/5 |
| fsrs-priority300 | 85 | 80 | 4 | 573,8 (567–583) | 824,8 (799–856) | 94–94 | 747,2 (729–761) | 747,8 | 90,6 | 90,7 | 292–306 (5/5) | 0/5 | 4 | 7 | 0/5 |
| fsrs-priority300 | 85 | 80 | 6 | 679,6 (652–696) | 907,6 (879–952) | 94–94 | 851,4 (815–906) | 852,2 | 93,8 | 93,9 | 240–280 (5/5) | 3/5 | 5 | 0 | 3/5 |
| fsrs-priority300 | 85 | 80 | 8 | 726,4 (687–763) | 950,8 (923–981) | 94–94 | 880 (862–912) | 880 | 92,6 | 92,6 | 234–264 (5/5) | 5/5 | 7 | 0 | 5/5 |
| fsrs-priority400 | 80 | 35 | 4 | 200,2 (190–205) | 246,6 (239–263) | 47–52 | 246 (238–263) | 246,6 | 99,8 | 100 | — (0/5) | 0/5 | 15 | 20 | 0/5 |
| fsrs-priority400 | 80 | 35 | 6 | 202,6 (199–210) | 246,4 (240–261) | 47–52 | 246 (239–261) | 246,4 | 99,8 | 100 | — (0/5) | 0/5 | 11 | 17 | 0/5 |
| fsrs-priority400 | 80 | 35 | 8 | 205,4 (200–208) | 247,6 (236–264) | 47–52 | 247 (236–264) | 247,6 | 99,8 | 100 | — (0/5) | 0/5 | 7 | 16 | 0/5 |
| fsrs-priority400 | 80 | 60 | 4 | 325,4 (312–347) | 404,4 (388–445) | 77–88 | 395,2 (388–401) | 395,6 | 97,9 | 98 | — (0/5) | 0/5 | 6 | 9 | 0/5 |
| fsrs-priority400 | 80 | 60 | 6 | 336,2 (318–372) | 418 (375–453) | 74–90 | 396,6 (374–406) | 399 | 95,1 | 95,7 | — (0/5) | 0/5 | 6 | 8 | 0/5 |
| fsrs-priority400 | 80 | 60 | 8 | 346,2 (336–368) | 431 (396–462) | 79–92 | 405,4 (396–411) | 409,8 | 94,3 | 95,3 | — (0/5) | 0/5 | 9 | 8 | 0/5 |
| fsrs-priority400 | 80 | 80 | 4 | 419 (403–446) | 526,8 (488–564) | 94–94 | 498,2 (450–527) | 502 | 94,6 | 95,3 | — (0/5) | 0/5 | 6 | 12 | 0/5 |
| fsrs-priority400 | 80 | 80 | 6 | 459 (440–484) | 567,4 (536–595) | 94–94 | 537 (492–581) | 542 | 94,6 | 95,5 | — (0/5) | 0/5 | 7 | 30 | 0/5 |
| fsrs-priority400 | 80 | 80 | 8 | 472,8 (435–504) | 584,8 (543–610) | 94–94 | 537,6 (498–571) | 540 | 91,9 | 92,3 | — (0/5) | 0/5 | 9 | 6 | 0/5 |
| fsrs-priority400 | 85 | 35 | 4 | 294,4 (285–306) | 379,2 (365–390) | 72–78 | 378,8 (365–390) | 379,2 | 99,9 | 100 | — (0/5) | 0/5 | 6 | 12 | 0/5 |
| fsrs-priority400 | 85 | 35 | 6 | 304,4 (294–316) | 389,4 (370–410) | 74–82 | 387,2 (370–400) | 387,4 | 99,5 | 99,5 | — (0/5) | 0/5 | 9 | 7 | 0/5 |
| fsrs-priority400 | 85 | 35 | 8 | 305,8 (298–311) | 385,6 (373–402) | 74–80 | 384,8 (373–400) | 385,2 | 99,8 | 99,9 | — (0/5) | 0/5 | 9 | 13 | 0/5 |
| fsrs-priority400 | 85 | 60 | 4 | 478,4 (452–502) | 643,2 (620–656) | 94–94 | 589,6 (578–601) | 591,6 | 91,7 | 92 | — (0/5) | 0/5 | 6 | 0 | 0/5 |
| fsrs-priority400 | 85 | 60 | 6 | 527,4 (501–561) | 688 (660–720) | 94–94 | 641,6 (621–677) | 647,8 | 93,3 | 94,2 | 360–360 (1/5) | 0/5 | 6 | 14 | 0/5 |
| fsrs-priority400 | 85 | 60 | 8 | 539,6 (522–580) | 719 (706–750) | 94–94 | 654,8 (622–676) | 660 | 91,1 | 91,8 | 350–355 (2/5) | 0/5 | 8 | 18 | 0/5 |
| fsrs-priority400 | 85 | 80 | 4 | 587,6 (577–594) | 828,4 (815–849) | 94–94 | 757,6 (740–772) | 757,6 | 91,5 | 91,5 | 284–309 (5/5) | 0/5 | 4 | 0 | 0/5 |
| fsrs-priority400 | 85 | 80 | 6 | 675,2 (635–688) | 910,4 (882–961) | 94–94 | 853,4 (834–889) | 856,4 | 93,8 | 94,1 | 242–274 (5/5) | 3/5 | 5 | 0 | 3/5 |
| fsrs-priority400 | 85 | 80 | 8 | 716,8 (681–749) | 953,8 (919–1000) | 94–94 | 884,2 (858–938) | 886,6 | 92,7 | 93 | 225–262 (5/5) | 5/5 | 7 | 0 | 5/5 |

## 6. Ablation đầy đủ

| Chính sách | Đúng % | Cap lượt | Cap mới | Vocab d180 TB(min–max) | Vocab d270 TB(min–max) | Grammar both d270 min–max | Production d270 TB(min–max) | Bật production d270 TB | % production đã thử / vocab mở | % production bật / vocab mở | Ngày đạt 900+85 (365 ngày; số seed) | Đạt trước d270 | Hồi phục max | Due cuối max | Gate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fixed-priority300 | 80 | 80 | 4 | 419,2 (411–430) | 574 (565–582) | 94–94 | 563,6 (551–573) | 563,6 | 98,2 | 98,2 | — (0/5) | 0/5 | 7 | 9 | 0/5 |
| fixed-priority300 | 80 | 80 | 6 | 442 (428–450) | 592,4 (579–610) | 94–94 | 585,6 (575–599) | 586,6 | 98,9 | 99 | — (0/5) | 0/5 | 7 | 22 | 0/5 |
| fixed-priority300 | 80 | 80 | 8 | 450 (440–455) | 607,8 (592–634) | 94–94 | 597,6 (578–618) | 598,4 | 98,3 | 98,5 | — (0/5) | 0/5 | 8 | 21 | 0/5 |
| fixed-priority300 | 85 | 80 | 4 | 485 (476–494) | 704,8 (696–721) | 94–94 | 694,6 (683–708) | 694,6 | 98,6 | 98,6 | 356–363 (3/5) | 0/5 | 6 | 1 | 0/5 |
| fixed-priority300 | 85 | 80 | 6 | 541,4 (529–554) | 762,6 (747–782) | 94–94 | 752 (734–769) | 754,2 | 98,6 | 98,9 | 327–339 (5/5) | 0/5 | 6 | 14 | 0/5 |
| fixed-priority300 | 85 | 80 | 8 | 564 (560–573) | 776,8 (762–790) | 94–94 | 765,4 (758–771) | 768,2 | 98,5 | 98,9 | 319–333 (5/5) | 0/5 | 8 | 16 | 0/5 |
| fsrs-both | 80 | 80 | 4 | 414,2 (402–430) | 527,4 (505–569) | 94–94 | 527,2 (504–569) | 527,4 | 100 | 100 | — (0/5) | 0/5 | 6 | 11 | 0/5 |
| fsrs-both | 80 | 80 | 6 | 443,4 (420–476) | 560,4 (521–609) | 94–94 | 560 (520–609) | 560,4 | 99,9 | 100 | — (0/5) | 0/5 | 7 | 28 | 0/5 |
| fsrs-both | 80 | 80 | 8 | 448,4 (430–471) | 566,8 (539–598) | 94–94 | 566,2 (539–597) | 566,8 | 99,9 | 100 | — (0/5) | 0/5 | 9 | 12 | 0/5 |
| fsrs-both | 85 | 80 | 4 | 560,8 (547–579) | 814,4 (790–846) | 94–94 | 814,4 (790–846) | 814,4 | 100 | 100 | 290–316 (5/5) | 0/5 | 4 | 0 | 0/5 |
| fsrs-both | 85 | 80 | 6 | 672,4 (646–694) | 906,8 (875–944) | 94–94 | 906,2 (874–943) | 906,8 | 99,9 | 100 | 249–281 (5/5) | 3/5 | 6 | 0 | 3/5 |
| fsrs-both | 85 | 80 | 8 | 704,4 (671–730) | 936 (900–997) | 94–94 | 935,2 (899–996) | 936 | 99,9 | 100 | 235–267 (5/5) | 5/5 | 7 | 0 | 5/5 |

## 7. Kết luận triển khai

- Giữ v0.5 live; FSRS và tiering chỉ prototype. Không hạ retention .90, không tăng >80 hoặc hứa đạt 6 tháng. 80 lượt/ngày cần đo thời gian thực và sự mệt mỏi.
- Cần dữ liệu review thực (tỉ lệ đúng theo kỹ năng, độ trễ, thẻ khó) trước khi quyết định. Khi ưu tiên học sâu, FSRS-both đáng xem xét; selective nên tùy chọn, vì lợi ích tốc độ nhỏ và production thấp hơn.
- Không dùng stability/difficulty giả cho hồ sơ v0.5 thiếu review logs. Giữ due và dữ liệu tới lần ôn thật, mới cold-start FSRS cho sự kiện mới.

## 8. Tái lập

Node ≥24; npm ci --ignore-scripts --cache /tmp/hanzi-v6/npm-cache; script simulate-v06.mjs đọc input/ bản sao, không chỉnh repo. Ví dụ lệnh: node simulate-v06.mjs --protocol=fsrs-priority300 --p=0.85. Các protocol fixed-v05, fsrs-priority300, fsrs-priority400 chạy full matrix; fixed-priority300, fsrs-both bổ sung --cap=80. Stress thêm --cap=80 --new=8 --breakDay=121 --out=output/stress-fsrs-priority300-0.85.json (đổi protocol/p phù hợp). Sau đó chạy python aggregate-report.py. Raw output/*.json giữ từng seed và cấu hình. summary-v06.json chứa aggregate min/mean/max; matrix-v06.csv bảng đối chiếu.
