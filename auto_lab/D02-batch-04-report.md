# Vòng 31 · D-02 lô 04 — 50 tình huống phản xạ

**Ứng viên dữ liệu, chưa đưa vào bài học; native_reviewed:false.** Branch auto.

- 50 ID singleton tiếp theo theo D01, không trùng; cộng dồn **200/657**, còn 457. 25 đời thường / 15 công việc / 10 HSK4. Mỗi mục có hỏi–đáp ngắn, pinyin, nghĩa Việt, ID nguồn, ghi chú sử dụng, nhãn nhiệm vụ HSK định hướng. Không tự chấm hay đo thành quả người học.
- Tiếp thu rà lô 01–03 của chủ: kiểm AI tính trực tiếp của cả 50 cặp, ưu tiên câu đáp đủ thông tin hỏi. 4 nhãn `is_morpheme:true` theo cách dùng trong mục (此票, 无糖, 吸烟, 指示牌), kèm lời giải thích, không coi chữ là bất khả đứng độc lập. `qa_indirect:false` là phân loại AI của lô này, không phải native review.
- Ví dụ: 干 gān áo đã khô (khác gàn); 等 sau danh sách, không phải chờ; 种 zhòng trồng cây; 准 đồng hồ chạy đúng; 共 tổng số kiểm hàng; 达到 mục tiêu đọc giả định.
- Tatoeba [#401371](https://tatoeba.org/en/sentences/show/401371), GlossaMatik, CC BY 2.0 FR: tham khảo động từ 排队 trong lời nhắc. Câu ở quầy trà sữa do AI viết, không sao chép nguyên câu, không lấy audio.
- CVDICT (Phong Phan, CC BY-SA 4.0, commit c379d909e308343a247e51619f7839a2060a271c; SHA256 4dde4b204193efa9c192d7f7daeab1bb579c8ccd7c41ed90d1b6caee22ba0948): thêm 14 nghĩa đối chiếu (10 trong lô 干 gān/两/等/当/美/一生/闻/准/小伙子/烟; 4 ngoài lô 戴/台/火/值得). Tổng **36 đề xuất, 1 hold, 59 chưa kiểm** trên đúng 96 mục. Hai ID đồng dạng 两/等 được phân biệt theo POS, homograph và ví dụ gốc. Không gộp ID hoặc ghi đè nghĩa nguồn. 值得 có khác cách ghi thanh nhẹ, giữ pinyin catalog và chờ giáo viên xác nhận.
- Kiểm JSON/TSV khớp 50/50, 200 ID không trùng; từ đích có trong đủ 50 câu đáp; 0 chữ Hán lẫn trong bản dịch Việt; 9 fixture lỗi đều bị chặn. Kiểm pypinyin cơ bản 90/100 trùng phần âm chữ cái, 10 ngoại lệ theo ngữ cảnh đã rà AI. Trùng tone-mark thô 50/100, phần khác do khinh thanh, biến điệu và đa âm; không kết luận phát âm tự nhiên. Preserve PASS, diff vùng khóa = 0. Vòng data-only nên không chạy UI.
- Bằng chứng: checkpoint loop-31 (build-test, independent-test, pronunciation-check, preserve, locked-files, Tatoeba record). Không tạo MP3, không tạo learner state.

## Bàn giao
Chỉ đưa file lô 04 mới và 14 cập nhật ledger có nguồn vào main khi Codex duyệt. **Không chép đè 150 dòng lô 01–03**: Codex đã chốt riêng các bản dịch/nhãn trên main commit 7999ef0. Giữ nguyên lịch sử và dữ liệu người học. Tiếp lô 05.
