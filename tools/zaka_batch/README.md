# Zaka Batch Runner

## 1. Đặt API key trên PowerShell (không lưu vào code)
\$env:ZAKA_API_KEY="sk-your-key"

## 2. Kiểm tra đầu vào trước (không gọi API)
python tools/zaka_batch/run_batch.py --input tools/zaka_batch/sample_input.jsonl --output tools/zaka_batch/out.jsonl --dry-run

## 3. Chạy song song 3 luồng
python tools/zaka_batch/run_batch.py --input tools/zaka_batch/sample_input.jsonl --output tools/zaka_batch/out.jsonl --workers 3 --model zaka-fast

## Ghi chú
- Chạy lại cùng lệnh sẽ tự bỏ qua các `id` đã có `status: "ok"` (resume).
- Đổi sang model mạnh hơn bằng `--model zaka-standard`.