"""Build every numbered HSK item, retaining unresolved records outside the active deck."""

import gzip, json, sys, unicodedata, re, hashlib
from pathlib import Path
from urllib.parse import quote
from collections import Counter, defaultdict
from base import hsk, marked, frequencies, URLS, load


def normalize(text):
    text = unicodedata.normalize(
        "NFC", text.strip().casefold().replace("u:", "ü").replace("v", "ü")
    )
    text = re.sub(r"[a-zü]+[1-5]", lambda m: marked(m[0]), text)
    return re.sub("[’'·.\\s-]", "", text).replace("ɑ", "a").replace("ɡ", "g")


def readings(text):
    return list(dict.fromkeys(normalize(p) for p in re.split("[/／]", text) if p.strip()))


def dictionary(path, needed):
    result = defaultdict(list)
    op = gzip.open if path.suffix == ".gz" else open
    with op(path, "rt", encoding="utf-8-sig") as f:
        for n, line in enumerate(f, 1):
            if line.startswith("#"):
                continue
            m = re.fullmatch(r"(\S+) (\S+) \[([^\]]+)\] /(.+)/", line.strip())
            if not m or m[2] not in needed:
                continue
            p = normalize(m[3])
            result[m[2], p].append(dict(trad=m[1], pinyin=p, line=n, senses=m[4].split("/")))
    return result


def hanzii(t, kind="word"):
    return f"https://hanzii.net/search/{kind}/{quote(t)}?hl=vi"


def fields(**kwargs):
    return {k: dict(verified=bool(v[0]), source=v[1]) for k, v in kwargs.items()}


def dump(path, content):
    path.write_text(
        json.dumps(content, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n",
        encoding="utf8",
    )


def build(refs, old, out):
    out.mkdir(parents=True, exist_ok=True)
    rows, levels, writes, _ = hsk(refs / "hsk.pdf")
    tutor, drill = [
        sum([load(refs / f"{key}{i}.json") for i in range(1, 5)], []) for key in ("tutor", "drill")
    ]

    def signature(x):
        return (
            x["hanzi"],
            tuple(readings(x["pinyin"])),
            int(x["level"]),
            x.get("homograph", x.get("sense")),
        )

    drillmap = {signature(x): x for x in drill}
    pdfmap = {r["number"]: r for r in rows}
    assert len(drillmap) == len(tutor) == len({x["id"] for x in tutor}) == 2000
    cross = {}
    for base in tutor:
        extra = drillmap[signature(base)]
        idx = extra["no"]
        ref = pdfmap[idx]
        assert ref["word"] == base["hanzi"] and ref["level"] == int(base["level"])
        assert readings(ref["pinyin"]) == readings(extra["pinyin"])
        cross[idx] = base, extra
    assert len(cross) == 2000
    rows = [pdfmap[drillmap[signature(x)]["no"]] for x in sorted(tutor, key=lambda x: x["id"])]
    wanted = {r["word"] for r in rows}
    chars = set("".join(wanted)) | set(levels)
    freq = frequencies(refs / "subtlex.zip", wanted)
    cc = dictionary(refs / "cedict.gz", wanted)
    cv = dictionary(refs / "cv.u8", wanted)
    byword = defaultdict(list)
    for (w, py), items in cc.items():
        byword[w].extend(items)
    kai = {
        r["hanzi"]: r["sinoViet"].lower().strip()
        for r in load(refs / "characters.json")
        if r["sinoViet"]
    }
    oc = {}
    with gzip.open(refs / "chars.jsonl.gz", "rt", encoding="utf8") as f:
        for line in f:
            r = json.loads(line)
            if r["char"] in chars:
                oc[r["char"]] = r
    wordhv = {}
    with gzip.open(refs / "entries.jsonl.gz", "rt", encoding="utf8") as f:
        for line in f:
            r = json.loads(line)
            if r["simp"] in wanted:
                wordhv[r["simp"], r["trad"], normalize(r["pinyin"])] = r.get("hanviet", [])
    mmh = {}
    with open(refs / "dictionary.txt", encoding="utf8") as f:
        for line in f:
            r = json.loads(line)
            if r["character"] in chars:
                mmh[r["character"]] = r
    hz = {}
    for c in sorted(chars):
        info = oc.get(c, {})
        primary = info.get("hanviet", {})
        hv = (
            primary.get("readings", [])
            if primary.get("src") in ("thieu-chuu", "correction")
            else []
        )
        second = kai.get(c)
        val = hv or ([second] if second else [])
        sources = ([primary["src"]] if hv else []) + (["kaihanzi"] if second else [])
        data = mmh.get(c, {})
        # kVietnamese also contains Nôm readings. Keep fallback candidates separate.
        fallback = primary.get("readings", []) if primary.get("src") == "unihan" and not val else []
        hz[c] = dict(
            unihan_candidate=fallback,
            id="hz_" + c,
            char=c,
            han_viet=val,
            kai=second,
            via=primary.get("via"),
            pinyin=data.get("pinyin", []),
            radical=data.get("radical"),
            ids=data.get("decomposition"),
            strokes=len(data.get("matches", [])) or None,
            hsk30_level=levels.get(c, {}).get("level"),
            handwrite_required=c in writes,
            hanzii=hanzii(c, "kanji"),
            audit=fields(han_viet=(bool(hv and second in hv), sources), native_review=(False, [])),
        )

    def candidate(t, entry):
        py = entry["pinyin"]
        trad = entry["trad"]
        vi = [r for r in cv[t, py] if r["trad"] == trad]
        parts = wordhv.get((t, trad, py), [])
        readings = []
        for j, ch in enumerate(t):
            part = parts[j] if len(parts) == len(t) and parts[j]["char"] == ch else {}
            v = part.get("readings", []) if part.get("src") in ("thieu-chuu", "correction") else []
            if not v and len(hz[ch]["han_viet"]) == 1:
                v = hz[ch]["han_viet"]
            readings.append(v[0] if v else "")
        hv = " ".join(readings) if all(readings) else None
        return dict(
            pinyin=py,
            traditional=trad,
            han_viet=hv,
            en=entry["senses"],
            vi=vi[0]["senses"] if len(vi) == 1 else [],
            cc_line=entry["line"],
            cv_lines=[r["line"] for r in vi],
        )

    pilot = load(old / "vocab_master.json")
    legacy = {(r["hanzi"], normalize(r["pinyin"])): r for r in pilot}
    counts = Counter((r["word"], py) for r in rows for py in readings(r["pinyin"]))
    outrows = []
    queue = []
    for r in rows:
        base, extra = cross[r["number"]]
        t = r["word"]
        keys = readings(r["pinyin"])
        matches = [candidate(t, h) for key in keys for h in cc[t, key]]
        legacyrow = legacy.get((t, keys[0]))
        key = legacyrow["id"] if legacyrow else "v_hsk25_" + str(base["id"]).zfill(4)
        reasons = []
        if any(counts[t, p] > 1 for p in keys):
            reasons.append("same_key")
        if not matches:
            reasons.append("no_match")
        if len(matches) > 1:
            reasons.append("multiple_candidates")
        if len(matches) == 1 and not matches[0]["vi"]:
            reasons.append("check_vi")
        if len(matches) == 1 and len(matches[0]["traditional"]) != len(t):
            reasons.append("character_alignment")
        chosen = matches[0] if not reasons else {}
        if reasons:
            queue.append(
                dict(
                    id=key,
                    source_id=base["id"],
                    homograph=base["homograph"],
                    pos=base["part_of_speech"],
                    hanzi=t,
                    hsk_number=r["number"],
                    pinyin=r["pinyin"],
                    normalized_pinyin=keys,
                    reasons=reasons,
                    hanzii=hanzii(t),
                    candidates=matches,
                    other_readings=[] if matches else [candidate(t, h) for h in byword[t]],
                )
            )
        f = freq.get(t, {})
        vi = chosen.get("vi", [])
        hv = chosen.get("han_viet")
        approved = bool(
            hv
            and all(
                hz[c]["audit"]["han_viet"]["verified"] and len(hz[c]["han_viet"]) == 1 for c in t
            )
        )
        approved = approved and all(
            hz[ch]["han_viet"][0] == snd for ch, snd in zip(t, hv.split(), strict=True)
        )
        item = dict(
            id=key,
            source_id=base["id"],
            homograph=base["homograph"],
            entry=base["entry"],
            part_of_speech=base["part_of_speech"],
            drill_id=extra["id"],
            example=dict(
                zh=extra["example_zh"],
                pinyin=extra["example_pinyin"],
                en=extra["example_en"],
                source="hsk3-vocabulary",
            ),
            gloss_en=extra["en"],
            hanzi=t,
            hanzi_ids=["hz_" + c for c in t],
            pinyin=r["pinyin"],
            normalized_pinyin=keys,
            hsk_number=r["number"],
            hsk_page=r["page"],
            hsk30_level=r["level"],
            pos_hsk=r["pos"],
            traditional=chosen.get("traditional"),
            han_viet=hv,
            meaning_vi=" · ".join(vi) or None,
            tier1=dict(
                subtlex_rank=f.get("rank"),
                subtlex_per_million=f.get("per_million"),
                cedict_en=chosen.get("en", []),
                cc_line=chosen.get("cc_line"),
                cv_lines=chosen.get("cv_lines", []),
            ),
            audit=fields(
                pinyin=(bool(matches), ["hsk30-2025"] + (["cc-cedict"] if matches else [])),
                han_viet=(approved, ["OpenCidian", "hanzi_base"] if hv else []),
                meaning_vi=(False, ["cvdict"] if vi else []),
                grammar=(False, []),
                native_review=(False, []),
            ),
            status="pending" if reasons else "matched",
            hanzii=hanzii(t),
        )
        if legacyrow:
            item["tier2"] = legacyrow["tier2"]
            item["pilot_vi"] = legacyrow["meaning_vi"]
            item["pilot_han_viet"] = legacyrow["han_viet"]
        outrows.append(item)
    gram = load(old / "grammar_master.json")
    for r in gram:
        r["audit"]["fields"] = fields(
            grammar=(False, r["audit"]["source"]), native_review=(False, [])
        )
    ctx = load(old / "context_packs/ctx_qc_001.json")
    ctx["audit"]["fields"] = fields(grammar=(False, ["pilot"]), native_review=(False, []))
    assert len(set(w["id"] for w in outrows)) == len(rows) == 2000
    assert set([p["id"] for p in pilot]) <= {w["id"] for w in outrows}
    stats = {
        "total": len(rows),
        "written_forms": len(wanted),
        "matched": len(rows) - len(queue),
        "pending": len(queue),
        "reasons": dict(Counter(x for r in queue for x in r["reasons"])),
        "levels": dict(Counter(w["hsk30_level"] for w in outrows)),
        "chars": len(hz),
        "chars_hv": sum(bool(c["han_viet"]) for c in hz.values()),
        "words_hv": sum(bool(w["han_viet"]) for w in outrows),
        "freq": sum(bool(w["tier1"]["subtlex_rank"]) for w in outrows),
        "multi_sense": sum(len(w["tier1"]["cedict_en"]) > 1 for w in outrows),
        "hv_crosschecked": sum(w["audit"]["han_viet"]["verified"] for w in outrows),
    }
    stats["different_ids"] = sum(r["source_id"] != r["hsk_number"] for r in outrows)
    stats["examples"] = sum(r["hanzi"] in r["example"]["zh"] for r in outrows)
    raw = load(refs / "urls.json")
    urls = {
        **URLS,
        **load(refs / "hskrefs.json"),
        "cv.u8": "https://raw.githubusercontent.com/ph0ngp/CVDICT/master/CVDICT.u8",
        **{
            k: raw[k]
            for k in ["chars.jsonl.gz", "entries.jsonl.gz", "characters.json", "meta.json"]
        },
    }
    meta = dict(
        stats=stats,
        files={
            k: dict(url=v, sha256=hashlib.sha256((refs / k).read_bytes()).hexdigest())
            for k, v in urls.items()
        },
        attribution=load(refs / "meta.json")["license"]["attribution"],
        edition="2025-11",
    )
    for name, obj in [
        ("vocab_master", outrows),
        ("hanzi_base", list(hz.values())),
        ("grammar_master", gram),
        ("ambiguity_queue", queue),
        ("sources", meta),
        ("ctx_qc_001", ctx),
    ]:
        dump(out / (name + ".json"), obj)
    print(stats)


if __name__ == "__main__":
    build(*map(Path, sys.argv[1:]))
