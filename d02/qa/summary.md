# D-02 release QA — 2027-01-01
- Base main 56aeb9d and Site21 v1.4.6; input auto 9e03aa0. Review: 657 items, 344 PASS / 312 FIXED / 1 HOLD 嗯, 0 REJECT. Runtime 656 items in 76/77 lessons, 1312 new MP3/1312 required. 95 source-based VI suggestions + 1 hold in ledger, no catalog replacement.
- All 1312 MP3 decoded and checked by exact source/text/voice/SHA and duration. 616 existing MP3 byte-identical. Browser played real newly mapped question/model, stop/replay, reveal gated by audio completion; fallback test uses simulated unavailable voice plus explicit read switching.
- Original raw regression 46/47, before and after only approved P1 hash mismatch: 512 locked exact except clip 60 SHA new c3300cec72d7f0154d34cef94c6a6a6850e3bcae75e9e7e27d8c2d911ab7734d. Historical fixture PASS; no changes to baseline assertions.
- Full 77 lesson routes, 656 linked IDs, 4 Chromium viewport/theme D02 cases, 4 existing tabs/old browser cases, no horizontal overflow or JS/console errors; exact FSRS bytes retained after D02 actions; draft restore, merge only missing IDs, conflict retained. Original 77-draft backup tests pass when accepting the actual existing skip-writing confirmation; raw unmodified backup fixture lacks that click in baseline.
- 25-minute session test: one optional transfer task for one practiced word, no extra FSRS review and no phase deadline extension. No human learning efficacy claim; AI review, native review pending; Edge TTS not native-listener validated.
- Screenshots under before/after, log filenames describe precise run. The candidate is fully additive except limited UI/backup integration. Existing 150 D02 source rows and D05/D06 files byte-identical. No auto or auto-depth modifications.

- All 9 original UI cases passed; full final original browser and D02 browser rerun after final data/audio stamp PASS.

- Publication verified Site 22 and dc61f8c at the old public URL. 4/4 live Chrome disposable viewports/themes, each four tabs plus actual D02 and mapped audio; revision 387bcd2f25ef.
