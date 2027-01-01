"""Build optional Mandarin clips locally. The app also works with no clips."""
import argparse
import asyncio
import json
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
DIST = BASE / "dist"
VOICES = ["zh-CN-XiaoxiaoNeural", "zh-CN-YunxiNeural"]


import hashlib
queue = {row["id"]:row for row in json.loads((BASE / "regen_audio_queue.json").read_text())}

def word_jobs():
    catalog = json.loads((DIST / "catalog.js").read_text().removeprefix("const HS=").strip().rstrip(";"))
    phrases = catalog["v11"]["vocab"]["audio_by_id"]
    for w in catalog["words"]:
        if w["hsk30_level"] == 4:
            yield w["id"], phrases.get(w["id"], {}).get("zh") or w["hanzi"], VOICES[0]

def stale(key):
    if key not in queue:
        return False
    p = DIST / queue[key]["path"]
    return not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() == queue[key]["old_hash"]

def jobs():
    packs = json.loads((DIST / "hsk/v13_context_packs.json").read_text(encoding="utf-8"))
    tasks = json.loads((BASE / "v13/speaking.json").read_text(encoding="utf-8"))
    assert len(packs) == 77 and len(tasks[:20]) == 20
    for i, pack in enumerate(packs):
        roles = {}
        for line in pack["items"]:
            role = roles.setdefault(line["speaker"], len(roles))
            yield line["line_id"], queue.get(line["line_id"],line)["zh"], VOICES[(i + role) % 2]
    for i, item in enumerate(tasks[:20]):
        yield item["id"], item["sample_zh"], VOICES[i % 2]


def index(rows):
    clips = {}
    for key, _, _ in rows:
        assert re.fullmatch(r"[a-zA-Z0-9_-]+", key)
        filename = "audio/" + key + ".mp3"
        path = DIST / filename
        if path.is_file() and path.stat().st_size:
            clips[key] = filename
    target = DIST / "audio_map.json"
    tmp = target.with_suffix(".tmp")
    tmp.write_text(json.dumps(clips, indent=2) + "\n", encoding="utf-8")
    if not target.exists() or json.loads(target.read_text()) != clips:
        tmp.replace(target)
    else:
        tmp.unlink()
    pending = [k for k in queue if stale(k)]
    (DIST / "pending_audio.js").write_text("window.HanziPendingAudio="+json.dumps(pending)+";\n")
    print(f"{len(clips)} / {len(rows)} MP3")


async def generate(rows):
    import edge_tts
    folder = DIST / "audio"
    folder.mkdir(exist_ok=True)
    failed = []
    try:
        for key, text, voice in rows:
            path = folder / (key + ".mp3")
            if path.exists() and path.stat().st_size and not stale(key):
                continue
            tmp = path.with_suffix(".part")
            for attempt in range(3):
                try:
                    await edge_tts.Communicate(text, voice).save(str(tmp))
                    if not tmp.stat().st_size:
                        raise ValueError("No audio")
                    tmp.replace(path)
                    break
                except Exception as exc:
                    if attempt == 2:
                        print(key, str(exc))
                        failed.append(key)
                    else:
                        await asyncio.sleep(2 ** attempt)
    finally:
        index(list(jobs()) + list(word_jobs()))
    if failed:
        raise SystemExit(f"{len(failed)} failed. Run again to resume.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--index-only", action="store_true")
    parser.add_argument("--words", action="store_true", help="Generate the 1000 HSK 4 word clips")
    parser.add_argument("--regen", action="store_true", help="Replace obsolete lines in regen_audio_queue.json")
    args = parser.parse_args()
    items = list(jobs())
    assert len(items) == len({row[0] for row in items}) == 506
    if args.index_only:
        index(items + list(word_jobs()))
    else:
        if args.words or args.regen:
            items = ([row for row in items if row[0] in queue] if args.regen else []) + (list(word_jobs()) if args.words else [])
        asyncio.run(generate(items))

