"""Deterministic v1.1 context patch. Run from any directory; never edits v1.0."""
import copy
import json
import pathlib
import re
from collections import Counter
from hashlib import sha256

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
BASE = REPO / "v10" / "contexts.json"
DATA = REPO / "dist" / "hsk"

def load(f):
    return json.loads(f.read_text(encoding="utf-8"))

def dump(f, value):
    f.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def hashfile(f):
    return sha256(f.read_bytes()).hexdigest()

base_hash = hashfile(BASE)
original = load(BASE)
contexts = copy.deepcopy(original)
old = {p["pack_id"]: p for p in original}
by_pack = {p["pack_id"]: p for p in contexts}
vocab = {w["id"]: w for w in load(DATA / "vocab_master.json")}
gids = {g["id"] for g in load(DATA / "grammar_master.json")}
changes = []

def set_field(obj, field, value, path, pid):
    prior = copy.deepcopy(obj[field])
    if prior != value:
        changes.append({"pack_id": pid, "path": path, "before": prior, "after": copy.deepcopy(value)})
        obj[field] = value

def pack_field(pid, field, value):
    set_field(by_pack[pid], field, value, field, pid)

def line_field(pid, index, field, value):
    fieldpath = f"items[{index}].{field}"
    set_field(by_pack[pid]["items"][index], field, value, fieldpath, pid)

def q_field(pid, qi, field, value):
    q = by_pack[pid]["reading_questions"][qi]
    set_field(q, field, value, f"reading_questions[{qi}].{field}", pid)

def change_q(pid, qi, question):
    for key, val in question.items():
        q_field(pid, qi, key, val)

def speak(pid, zh, vi):
    sp = by_pack[pid]["speaking"]
    set_field(sp, "model_zh", zh, "speaking.model_zh", pid)
    set_field(sp, "model_vi", vi, "speaking.model_vi", pid)

# (1) title mismatch: both the title and topic selector use matching content.
pid = "ctx_airport_010"
new_title = "Sân bay: thông báo đổi giờ lên máy bay và nối chuyến"
for field in ("title", "topic"):
    pack_field(pid, field, new_title)

# (2) climate/weather: preserve original line ID, replace precisely one lexical token
# and derive display text and vocabulary links from its corrected tokens.
pid = "ctx_coldweather_010"
l01 = by_pack[pid]["items"][0]
assert l01["line_id"] == "ctx_coldweather_010_l01" and l01["zh"].count("气候") == 1
tokens = copy.deepcopy(l01["tokens"])
new_word = vocab["v_hsk25_0208"]
assert new_word["hanzi"] == "天气" and new_word["pinyin"] == "tiānqì"
matches = [i for i, t in enumerate(tokens) if t["t"] == "气候"]
assert len(matches) == 1
assert tokens[matches[0]]["v_id"] == "v_hsk25_1571"
tokens[matches[0]] = {"t": new_word["hanzi"], "p": new_word["pinyin"], "v_id": new_word["id"]}
line_field(pid, 0, "tokens", tokens)
line_field(pid, 0, "zh", "".join(t["t"] for t in tokens))
line_field(pid, 0, "vocab_ids", list(dict.fromkeys(t["v_id"] for t in tokens if t["v_id"])))

# (3) bank Q1 exact identity document. Align the speaking model and fix the
# corresponding Vietnamese wording, without touching the Chinese source body.
pid = "ctx_bank_010"
q = by_pack[pid]["reading_questions"][0]
assert q["options_zh"][q["answer_index"]].startswith("身份、")
options_zh = q["options_zh"].copy()
options_vi = q["options_vi"].copy()
options_zh[q["answer_index"]] = "身份证、国籍和工作单位等信息"
options_vi[q["answer_index"]] = "Căn cước, quốc tịch, đơn vị công tác và các thông tin khác"
change_q(pid, 0, {"options_zh": options_zh, "options_vi": options_vi,
    "explanation_vi": "Dòng thứ hai yêu cầu cung cấp căn cước (身份证), quốc tịch và thông tin đơn vị công tác; 身份 chỉ danh tính/thân phận, không phải giấy tờ."})
line_field(pid, 0, "vi", "Chào quý vị, về đơn quý vị nộp hôm qua, chúng tôi đã nhận được tài liệu quý vị gửi.")
speak(pid,
      by_pack[pid]["speaking"]["model_zh"].replace("提供身份、", "提供身份证、"),
      by_pack[pid]["speaking"]["model_vi"].replace("thông tin danh tính, quốc tịch", "căn cước, quốc tịch"))

# (4) theater Q2 asks for the right statement, not an action.
pid = "ctx_theater_010"
change_q(pid, 1, {
    "question_zh": "关于参观大厅里的作品，哪项正确？",
    "question_vi": "Điều nào đúng về việc xem các tác phẩm trong sảnh?",
})

# (5) speaking samples contain all required target lexemes or both parts of the
# displayed discontinuous grammar expression, with consistent translations.
speak("ctx_sports_010",
    "昨天学校举行了排球比赛，我和同学一起参赛。比赛开始以前，我因为对方很强而感到紧张。尽管我们有些担心，但是队长和教练一直鼓励大家。最后，大家互相帮助，终于赢得比赛，还受到了老师的表扬。这次经历让我知道互相帮助很重要，也给了我参加下一次比赛的信心。",
    "Hôm qua trường tổ chức giải bóng chuyền, tôi cùng các bạn tham gia thi đấu. Trước trận tôi căng thẳng vì đối phương mạnh. Dù hơi lo nhưng đội trưởng và huấn luyện viên luôn động viên mọi người. Cuối cùng, chúng tôi hỗ trợ lẫn nhau và đã thắng trận, còn được thầy khen ngợi. Trải nghiệm này giúp tôi hiểu rằng hỗ trợ lẫn nhau rất quan trọng, đồng thời tiếp thêm tự tin cho tôi tham gia trận sau.")
speak("ctx_family_010",
    "我的一个亲戚有个女儿，她性格很害羞，平常不太敢跟别人打招呼。她的母亲却既活泼又友好。有一次我和父亲到她家看望她们，我们一起教这个小姑娘弹琴。母亲很会和人交流，女儿做事很认真，母女俩各有自己的优点。后来小姑娘慢慢有了信心，还邀请我们下次再来。",
    "Tôi có một cô bé họ hàng khá nhút nhát, thường ít dám chào hỏi người khác. Mẹ em lại vừa hoạt bát vừa thân thiện. Một lần tôi và bố đến thăm nhà họ, chúng tôi cùng dạy cô bé chơi đàn. Mẹ của em giỏi giao tiếp, cô bé thì làm việc rất chăm chú; hai mẹ con đều có ưu điểm riêng. Sau đó cô bé dần tự tin hơn, còn mời chúng tôi lần sau lại đến.")
speak("ctx_goals_010",
    "小时候我的理想是当一名作家，现在我更加喜欢教育工作。我希望将来能够成为一名优秀的教师，所以正在努力学习。我的目标不是马上获得成功，而是每天提高自己的能力。学习中即使遇到失败，我也要认真总结经验。无论面对什么困难，我都不会轻易放弃。只要有信心、耐心和实际行动，我就有机会实现梦想。",
    "Khi nhỏ lý tưởng của tôi là trở thành nhà văn, nay tôi thích công việc giáo dục hơn. Tôi mong sau này trở thành một giáo viên giỏi nên đang cố gắng học. Mục tiêu không phải thành công ngay mà là nâng cao năng lực mỗi ngày. Trong học tập, dù gặp thất bại, tôi cũng phải nghiêm túc rút kinh nghiệm. Dù gặp khó khăn gì, tôi đều không bỏ cuộc dễ dàng. Chỉ cần có niềm tin, sự kiên nhẫn và hành động thực tế, tôi sẽ có cơ hội thực hiện ước mơ.")

# (6) ask passage-dependent details rather than the answer shown in the title.
# Correct answers are moved to C, previously underrepresented, without changing
# the number of choices/questions or any source passage.
change_q("ctx_birthday_010", 0, {
    "question_zh": "关于聚会的安排，哪项正确？",
    "question_vi": "Điều nào đúng về lịch trình buổi gặp mặt?",
    "options_zh": [
        "先去餐厅吃饭，再回家听音乐",
        "在家里活动，晚餐也在家里吃",
        "先在家里活动，晚上去附近的餐厅吃饭",
    ],
    "options_vi": [
        "Đến nhà hàng ăn trước rồi về nhà nghe nhạc",
        "Hoạt động ở nhà và ăn tối ở nhà",
        "Hoạt động ở nhà trước, tối đến nhà hàng gần đó ăn",
    ],
    "answer_index": 2,
    "explanation_vi": "Dòng 2 nêu hoạt động ban đầu trong phòng khách; dòng 3 nói bữa tối ở nhà hàng gần đó. Tiêu đề không cho biết trình tự hay nơi ăn.",
})
change_q("ctx_lostbag_010", 0, {
    "question_zh": "旅客把东西忘在了哪里？",
    "question_vi": "Hành khách để quên đồ ở đâu?",
    "options_zh": [
        "车站的候车室里",
        "动车的行李架上",
        "动车的座位上",
    ],
    "options_vi": [
        "Trong phòng chờ ở ga",
        "Trên giá để hành lý của tàu cao tốc",
        "Trên ghế của tàu cao tốc",
    ],
    "answer_index": 2,
    "explanation_vi": "Dòng đầu có câu 把背包忘在座位上了: để quên ba lô trên ghế tàu. Tiêu đề chỉ cho biết có ba lô bị mất, không cho biết nơi bỏ quên.",
})

# (7) market Q2 tests HOW the learning is strengthened, precisely as the body.
pid = "ctx_market_010"
q = by_pack[pid]["reading_questions"][1]
options_zh = q["options_zh"].copy()
options_vi = q["options_vi"].copy()
options_zh[q["answer_index"]] = "怎么加强技术学习"
options_vi[q["answer_index"]] = "Tăng cường việc học kỹ thuật như thế nào"
change_q(pid, 1, {"options_zh": options_zh, "options_vi": options_vi,
    "explanation_vi": "Dòng 5 nêu 怎么加强技术学习是解决问题的关键: cách tăng cường học kỹ thuật là mấu chốt giải quyết vấn đề."})

# Keep legacy alias in sync for both runtime lookup paths.
for p in contexts:
    set_field(p, "reading", copy.deepcopy(p["reading_questions"][0]), "reading", p["pack_id"])

def all_required(speaking):
    for phrase in speaking["required_phrases"]:
        parts = [x for x in re.split(r"[…\.]+", phrase["zh"]) if x]
        regex = ".*?".join(re.escape(x) for x in parts)
        assert re.search(regex, speaking["model_zh"]), (phrase, speaking["model_zh"])
for pid in ("ctx_sports_010", "ctx_family_010", "ctx_goals_010"):
    all_required(by_pack[pid]["speaking"])

# Regression requirements: maintain all pack/line IDs, schema, answer integrity,
# token joins, pinyin for every lexical token, HSK ID relation, coverage.
assert len(contexts) == 33 and list(by_pack) == list(old)
assert [l["line_id"] for p in contexts for l in p["items"]] == [
    l["line_id"] for p in original for l in p["items"]
]
assert all(p == old[p["pack_id"]] for p in contexts[:12]), "v0.9 legacy context data changed"
assert len({l["line_id"] for p in contexts for l in p["items"]}) == 222
assert all(
    p["audio"]["kind"] == "tts" and p["audio"]["native_audio"] is False
    and p["audio"]["timestamps"] is None and p["audit"]["native_reviewed"] is False
    for p in contexts
)
coverage = []
exposed = set()
correct_pos = Counter()
qcount = 0
cjk = re.compile("[\u3400-\u9fff]")
for p in contexts:
    assert p["target_grammar_id"] in gids and p["rewrite"]["grammar_id"] == p["target_grammar_id"]
    assert p["reading"] == p["reading_questions"][0]
    for q in p["reading_questions"]:
        qcount += 1
        assert q["question_zh"] and q["question_vi"] and q["explanation_vi"]
        assert len(q["options_zh"]) == len(q["options_vi"]) == 3 and len(set(q["options_zh"])) == 3
        assert 0 <= q["answer_index"] < 3
        correct_pos[q["answer_index"]] += 1
    lex = []
    for l in p["items"]:
        assert "".join(t["t"] for t in l["tokens"]) == l["zh"] and l["vi"]
        assert set(l["grammar_ids"]) <= gids
        ids = set()
        for t in l["tokens"]:
            if not cjk.search(t["t"]): continue
            assert t["p"] and "/" not in t["p"], t
            lex.append(t)
            if t["v_id"]:
                w = vocab[t["v_id"]]
                assert w["hanzi"] == t["t"], (l["line_id"], t)
                ids.add(t["v_id"])
                if w["hsk30_level"] == 4:
                    exposed.add(t["v_id"])
        assert ids == set(l["vocab_ids"])
    matched = sum(bool(t["v_id"]) for t in lex)
    assert matched / len(lex) >= .95
    coverage.append({"pack_id": p["pack_id"], "matched": matched, "total": len(lex),
                     "coverage": round(100 * matched / len(lex), 2)})

assert len(exposed) >= 500 and qcount == 66
assert hashfile(BASE) == base_hash
assert "天气比今天更加寒冷" in l01["zh"] and "气候" not in l01["zh"]
assert any(t == {"t": "天气", "p": "tiānqì", "v_id": "v_hsk25_0208"} for t in l01["tokens"])
for pid, qi, answer in [
    ("ctx_bank_010", 0, "身份证、国籍和工作单位等信息"),
    ("ctx_theater_010", 1, "可以免费参观"),
    ("ctx_market_010", 1, "怎么加强技术学习"),
    ("ctx_birthday_010", 0, "先在家里活动，晚上去附近的餐厅吃饭"),
    ("ctx_lostbag_010", 0, "动车的座位上"),
]:
    q = by_pack[pid]["reading_questions"][qi]
    assert q["options_zh"][q["answer_index"]] == answer
assert "大厅里的作品，哪项正确" in by_pack["ctx_theater_010"]["reading_questions"][1]["question_zh"]
assert "登机时间" in by_pack["ctx_airport_010"]["items"][2]["zh"]

report = {
    "source": "v10/contexts.json",
    "source_sha256": base_hash,
    "updated_pack_ids": sorted({p["pack_id"] for p in changes}),
    "changed_fields": len(changes),
    "context_packs": len(contexts),
    "context_lines": 222,
    "chinese_reading_questions": qcount,
    "hsk4_unique_context": len(exposed),
    "hsk1_4_token_coverage": round(100 * sum(c["matched"] for c in coverage) / sum(c["total"] for c in coverage), 2),
    "context_min_coverage": min(c["coverage"] for c in coverage),
    "context_coverage": coverage,
    "answer_position_distribution": {chr(i + 65): correct_pos[i] for i in range(3)},
    "unique_hsk4_ids": sorted(exposed),
    "native_reviewed_count": 0,
    "validation": [
        "all 33 original pack IDs and 222 original line IDs preserved",
        "all first 12 context packs unchanged (including v0.9 body)",
        "66 reading questions, exact reading alias synchronization, all keys valid",
        "all 3 corrected speaking models contain each required phrase or paired structure",
        "exact token joins and contextual lexical pinyin present; weather token changed 气候/qìhòu to 天气/tiānqì",
        "every matched token resolves to HSK canonical ID and every line vocab_ids equals token IDs",
        "each pack coverage at least 95%; >=500 unique HSK4 IDs",
        "source v10 SHA256 unchanged, no native audio/review fabricated",
        "language edits are AI-reviewed and regression tests are structural, not native review"
    ]
}
dump(HERE / "contexts.json", contexts)
dump(HERE / "context_changes.json", {"source_sha256": base_hash, "changes": changes})
dump(HERE / "context_audit.json", report)
print(json.dumps({k:v for k,v in report.items() if k not in ("context_coverage","unique_hsk4_ids")}, ensure_ascii=False, indent=2))
