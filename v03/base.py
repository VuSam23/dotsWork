"""HSK PDF and SUBTLEX parsers retained from version 0.2."""

import gzip
import json
import re
import unicodedata as ud
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
URLS = {
    "hsk.pdf": "https://hsk.cn-bj.ufileos.com/3.0/%E6%96%B0%E7%89%88HSK%E8%80%83%E8%AF%95%E5%A4%A7%E7%BA%B21219.pdf",
    "dictionary.txt": "https://raw.githubusercontent.com/skishore/makemeahanzi/master/dictionary.txt",
    "cedict.gz": "https://www.mdbg.net/chinese/export/cedict/cedict_1_0_ts_utf-8_mdbg.txt.gz",
    "subtlex.zip": "https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexch/subtlexchwf.zip",
}
OPTIONAL = ["cvdict.tsv", "thieuchuu.tsv", "kaihanzi.tsv"]


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def save(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8"
    )


def hsk(path):
    import pymupdf

    rows, read, write = [], {}, {}
    grammar = {}
    with pymupdf.open(path) as doc:
        if "2025-11" not in doc[0].get_text() or len(doc) != 406:
            raise ValueError("Sai phiên bản HSK. Kiểm tra lại bố cục PDF.")
        for page in range(77, 127):
            cells = doc[page + 2].get_text("words")
            for x, y, _, _, term, *_ in cells:
                if not (195 < x < 270 and 86 < y < 780) or "汉考国际" in term:
                    continue

                def col(lo, hi):
                    return "".join(
                        w[4]
                        for w in cells
                        if lo < w[0] < hi and abs(w[1] - y) < 5 and "汉考国际" not in w[4]
                    )

                number = int(col(50, 108))
                if number != len(rows) + 1:
                    raise ValueError(f"HSK tr. {page}, STT {number}: thứ tự sai")
                rows.append(
                    dict(
                        number=number,
                        page=page,
                        level=int(col(110, 191)[0]),
                        word=re.sub(r"[0-9]+$", "", term),
                        pinyin=col(290, 397),
                        pos=col(399, 542),
                    )
                )
        for target, groups in [
            (read, [(1, 353, 354), (2, 355, 355), (3, 356, 357), (4, 358, 360)]),
            (write, [("1–2", 374, 374), (3, 375, 375), (4, 376, 376)]),
        ]:
            for level, first, last in groups:
                n = 0
                for page in range(first, last + 1):
                    for seq, ch in re.findall(r"(\d+)\.\s*([一-鿿])", doc[page + 2].get_text()):
                        n += 1
                        if int(seq) != n or ch in target:
                            raise ValueError(f"HSK tr. {page}: kiểm tra mục {seq} {ch}")
                        target[ch] = dict(level=level, page=page, number=n)
        if [len(rows), len(read), len(write)] != [2000, 1096, 400]:
            raise ValueError("Thiếu dòng trong bảng HSK 1–4")
        for key, level, page, text in [
            ("g_ba_result_01", 3, 391, "主语+把+宾语+动词+结果补语/趋向补语"),
            ("g_jishi_ye_01", 4, 394, "即使……，也……"),
            ("g_zhiyou_cai_01", 3, 391, "只有……，才……"),
            ("g_xian_zai_01", 3, 391, "先……，再/然后……"),
        ]:
            if text not in doc[page + 2].get_text():
                raise ValueError(f"Cần kiểm tra lại {key}")
            grammar[key] = dict(level=level, page=page)
    return rows, read, write, grammar


def marked(syllable):
    """Convert a single CC-CEDICT v1 syllable to tone marks."""
    s = syllable.lower().replace("u:", "ü")
    if s[-1] not in "12345":
        return s
    tone, s = int(s[-1]), s[:-1]
    if tone == 5:
        return s
    idx = next((s.index(c) for c in ("a", "e", "ou") if c in s), None)
    if idx is None:
        idx = max(s.rfind(c) for c in "iouü")
    if idx < 0:
        return s
    return ud.normalize("NFC", s[: idx + 1] + "\u0304\u0301\u030c\u0300"[tone - 1] + s[idx + 1 :])


def frequencies(path, needed):
    if not path.exists():
        return {}
    with ZipFile(path) as z:
        lines = z.read("SUBTLEX-CH-WF").decode("gb18030").splitlines()
    if lines[2].split("\t")[:3] != ["Word", "WCount", "W/million"]:
        raise ValueError("Sai tiêu đề SUBTLEX-CH-WF")
    hist, found = Counter(), {}
    for n, line in enumerate(lines[3:], 4):
        word, count, pm, *_ = line.split("\t")
        count = int(count)
        hist[count] += 1
        if word in needed:
            if word in found:
                raise ValueError("Trùng từ SUBTLEX " + word)
            found[word] = dict(line=n, count=count, per_million=float(pm))
    rank, total = {}, 0
    for count in sorted(hist, reverse=True):
        rank[count] = total + 1
        total += hist[count]
    for item in found.values():
        item["rank"] = rank[item["count"]]
    return found
