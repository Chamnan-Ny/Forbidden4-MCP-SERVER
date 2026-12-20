# Name Collapse — Day 17, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-204E091A795CD92D`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-17/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in every mode): *"Restore behavior after deterministic identifier shrinking and decoy insertion."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer. In the Mastery the ids are set1.answer to set5.answer. Only the case id and the package change from one question to the next: For case MOB-17-7A748BA6F3 in package com.huntress.mobile.d17.v7a748ba6f308: Restore behavior after deterministic identifier shrinking and decoy insertion. Submit only the exact backend answer code returned for this case. Answer format (attempt.json): kind pattern, syntax ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text, normalization exact. The format is the same as Day 16's. The lane's drift.md (written by tools/qdiff.py) shows that only the question text changed (case, package, prompt) and that no format changed.

## Concept

Prompt (the same in every mode): *"Restore behavior after deterministic identifier shrinking and decoy insertion."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer. In the Mastery the ids are set1.answer to set5.answer. Only the case id and the package change from one question to the next: For case MOB-17-7A748BA6F3 in package com.huntress.mobile.d17.v7a748ba6f308: Restore behavior after deterministic identifier shrinking and decoy insertion. Submit only the exact backend answer code returned for this case. Answer format (attempt.json): kind pattern, syntax ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text, normalization exact. The format is the same as Day 16's. The lane's drift.md (written by tools/qdiff.py) shows that only the question text changed (case, package, prompt) and that no format changed.

## Objective

Reproduce the documented solution for Name Collapse — Day 17, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- 8. Reproduce offline

## Tools

python, file

## Phases

### analysis: 2. The task

Prompt (the same in every mode): *"Restore behavior after deterministic identifier shrinking and decoy insertion."* Question. Each APK has exactly one question. In the base and the Time Trial its id is answer. In the Mastery the ids are set1.answer to set5.answer. Only the case id and the package change from one question to the next: For case MOB-17-7A748BA6F3 in package com.huntress.mobile.d17.v7a748ba6f308: Restore behavior after deterministic identifier shrinking and decoy insertion. Submit o

```text
AndroidManifest.xml             3484   binary XML
assets/huntress_puzzle.json      155   the puzzle document (the answer is here)
classes.dex                     2588
META-INF/FIXTURE-.SF / .RSA / MANIFEST.MF   the signature files
```

**Expected:** returned for this case.

### analysis: 8. Reproduce offline

Work on a copy, never on the saved attempt (tools/run.py, even with --offline, rewrites files in the folder). preflight.py --replay needs the copy to sit under a day-NN/ folder so that it can find the lane's solver: Each of the three replays prints answered 1, 1 and 5, unsure: [], missing: [] and equals_key: true. The base now replays plain, because the ledger holds the accepted name. Before the probe, the solver's answer on the same bytes was unsure (solver.stderr.txt in the base folder). A dif

Documented artifact:
REPO=~/huntress-ctf
W=$(mktemp -d)/day-17; mkdir -p "$W"
cp -R "$REPO/challenges/day-17/mobile-android-day-17-name-collapse" "$W/"
cd "$REPO"
for d in "" /time_trial /mastery; do
  .venv/bin/python tools/preflight.py --replay "$W/mobile-android-day-17-name-collapse$d" \
    | grep -E '"(answered|unsure|missing|equals_key)"'
done

**Expected:** .venv/bin/python solvers/mobile-android/codec_search.py "$W/mobile-android-day-17-name-collapse/artifact/name_collapse.apk"
# …/name_collapse.apk: ANS-E26A5C21D3110FA1  [high] indexed:by-order:@data:chars

## Lessons Learned

- Nothing cost time on this lane. The whole lane took from 09:00:01.73 to 09:00:08.38 by our clock, with
- The look-ahead predicted another shape. docs/retro/day-17/predictions-mobile.md ranked native-library
- The prompt's words were not the mechanism. "Identifier shrinking" matches the dex's R8-style class a;
- What to check first next time. (1) the document's codec and fields; (2) whether data is exactly 20
- Regular attempts. With start=regular no Hall of Fame time was posted for either timed mode. That was

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-17/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
