from pathlib import Path
import json

d = Path("dist/hsk")


def read(name):
    return json.loads((d / (name + ".json")).read_text())


data = {
    k: read(v)
    for k, v in [
        ("words", "vocab_master"),
        ("chars", "hanzi_base"),
        ("queue", "ambiguity_queue"),
        ("info", "sources"),
    ]
}
data["simulation"] = json.loads(Path("v03/simulation.json").read_text())
Path("dist/catalog.js").write_text(
    "const HS=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
    encoding="utf8",
)
