# CLINE_HANDOFF.md — Bàn giao phiên Cline

> Tạo: 2027-01-01 · Mục đích: chuyển sang chat mới vì context cũ đã ~206.7k / ~128k.
> **Chỉ là bản tóm tắt. Không chạy lại test, không đọc lại toàn bộ log.**

---

## 0. Cảnh báo môi trường (đọc trước tiên)

- Thư mục làm việc: `c:\Users\vu sam\Downloads\Hanzi_Lab_v1.5_Source_For_VSCode`
- **KHÔNG phải git repository**: `git status` → `fatal: not a git repository (or any of the parent directories): .git`
  → Không có `git status` / `git diff` / `git log` để đối chiếu. Mọi mốc commit dưới đây là **ghi nhận từ tài liệu**, không xác minh được bằng git tại chỗ.
- Shell PowerShell trong IDE có lúc **không bắt được output** (`Command completion could not be observed`). Khi cần output, dùng `cmd /c dir /b ... 2>&1 | Out-String` và đọc phần "current terminal's content".

---

## 1. Mục tiêu hiện tại

Dự án **Hanzi Lab** — web học tiếng Trung 77 bài (HSK 4), đang ở **v1.5 đã phát hành công khai (Site 23)**.

- Bản đang chạy thật: `v1.5` · commit `7657b8b5e5df4e198cad3036ba6417eb6c97088e` · revision `210b657ce899`
- URL: `https://hanzi-lab-viet-qc.metricnook4096.chatgpt.site`
- Trạng thái: **đóng băng tính năng** trong 14–30 ngày học thật. Không tự mở v1.6.
- Việc của phiên này: **không sửa `main`, không deploy** — chỉ kiểm tra/đối chiếu và bàn giao.

Phân vai (theo `WORK_MAP.md`, không được vi phạm):

| Tác nhân | Nhánh | Quyền deploy |
| :--- | :--- | :--- |
| Codex | `main` | CÓ (khi chủ yêu cầu / vá P0) |
| Dot (automation 30p/vòng) | `auto` | KHÔNG |
| Chủ dự án | — | Quyết định cuối |

---

## 2. Các file đã đọc (phiên này)

| File | Nội dung lấy được |
| :--- | :--- |
| `WORK_MAP.md` (29.250 bytes, 145 dòng) | Bản đồ điều phối Codex ↔ Dot: phân vai, vùng file khóa, khóa `localStorage`, hàng đợi việc, cherry-pick log |
| `release15\qa\summary.md` | Báo cáo QA trước phát hành v1.5 (chi tiết PASS bên dưới) |
| `AGENTS.md` | Quy tắc workspace: đọc `WORK_MAP.md` mỗi lượt, đối chiếu bản mới nhất trong Library dùng chung với Dot |

Danh mục thư mục đã liệt kê (chưa đọc sâu nội dung):
`.openai`, `archive14`, `auto_lab`, `context-expansion`, `course14`, `d02`, `dist`, `overnight`, `release15`, `tools`, `v03`, `v05`, `v09`–`v15`

File gốc ở root: `.gitignore`, `AGENTS.md`, `D02_audio_queue.json`, `D02_review_results.tsv`, `hold_for_native_review.tsv`, `import_data.py`, `language_review.md`, `language_review_D02.md`, `needs_native_review.md`, `normalize.py`, `README.md`, `regen_audio_queue.json`, `scenery.py`, `stamp.py`, `test-v03.cjs`, `test.cjs`, `voice.py`, `WORK_MAP.md`

---

## 3. Các file đã sửa (phiên này)

**KHÔNG sửa file nào.** Phiên này chỉ đọc + liệt kê + tạo `CLINE_HANDOFF.md`.

Không có thay đổi nào trong `dist/`, `v13/`, `v14/`, `v15/`, `auto_lab/`, `release15/`.

---

## 4. Các lệnh đã chạy (phiên này)

```powershell
git status --short; git branch --show-current; git --no-pager log --oneline -10
# → fatal: not a git repository (3 lần)

Get-ChildItem -Force | Select-Object Mode,LastWriteTime,Length,Name
Get-ChildItem -Recurse -Depth 1 -Directory | Select-Object FullName
cmd /c dir /b /a-d
cmd /c dir /b release15\qa
cmd /c dir /b v15
cmd /c dir /b auto_lab
cmd /c dir /o-d /a-d /tw
```

Không chạy test, không chạy validator, không chạy browser/Playwright, không deploy.


---

## 5. Kết quả PASS / FAIL

### 5.1 Phiên này

| Hạng mục | Kết quả |
| :--- | :--- |
| `git status` / `git log` | **FAIL** — không phải git repo (không phải lỗi code, chỉ là thư mục giải nén) |
| Đọc `WORK_MAP.md` | PASS |
| Đọc `release15\qa\summary.md` | PASS |
| Liệt kê cấu trúc thư mục | PASS (qua `cmd /c dir`) |
| Shell integration bắt output | **FAIL một phần** — phải dùng `cmd /c ... | Out-String` |

### 5.2 Trạng thái QA v1.5 (ghi nhận từ `release15\qa\summary.md`, KHÔNG chạy lại)

| Hạng mục | Kết quả |
| :--- | :--- |
| Hồi quy raw baseline/after | **46/47** — duy nhất `v14/preserve.py` lỗi hash P1 đã được chủ duyệt |
| Fingerprint 512 file | PASS — chỉ `dist/audio/ctx_x_film_radio_011_l03.mp3` đúng SHA mới `c3300cec72d7f0154d34cef94c6a6a6850e3bcae75e9e7e27d8c2d911ab7734d` |
| Audio D02 1.312 file | PASS — SHA/map exact |
| Audio gốc 616 MP3 | PASS — byte-identical |
| Chromium 133 local | PASS — 4/4 config (390×844 / 1280×800, light/dark) |
| Route bài học | PASS — 77 lesson routes, 641 link D02 |
| Luyện bổ trợ | PASS — 153 câu D05 + 52 câu D06 |
| Nghe mù | PASS — 86 blind first lines |
| Console / overflow | PASS — 0 lỗi, 0 tràn ngang |
| HOLD ẩn | PASS — 19 HOLD không lộ ra UI |
| Nháp / backup / FSRS | PASS — giữ nháp HOLD cũ, không thêm review, không mất nháp viết |
| Public live (Site 23) | PASS — 4/4 Chrome live, 4 tab, public SHA exact 9 file, 4 HTTP MP3 play smoke |
| Deploy | `appgdep_6b378855ba508191ab3b5b20f5c8771a` succeeded |

### 5.3 Số liệu chốt của v1.5

- D02: 656 nguồn / **641 hiển thị** (15 QA gián tiếp ẩn, 嗯 vẫn HOLD)
- D05: **52 nhóm / 153 câu** (3 câu nhiều đáp án giữ ngoài runtime) + 52 đề tự đặt câu
- D06: **13 nhóm / 39 chẩn đoán / 13 viết lại**
- HOLD: **19 mục** trong `hold_for_native_review.tsv` (ngoài `dist`), tất cả `native_reviewed: false`
- MP3: **1.312 (D02) + 616 (gốc)** giữ nguyên
- `regen_audio_queue.json`: 1 mục chờ tạo lại `ctx_x_film_radio_011_l03`

---

## 6. Việc còn phải làm tiếp theo

### 6.1 Chờ chủ dự án quyết (không tự làm)

1. **19 HOLD** trong `hold_for_native_review.tsv` — chờ duyệt bản ngữ. Không được gắn `native_reviewed: true` khi chưa duyệt.
2. **D02 lô 05–14** (200/657 → 657) — đang tạm giữ theo lệnh 04:00, chỉ tiếp tục khi chủ yêu cầu.
3. **D05 / D06** — đã gộp tư liệu, chưa có audio riêng, chưa tích hợp runtime.
4. **L-100D v2** — đã PAUSE ở ngày 33/100 (`82a14fe`), chờ ACK trước khi chạy ngày 34.
5. **1 MP3 chờ tạo lại** `ctx_x_film_radio_011_l03` — chủ tạo trên máy Windows khi rảnh.

### 6.2 Nếu chuyển sang giai đoạn sửa + push GitHub

- Thư mục hiện tại **không có `.git`** → phải `git init` hoặc clone repo thật trước khi push. **Không tự làm, cần chủ xác nhận.**
- Trước khi sửa: đọc lại `WORK_MAP.md` mục 2 (vùng file khóa) — **cấm sửa** `dist/vendor-fsrs-6.0.1.js`, `dist/fsrs-boot.js`, `dist/catalog.js` (chỉ parse→sửa→serialize), `v13/preserve.py`, `v13/baseline.json`, `v14/preserve.py`, `v14/baseline131.json`, `dist/audio/`, `dist/media/`.
- **Cấm** nới assertion, cấm sửa baseline, cấm đổi tên/xóa các khóa `localStorage`: `hanzi-lab:study`, `hanzi-lab:session-v11`, `hanzi-lab:micro-grammar:v1`, `hanzi-lab:writing-drafts:v1`, `hanzi-lab:audio-speed:v13`, `hanzi-lab:theme`, `hanzi-lab:effects`, `hanzi-lab:course-v14`, `hanzi-lab:course-v14:<pack_id>`.
- Sau khi sửa: chạy `v14/preserve.py` + `test.cjs` + validator v15, kỳ vọng **46/47** (ngoại lệ P1 đã duyệt), rồi mới bàn giao deploy.

### 6.3 Quy tắc làm việc còn hiệu lực

- Không sửa `main`, không deploy trong phiên kiểm tra.
- Mọi ngữ liệu AI tự viết → `native_reviewed: false`.
- Cập nhật `WORK_MAP.md`: Codex chỉ ghi mục A + cherry-pick log; Dot chỉ ghi mục B.
- Khi cần bản mới nhất: `git fetch origin` rồi **chỉ đọc** `origin/main:WORK_MAP.md`, không ghi đè.

---

## 7. Gợi ý cho chat mới

Prompt mở đầu:

```text
Đọc CLINE_HANDOFF.md và git status trước khi làm.

Tiếp tục đúng việc còn dang dở trong handoff.
Không đọc lại toàn bộ log và không chạy lại toàn bộ audit.
Không sửa main, không deploy.
```

Lưu ý: `git status` sẽ báo `not a git repository` — đó là bình thường với thư mục này, không phải lỗi cần sửa.

---

## 8. Quy tắc làm việc (áp dụng cho mọi chat, kể cả chat mới)

Cân bằng mức suy luận theo độ khó nhiệm vụ:

- Việc đơn giản (đọc file, tìm kiếm, chạy một test, sửa lỗi nhỏ) → trả lời ngắn, xử lý trực tiếp.
- Việc phức tạp → chia bước nhỏ, đọc **đúng** file liên quan, không quét lại toàn repo.
- **Không lặp lại** phân tích đã có trong `CLINE_HANDOFF.md`.
- Không nạp log, MP3, archive hoặc ảnh vào context nếu không cần.
- Context gần đầy → dừng, viết tóm tắt vào `CLINE_HANDOFF.md`.
- Không suy luận dài khi chưa có bằng chứng từ file hoặc test.
- Trước khi sửa: **nêu phạm vi file sẽ thay đổi**.
- Sau khi sửa: chạy test liên quan và báo **PASS/FAIL**.
- Không tự deploy, push hoặc sửa `main` nếu chưa được yêu cầu.

### Cấu hình đề xuất (đặt trong Settings, Cline không tự đổi được)
- Model: `zaka-standard` (nếu có)
- Reasoning Effort: `Default`

---

## 9. GitHub push (2027-01-01)

**Trạng thái: PASS**

- Repo: `https://github.com/VuSam23/dotsWork`
- Branch: `zaka-review` (không chạm `main`)
- Commit: `5ea7006a2d95a0f03decf8aefc7c8971535ad36f` (root-commit)
- Message: `Upload Hanzi Lab current source and Zaka audit`
- File: **2.740** · MP3: **1.928** (qua Git LFS 3.8.1)
- PR link: `https://github.com/VuSam23/dotsWork/pull/new/zaka-review`
- Test: `node test.cjs` → **PASS** (3/3 suite)

**Đã tạo mới:** `.git` (git init), `.gitignore` (mở rộng), `.gitattributes` (LFS: mp3/wav/ogg/m4a/png/jpg/woff/ttf)

**Đã loại khỏi repo:** `.env*`, `*.pem/key/pfx/p12`, `id_rsa*`, `credentials.json`, `learner_state*.json`, `study_profile*.json`, `hanzi_lab_practice_backup*.json`, `courseDrafts*.json`, `*.log` (trừ `release15/qa/*.log`), `*.zip/7z/rar/tar/bundle`, `__pycache__`, `node_modules`, file tạm `_*`

**Secrets scan:** sạch. 3 hit `ZAKA_API_KEY` chỉ là tên biến môi trường + placeholder `sk-your-key` trong `tools/zaka_batch/`, không phải key thật.

**Lưu ý cho phiên sau:** push lần đầu mất ~75 giây do 1.928 object LFS. Nếu push lại bị treo, kiểm tra process `git`/`git-lfs` chồng nhau rồi kill hết trước khi chạy lại.


