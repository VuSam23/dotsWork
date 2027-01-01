from pathlib import Path
from build import normalize, readings, load


def run():
    p = Path("dist/hsk")
    vocab, hz, queue, meta = [
        load(p / (x + ".json"))
        for x in ["vocab_master", "hanzi_base", "ambiguity_queue", "sources"]
    ]
    assert readings("shéi/shuí") == ["shéi", "shuí"]
    assert normalize("an1 pai2") == normalize("ān-pái")
    assert normalize("lu:4") == normalize("lǜ")
    assert (
        len(vocab) == len({x["id"] for x in vocab}) == len({x["drill_id"] for x in vocab}) == 2000
    )
    assert (
        {x["source_id"] for x in vocab} == {x["hsk_number"] for x in vocab} == set(range(1, 2001))
    )
    chars = {h["id"]: h for h in hz}
    assert len(chars) == 1096
    pending = {x["id"] for x in vocab if x["status"] == "pending"}
    assert len(pending) == len(queue) and pending == {x["id"] for x in queue}
    for w in vocab:
        assert "".join(chars[c]["char"] for c in w["hanzi_ids"]) == w["hanzi"]
        assert w["hanzi"] in w["example"]["zh"]
        assert w["normalized_pinyin"] == readings(w["pinyin"])
        assert bool(w["meaning_vi"]) == (w["status"] == "matched")
        assert not w["audit"]["native_review"]["verified"]
    old = load("v03/legacy/vocab_master.json")
    for w in old:
        assert any(
            x["id"] == w["id"] and x["hanzi"] == w["hanzi"] and x["status"] == "matched"
            for x in vocab
        )
    assert {x["pinyin"] for x in vocab if x["hanzi"] == "得"} == {"de", "dé", "děi"}
    assert {x["homograph"] for x in vocab if x["hanzi"] == "会"} == {1, 2}
    assert {x["han_viet"] for x in vocab if x["hanzi"] in ["整理", "检查"]} == {
        "kiểm tra",
        "chỉnh lý",
    }
    assert all(c["han_viet"] for c in hz if any(c["char"] in w["hanzi"] for w in old))
    print("Passed catalog, ambiguity, source mapping, examples and legacy-ID checks.")


if __name__ == "__main__":
    run()
