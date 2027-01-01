# Hanzi Lab v0.5 — data-first, 2026-12-31

The current Site keeps the URL, learner_state format and localStorage key of v0.4. Raw 2,000-word source catalog and ambiguity queue are kept unchanged. AI contextual annotations are **overlays**, not human/native verified source records. Individual device-local reviews take precedence. 96 original pending HSK4 items now have preliminary study cards, and 361 of 904 automatically flagged existing meanings were rewritten as context-first study glosses (543 unflagged are not manually reviewed). The full original gloss remains available. 38 of the newly completed Sino-Vietnamese readings are supported by matched dictionary candidates and character-level sources; 58 are unverified suggestions. Six examples have explicitly labeled source corrections/alternatives.

All 1000 HSK4 source examples have AI-draft Vietnamese translations. Nine flagged source examples were separately blind back-translated from Vietnamese only by a second AI agent; the comparison in example_vi_blind_review.json retains ambiguity/source-quality flags. This is not native review. The 94 HSK4 grammar lessons are an authored division of the official November 2025 syllabus (printed pp. 392–394, PDF pp. 395–397), not an asserted official item count. 93 new lessons have distinct listening and production examples, current four legacy IDs and exercises preserved. Use grammar_crosswalk.json to inspect coverage. Every new grammar/example remains an AI draft.

Source data licenses continue to apply. See v03/README.md, dist/licenses/ and the official PDF: https://download.chinesetest.cn/newhsk-site/Syllabus/H_DG_1110.pdf. Do not scrape Hanzii or overwrite sources.

### Data and QA
- dist/hsk/vocab_master.json: source; v05/vocab_patch.json: separate AI annotations; v05/example_vi.json: source example translations.
- dist/hsk/grammar_master.json: 97 lessons (94 HSK4 + 3 prior HSK3); v05/grammar_ex.json: complete exercises.
- v05/vocab_audit.json, example_vi_blind_review.json, grammar_crosswalk.json: field-level review/limitations.
- v05/simulation.json and simulation_mixed.json: seed-based simulation, not learner data. 35 total attempts/day; 2 new default; 5 and 8 configurable. Introduce one grammar after 5 ranked vocabulary items, opt-ins first. No promise of 6-month coverage.

Run python v05/validate.py, python v05/pack.py, python stamp.py, node test.cjs, node test-v03.cjs. Optional audit reconstruction: audit_vocab.py then build_vocab_patch.py then merge_matched.py (preserve any existing manual edits). MIX=1 ACTUAL=1 APP_ORDER=1 node v05/simulate-v05.cjs reproduces the mixed simulation. Original authored translation/grammar inputs remain under v05; transfer exercise JSON is the canonical final data.
