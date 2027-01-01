# Hanzi Lab v0.9 — one continuous v0.6–v0.9 run
No original HSK source words were added or removed. The graded learning profile remains local to each browser. FSRS-7 is the official, pinned, bundled ts-fsrs 6.0.1 UMD; no synthetic review events ever enter learner state. See FSRS-INTEGRATION.md, dist/licenses and the v0.6 simulation reports (simulated workload, not observed retention). The v0.6 all-skill release is authorized notwithstanding 80% simulated gate failure. New profile default review cap 60 (35/60/80 presets), existing caps kept; FSRS retention target 0.90, both modes, fixed legacy due until first real review. Storage quota is finite; warnings and original/current export buttons protect existing stored data if a write fails. At high review caps use periodic JSON backups.

## Language data
Source records in dist/hsk/vocab_master.json remain unchanged. v05/vocab_patch.json is the 457-record prior AI overlay; v09/vocab_remaining.json covers the other 543. Original meanings preserved. han_viet_review.json: 58 examined, 24 single-character two-source matches, 34 null (10 component suggestions, 24 other conflicts/absences). blind_zh.json froze before origin access; SHA-256 in blind_zh.sha256; blind_audit.json flags 25 of 1000 as needs_review (not all definite errors). All linguistic work AI review, no native review. word_metadata.json is the full second contextual review, with initial baseline retained. tone_data.json separates HSK Pinyin from dictionary lexical pattern and conditional sandhi; unknown surface pronunciation remains null. Grammar files retain 97 total IDs, 94 HSK4 distinct example/contrast/listening/production; context packs add 96 original lines across 12 topics with three exercises each, TTS only. See needs_review.json and field_review_status.json for individual status and summary.json for counts.

## Interchange
SCT2_sample.json and Listening4_sample.json (plus all-pack files) are target-specific proposed one-way JSON contracts. They retain source IDs/version and validate against adapter_contracts.json. Neither actual external app nor its real input schema/sample was available, so compatibility / import execution is unverified; no claim of successful import. Exports include no private learner state. Files can be downloaded through the existing test page.

## Re-run tests from repository root
- Python 3 with jsonschema; Node.js 24+.
- python v09/validate.py
- python v09/adapters.py
- python v09/pack.py && python stamp.py
- node test.cjs
- node v09/test-fsrs-web.cjs "$PWD/dist"
- node v09/test-browser-boot.cjs "$PWD/dist" "$PWD/dist/icons.js"
- python v09/test_tone_data.py
- python v03/check.py
- node test-v03.cjs (historical fixed-scheduler regression)
- python v05/validate.py (historical data invariants)
Data-authoring scripts retain original text/JSON decisions in this directory. For fresh Unihan and CC-CEDICT audit extraction use the recorded version/hash and official source URLs (downloaded third-party full source archives are not copied into this project ZIP). Repository code is already integrated; patch-existing.py is retained as a historical integration reference, not a script to run on this version. dist/ serves static without a build.
