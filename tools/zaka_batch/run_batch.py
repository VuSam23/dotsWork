#!/usr/bin/env python3
"""Offline-validatable, resumable Zaka chat batch runner (stdlib only)."""
import argparse
import csv
import json
import os
import random
import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib import error, request

URL = "[https://zaka.la/v1/chat/completions](https://zaka.la/v1/chat/completions)"


class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def read_tasks(path: Path):
    suffix = path.suffix.lower()
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        if suffix == ".json":
            rows = json.load(f)
            if not isinstance(rows, list):
                raise ValueError("JSON must be an array")
        elif suffix == ".jsonl":
            rows = [json.loads(line) for line in f if line.strip()]
        elif suffix == ".tsv":
            reader = csv.DictReader(f, delimiter="\t")
            if not reader.fieldnames or "id" not in reader.fieldnames:
                raise ValueError("TSV needs an id header")
            rows = list(reader)
        else:
            raise ValueError("Input must be .json, .jsonl or .tsv")

    tasks, seen = [], set()
    for row in rows:
        if not isinstance(row, dict) or None in row:
            raise ValueError("Each task must be an object or TSV row")
        ident = row.get("id")
        if isinstance(ident, bool) or not isinstance(ident, (str, int)) or not str(ident).strip():
            raise ValueError("Each task needs a non-empty string or integer id")
        ident = str(ident).strip()
        if ident in seen:
            raise ValueError(f"Duplicate id: {ident}")
        seen.add(ident)

        messages = row.get("messages")
        if suffix == ".tsv" and isinstance(messages, str) and messages.strip():
            messages = json.loads(messages)
        if not messages:
            prompt = row.get("prompt")
            if not isinstance(prompt, str) or not prompt.strip():
                raise ValueError(f"Task {ident} needs prompt or messages")
            messages = [{"role": "user", "content": prompt}]
        if not isinstance(messages, list) or not messages:
            raise ValueError(f"messages must be a non-empty list for {ident}")
        for msg in messages:
            if not isinstance(msg, dict) or not isinstance(msg.get("role"), str) or not isinstance(msg.get("content"), str):
                raise ValueError(f"messages need string role and content for {ident}")
        tasks.append((ident, messages))
    return tasks


def load_completed(path: Path):
    done = set()
    if not path.exists():
        return done
    with path.open("r", encoding="utf-8") as f:
        for idx, line in enumerate(f, 1):
            if not line.strip():
                continue
            if not line.endswith("\n"):
                raise ValueError(f"Output line {idx} is incomplete; fix before resume")
            rec = json.loads(line)
            if isinstance(rec, dict) and rec.get("status") == "ok" and isinstance(rec.get("id"), str):
                done.add(rec["id"])
    return done


def call_api(item, model: str, key: str, timeout: int, retries: int):
    ident, messages = item
    body = json.dumps({"model": model, "messages": messages, "stream": False}, ensure_ascii=False).encode("utf-8")
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    opener = request.build_opener(NoRedirect())
    t0 = time.monotonic()
    last_err = ""

    for attempt in range(retries + 1):
        try:
            req = request.Request(URL, data=body, headers=headers, method="POST")
            with opener.open(req, timeout=timeout) as resp:
                data = json.load(resp)
            content = data["choices"][0]["message"]["content"]
            usage = data.get("usage") or {}
            return {
                "id": ident,
                "status": "ok",
                "model": data.get("model", model),
                "content": content,
                "usage": usage,
                "elapsed_s": round(time.monotonic() - t0, 2),
            }
        except error.HTTPError as e:
            detail = e.read().decode("utf-8", errors="replace")[:300]
            last_err = f"HTTP {e.code}: {detail}"
            if e.code not in (429, 500, 502, 503, 504) or attempt == retries:
                break
        except (error.URLError, TimeoutError, socket.timeout, KeyError, json.JSONDecodeError) as e:
            last_err = f"{type(e).__name__}: {e}"
            if attempt == retries:
                break
        time.sleep((2 ** attempt) + random.uniform(0.1, 0.5))

    return {
        "id": ident,
        "status": "error",
        "model": model,
        "error": last_err,
        "elapsed_s": round(time.monotonic() - t0, 2),
    }


def main():
    p = argparse.ArgumentParser(description="Resumable multi-thread Zaka API batch runner")
    p.add_argument("--input", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--model", default="zaka-fast")
    p.add_argument("--workers", type=int, default=5)
    p.add_argument("--timeout", type=int, default=60)
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    if args.workers < 1:
        raise ValueError("--workers must be >= 1")

    tasks = read_tasks(args.input)
    done = load_completed(args.output)
    pending = [t for t in tasks if t[0] not in done]

    print(f"Loaded {len(tasks)} tasks | already ok: {len(done)} | pending: {len(pending)}")
    if args.dry_run or not pending:
        return

    api_key = os.environ.get("ZAKA_API_KEY", "").strip()
    if not api_key:
        print("Missing ZAKA_API_KEY environment variable.", file=sys.stderr)
        sys.exit(2)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    ok_count = err_count = 0
    total_prompt_tok = total_comp_tok = total_tok = 0

    with args.output.open("a", encoding="utf-8") as out, ThreadPoolExecutor(max_workers=args.workers) as ex:
        futures = [ex.submit(call_api, item, args.model, api_key, args.timeout, args.retries) for item in pending]
        for idx, fut in enumerate(as_completed(futures), 1):
            rec = fut.result()
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
            out.flush()
            if rec["status"] == "ok":
                ok_count += 1
                u = rec.get("usage") or {}
                total_prompt_tok += int(u.get("prompt_tokens") or 0)
                total_comp_tok += int(u.get("completion_tokens") or 0)
                total_tok += int(u.get("total_tokens") or 0)
            else:
                err_count += 1
            print(f"[{idx}/{len(pending)}] {rec['id']} -> {rec['status']} ({rec['elapsed_s']}s)")

    elapsed = round(time.monotonic() - start, 2)
    print(
        f"Done in {elapsed}s | ok: {ok_count} | error: {err_count} | "
        f"tokens: prompt={total_prompt_tok}, completion={total_comp_tok}, total={total_tok}"
    )


if __name__ == "__main__":
    main()