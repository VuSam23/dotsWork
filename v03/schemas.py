"""Generate draft 2020-12 files for the public catalog and local backup format."""

import json
from pathlib import Path
from jsonschema import Draft202012Validator as Validator
from base import load, save

S = Path("v03/schemas")
S.mkdir(exist_ok=True)
D = Path("dist/hsk")


def obj(**props):
    return dict(type="object", required=list(props), properties=props, additionalProperties=False)


def array(item, n=0):
    return dict(type="array", items=item, minItems=n)


def maybe(item):
    return dict(anyOf=[item, dict(type="null")])


def integer(n=0, m=9000000000000):
    return dict(type="integer", minimum=n, maximum=m)


def entries(reg, val):
    return dict(type="object", propertyNames=dict(pattern=reg), additionalProperties=val)


s = {"type": "string"}
txt = {**s, "minLength": 1}
b = {"type": "boolean"}
idreg = "^(v|g)_[a-z0-9_]+$"
field = obj(verified=b, source=array(txt))


def generate():
    legacy = Path("v03/legacy")
    tier2 = load(legacy / "vocab_master.schema.json")["items"]["properties"]["tier2"]
    word = obj(
        id={**txt, "pattern": "^v_[a-z0-9_]+$"},
        source_id=integer(1, 2000),
        homograph=maybe(integer(1)),
        entry=txt,
        part_of_speech=s,
        drill_id=txt,
        example=obj(zh=txt, pinyin=txt, en=txt, source=txt),
        gloss_en=s,
        hanzi=txt,
        hanzi_ids=array(txt, 1),
        pinyin=txt,
        normalized_pinyin=array(txt, 1),
        hsk_number=integer(1, 2000),
        hsk_page=integer(77, 126),
        hsk30_level=integer(1, 4),
        pos_hsk=s,
        traditional=maybe(txt),
        han_viet=maybe(txt),
        meaning_vi=maybe(txt),
        tier1=obj(
            subtlex_rank=maybe(integer(1)),
            subtlex_per_million=maybe({"type": "number", "minimum": 0}),
            cedict_en=array(s),
            cc_line=maybe(integer(1)),
            cv_lines=array(integer(1)),
        ),
        audit=obj(
            pinyin=field, han_viet=field, meaning_vi=field, grammar=field, native_review=field
        ),
        status={"enum": ["matched", "pending"]},
        hanzii=txt,
    )
    word["properties"].update(tier2=tier2, pilot_vi=txt, pilot_han_viet=maybe(txt))
    hz = obj(
        unihan_candidate=array(txt),
        id=txt,
        char=txt,
        han_viet=array(txt),
        kai=maybe(s),
        via=maybe(s),
        pinyin=array(txt),
        radical=maybe(txt),
        ids=maybe(txt),
        strokes=maybe(integer(1)),
        hsk30_level=maybe(integer(1, 4)),
        handwrite_required=b,
        hanzii=txt,
        audit=obj(han_viet=field, native_review=field),
    )
    candidate = obj(
        pinyin=txt,
        traditional=txt,
        han_viet=maybe(txt),
        en=array(s),
        vi=array(s),
        cc_line=integer(1),
        cv_lines=array(integer(1)),
    )
    q = obj(
        id=txt,
        source_id=integer(1, 2000),
        homograph=maybe(integer(1)),
        pos=s,
        hanzi=txt,
        hsk_number=integer(1, 2000),
        pinyin=txt,
        normalized_pinyin=array(txt, 1),
        reasons=array(txt, 1),
        hanzii=txt,
        candidates=array(candidate),
        other_readings=array(candidate),
    )
    gram = load(legacy / "grammar_master.schema.json")
    ctx = load(legacy / "context_pack.schema.json")
    for sch in [gram["items"], ctx]:
        a = sch["properties"]["audit"]
        a["properties"]["fields"] = obj(grammar=field, native_review=field)
        a["required"].append("fields")
    ch = obj(
        streak=integer(),
        due=integer(1),
        attempts=integer(1),
        correct=integer(),
        recent={**array({"enum": ["pass", "hint", "fail"]}), "maxItems": 6},
        leech=b,
        last=integer(1),
    )
    learner = obj(
        schema_version={"const": "0.3.0"},
        id={"pattern": idreg, **txt},
        mode={"enum": ["cards", "talk", "listening", "production"]},
        rate={"enum": [0.7, 0.85, 1, 1.15, 1.3]},
        saved={**array(txt), "uniqueItems": True},
        daily_review_cap=integer(1, 200),
        daily_new_cap=integer(0, 50),
        days=entries(
            r"^\d{4}-\d\d-\d\d$",
            obj(count=integer(0, 200), introduced={**array(txt), "uniqueItems": True}),
        ),
        records=entries(idreg, {**entries("^(listening|production)$", ch), "minProperties": 1}),
        reviews=entries(
            "^v_[a-z0-9_]+$",
            obj(
                vi={**txt, "maxLength": 1000},
                hv={**s, "maxLength": 120},
                trad={**s, "maxLength": 40},
                py={**txt, "maxLength": 100},
                choice=integer(-1, 9999999),
                at=integer(1),
            ),
        ),
    )
    for k, sch in [
        ("vocab_master", array(word, 1)),
        ("hanzi_base", array(hz, 1)),
        ("ambiguity_queue", array(q)),
        ("grammar_master", gram),
        ("context_pack", ctx),
        ("learner_state", learner),
    ]:
        sch.update(title="Chinese Learning OS v0.3 · " + k)
        sch["$schema"] = "https://json-schema.org/draft/2020-12/schema"
        save(S / (k + ".schema.json"), sch)
        Validator.check_schema(sch)
        data = load(
            Path("v03/learner_state.initial.json")
            if k == "learner_state"
            else D / (("ctx_qc_001" if k == "context_pack" else k) + ".json")
        )
        errors = list(Validator(sch).iter_errors(data))
        print(k, len(errors), [(e.json_path, e.message[:80]) for e in errors[:3]])
        assert not errors


if __name__ == "__main__":
    generate()
