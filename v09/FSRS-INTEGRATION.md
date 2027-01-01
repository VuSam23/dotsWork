# v0.6 FSRS-7 browser integration, isolated artifacts (schema retained through v0.9)

This directory is a tested candidate, not a publication. The source repository was **not edited** by this task. Root may apply the targeted patch to the final staging checkout after reviewing other v0.7–v0.9 changes.

## Integration

1. Preserve all existing source/data changes and existing origin (localStorage key remains hanzi-lab:study). Do not replace app.js or library.js with old fixture copies.
2. Apply targeted source modifications and install three files + licenses:

    python /tmp/hanzi-v09/fsrs_web/patch-existing.py /path/to/staging-checkout

   The script prepares all substitutions in memory and checks exact single anchors before making changes. If one fails, no files changed: manually merge the relevant narrow changes in the patch script. This avoids overwriting other work. The script does not set site version, stamp or deploy.
3. Classic index order must be: icon / lesson / catalog; vendor-fsrs-6.0.1.js, scheduler.js, book.js, library.js, fsrs-boot.js. **Remove direct app.js script tag.** fsrs-boot starts app.js with the current revision query only after Engine.ready (official package asynchronous init) completes. After app initial render and warning, set globalThis.HanziAppReady=true; boot confirms sentinel before enabling settings. Do not load app twice. Startup failure shows warning without reading/writing a learner profile.
4. Root should run stamp.py once after final version/content edits. Update visible version on published app separately and preserve existing progress/data IDs. Use same schema 0.6.0 through later presentation/content-only versions 0.7–0.9.
5. App changes: Engine.configureLimits(state,cap,newCap) instead of direct assignment; settings includes buttons cap-preset 35/60/80 (set input only, user save remains explicit). Current custom cap remains editable 1–200 and is never silently reset. New-profile default 60, new-items default 2 unchanged. All HSK4 vocabulary and grammar retain both hearing/production modes, no priority tier policy.
6. Existing v0.5 simulations in report are explicitly labelled historical fixed-schedule results. Replace/more current simulation interpretation if root has a separate validated report; do not present old fixed 35 simulation as current FSRS.
7. On startup read localStorage but do not write migration until an actual user save. If parse fails, preserve bytes and prevent writing over old profile; user can export original raw file or temporary new profile. Save quota failure leaves prior bytes intact (browser atomic setItem) and displays persistent warning and two export buttons; beforeunload guard warns about unsaved state; explicit successful backup restore clears warning. Import limit 20 MiB so larger local exports can at least be parsed before attempting storage.

## Source and pin

- Official ts-fsrs 6.0.1 from npm, FSRS-7 model. Vendor UMD copied byte-for-byte from installed package dist/index.umd.js; bundled srs-kit 1.0.1 dependency. Vendor SHA256 7dafe9005eba7361242f380c267ac82570a1db4dbc73a57102d9ff0a5ae8c32c. package-lock-official.json contains source URLs and tarball SHA512. MIT license for ts-fsrs, BSD-3-Clause for srs-kit, both included. Source https://github.com/open-spaced-repetition/ts-fsrs. No runtime external CDN.
- desiredRetention .90 all grades; FSRS-7 default model weights; enableShortTerm true; explicit learningSteps/relearningSteps empty, fuzz false, max interval 36500, allowModelOverride false: same validated prototype config, not every default. User review dueAt uses official exact Date (no fixed interval after FSRS state exists). pass=Good (3); fail and hint=Again (1).
- Legacy schedule: exact prior aggregate last/due and attempt/correct counts preserved in records. Old 0.2 (unversioned required id/mode/saved/records/rate), 0.3, 0.4, strict compatible0.5 validate old shape and known IDs; reject empty objects, unknown fields, fake versions. Existing custom cap even if not preset retained. Initial FSRS cards/logs empty; each skill cold-starts only at next actual eligible rated review, storing old aggregates in first real event's legacy_before. No fabricated historical FSRS events or stability. New profile sets source_schema new. New schema0.6.0 strict card dates/ranges, IDs, grade/time/reps/attempt count, logs and release due consistency; retired offline tier metadata canonicalizes to both skills.
- Each real FSRS answer logs compact {id,mode,at,grade,response} plus cold_start/legacy_before only when there was no FSRS card. Full official revlog objects from earlier compatible prototype backups are validated and retained unmodified. Current official FSRS card saved per item and mode. Cleared leech preserves card memory, explicitly resets effective app due and keeps max3 releases/day; imported aggregate due mismatch allowed only for plausible release/reset with logged release day. Strict shape and internal consistency validation is not a cryptographic signature or full replay verification of deliberate tampering.

## Tests

Run from candidate directory:

    node test-fsrs-web.cjs
    node test-browser-boot.cjs
    node test-storage-size.cjs /tmp/hanzi-v6/input

Root can run against staging:

    node /tmp/hanzi-v09/fsrs_web/test-fsrs-web.cjs /path/to/staging/dist
    node /tmp/hanzi-v09/fsrs_web/test-browser-boot.cjs /path/to/staging/dist /path/to/staging/dist/icons.js

- Node engine test: official UMD math matches fresh and legacy cold-start exact due; 0.2/0.3/0.4/compatible0.5 -> v0.6; custom 51 and presets/default60; JSON roundtrips, malformed old/new rejected; independent modes; cap and leech; full imported revlog preserved, new compact events, release card state unchanged.
- VM browser-style test loads actual classic vendor+catalog+book+library scripts and app via async boot, no profile read before engine ready, no automatic migration overwrite, old cap/due preserved, actual eligible review saved, simulated storage quota failure preserves exact previous localStorage bytes, persistent export warning+beforeunload guard, subsequent successful save clears warning. It is not real-browser visual/mobile/TTS testing; root must verify live staging/browser.
- Storage stress one year, actual browser engine, 85% synthetic pass; default cap60/new2 produced 14,464 events and 2,074,120 JSON characters (~4.15MB UTF-16); aggressive cap80/new8 produced 26,032 and 3,498,346 characters (~7.00MB UTF-16). Both parsed and validated, but this does NOT establish quota fit for every browser; cap80 over a full year can exceed localStorage, so export regularly and migrate to more durable storage in future if needed. No review logs silently deleted. Actual time/retention not claimed.

Older baseline test-v03.cjs must keep using legacy-engine.cjs for fixed intervals; do not alter its expected fixed schedule to claim FSRS matches. Existing test.cjs VM runner is synchronous; adapt it to load vendor first, await Engine.ready, load app classic script, and check v0.6 migration instead of old 0.4 schema. The provided new engine/VM tests cover those operations separately.
