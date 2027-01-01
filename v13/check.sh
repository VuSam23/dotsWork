#!/usr/bin/env bash
# Run from repo root. Historical snapshots require the original Git repository.
set -uo pipefail
root=$PWD
work=$(mktemp -d)
echo "Temporary test reports in $work"
fail=0
check(){
 echo "== $* =="
 if "$@" >"$work/output" 2>&1; then cat "$work/output"; echo "OK $*"; else tail -n 22 "$work/output"|cut -c1-260; echo "FAILED $*"; fail=1; fi
}
if [[ ${1:-} == history ]]; then
 for h in 41cb38f f195aaf e450242; do
 mkdir "$work/$h" && git archive "$h" | tar -xC "$work/$h" || exit 2
 cd "$work/$h" || exit 2
 case "$h" in
 41cb38f) check python v03/check.py; check python v05/validate.py; check python v09/validate.py; check node test-v03.cjs; check node v09/test-browser-boot.cjs ;;
 f195aaf) check node v10/test-learning.cjs ;;
 e450242) check env GIT_DIR="$root/.git" node context-expansion/test.cjs ;;
 esac
 cd "$root" || exit 2
 done
else
 check node test.cjs
 check node v11/test-browser-boot.cjs
 check node v11/test-vocab-runtime.cjs
 check node v11/test-grammar.cjs
 check node v09/test-fsrs-web.cjs "$PWD/dist"
 check python v09/test_tone_data.py
 check python v12/test_context.py
 check python v13/preserve.py
 check node v13/disclosure.cjs
 check node v13/test.cjs
 check node v13/holdout.cjs
 check node v13/audio.cjs
 check python -m py_compile tools/generate_audio_edge_tts.py
 check git diff --check
 cp -r dist v11 "$work/" && cd "$work" || exit 2
 check node v11/test-session-drills.cjs
 cd "$root" || exit 2
 check node v12/test_runtime.cjs
fi
exit "$fail"
