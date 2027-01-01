#!/usr/bin/env bash
set -uo pipefail
root=$PWD
work=$(mktemp -d)
fail=0
check(){ echo "== $* =="; if "$@" >"$work/output" 2>&1; then cat "$work/output"; echo "OK $*"; else tail -50 "$work/output"; echo "FAILED $*"; fail=1; fi; }
check python3 v14/preserve.py
check node test.cjs
check node v11/test-browser-boot.cjs
check node v11/test-vocab-runtime.cjs
check node v11/test-grammar.cjs
check node v09/test-fsrs-web.cjs "$PWD/dist"
check python3 v09/test_tone_data.py
check python3 v12/test_context.py
check node v13/disclosure.cjs
check node v13/test.cjs
check node v13/holdout.cjs
check node v13/audio.cjs
check python3 -m py_compile tools/generate_audio_edge_tts.py
check git diff --check
cp -r dist v11 "$work/" && cd "$work" || exit 2
check node v11/test-session-drills.cjs
cd "$root" || exit 2
check node v12/test_runtime.cjs
check node v14/writing-drafts.cjs
check node v14/audio-route.cjs
check node v14/session-navigation.cjs
check node v14/retell-facts.cjs
check python3 v14/dark-contrast.py
check node v14/reading-focus.cjs
check python3 v14/stamp-test.py
check node v15/pacing.cjs
check node v15/reading-retries.cjs
check node v15/pinyin-feedback.cjs
check env REQUIRE_CLOSED_NEW=1 node v15/translation-challenge.cjs
check node v15/translation-holdout.cjs
check node v15/audio-resilience.cjs
check node v15/multi-tab-drafts.cjs
check node v15/study-conflict.cjs
check node v15/practice-backup.cjs
check node v15/progress-split.cjs
check node v15/lookup-search.cjs
check node v15/distractor-overlay.cjs
check node v15/lookup-cache.cjs
check env HANZI_AUDIO_AUDIT_DIR="$work/audio-audit" python3 v15/audio-integrity.py
check python3 v15/catalog-coverage.py
check node v15/vocab-extra-examples.cjs
check node v15/tone13.cjs
check node v15/tone24.cjs
check node v15/context-transfer.cjs
check node v15/initial-pairs.cjs
check node v15/retell-review.cjs
check node v15/reflex-hsk3.cjs
check node v15/distractor-l09.cjs
check node v15/listen-sequence.cjs
exit "$fail"
