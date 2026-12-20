# Loaded Later: Day 20 (2026-10-20), Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-744964248B54947B`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-20/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in all three modes): "Analyze a challenge-signed secondary DEX and recover the module contract." What is delivered. Each set is one small APK. It is a fixture built for the challenge, not a real app: its signature files are named META-INF/FIXTURE-.* and its certificate is issued to "Huntress Artifact Assembly Line". The base delivery is loaded_later.apk (SHA-256 e870c4e7a7a438df46a56216a0ca04fca21042637f2347e4b98b226859a622ea). It has seven members: The question. Each set has exactly one question. Its answer id is answer in the base and the Time Trial, and set1.answer to set5.answer in the Mastery: For case MOB-20-6AE5A9BC36 in package com.huntress.mobile.d20.v6ae5a9bc3622: Analyze a challenge-signed secondary DEX and recover the module contract. Submit only the exact backend answer code returned for this case. The answer format is {"kind": "pattern", "syntax": "ANS- fol

## Concept

Prompt (the same in all three modes): "Analyze a challenge-signed secondary DEX and recover the module contract." What is delivered. Each set is one small APK. It is a fixture built for the challenge, not a real app: its signature files are named META-INF/FIXTURE-.* and its certificate is issued to "Huntress Artifact Assembly Line". The base delivery is loaded_later.apk (SHA-256 e870c4e7a7a438df46a56216a0ca04fca21042637f2347e4b98b226859a622ea). It has seven members: The question. Each set has exactly one question. Its answer id is answer in the base and the Time Trial, and set1.answer to set5.answer in the Mastery: For case MOB-20-6AE5A9BC36 in package com.huntress.mobile.d20.v6ae5a9bc3622: Analyze a challenge-signed secondary DEX and recover the module contract. Submit only the exact backend answer code returned for this case. The answer format is {"kind": "pattern", "syntax": "ANS- fol

## Objective

Reproduce the documented solution for Loaded Later: Day 20 (2026-10-20), Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- 8. Reproduce offline
- 8. Reproduce offline (command 2)

## Tools

python, strings, file, git

## Phases

### analysis: 2. The task

Prompt (the same in all three modes): "Analyze a challenge-signed secondary DEX and recover the module contract." What is delivered. Each set is one small APK. It is a fixture built for the challenge, not a real app: its signature files are named META-INF/FIXTURE-.* and its certificate is issued to "Huntress Artifact Assembly Line". The base delivery is loaded_later.apk (SHA-256 e870c4e7a7a438df46a56216a0ca04fca21042637f2347e4b98b226859a622ea). It has seven members: The question. Each set has ex

```text
AndroidManifest.xml          3464
assets/huntress_puzzle.json    93
assets/payload.dex            508   <- new to the lane on Day 20 (drift.md: "new members: assets/payload.dex")
classes.dex                  2564
META-INF/FIXTURE-.SF          512
META-INF/FIXTURE-.RSA        1367
META-INF/MANIFEST.MF          388
```

**Expected:** returned for this case.

### analysis: 8. Reproduce offline

Work on a copy that keeps the day-20// layout of the original. Never run the tools in place on the saved attempt. These commands were run as written; the expected output follows. What each step prints: 1. "equals_key": true with "missing": [] and "unsure": [] for all three modes, in 0.001 to 0.004 s. 2. [medium] apk-string:dex for the base, the Time Trial and Mastery delivery 5, with no unsure in front (plain, because today's conventions.json holds the accepted name), and [high] with the judged

```bash
R=~/huntress-ctf
E=      # the export of , the tree Layer 1 ran on Day 20
W=/tmp/d20-mobile
rm -rf $W && mkdir -p $W/day-20 $W/x
cp -R $R/challenges/day-20/mobile-android-day-20-loaded-later $W/day-20/
A=$W/day-20/mobile-android-day-20-loaded-later
cd /tmp

# 1. Replay each mode with today's solver (the Day 20 fix folded in): equals_key true, nothing missing or unsure
for d in $A $A/time_trial $A/mastery; do
  $R/.venv/bin/python $R/tools/preflight.py --replay $d \
      --solver $R/solvers/mobile-android/codec_search.py | grep -E '"(answered|missing|unsure|equals_key|seconds)"'
done

# 2. Every delivery through today's solver, one line each
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/*/*.apk; do
  $R/.venv/bin/python $R/solvers/mobile-android/codec_search.py "$f" 2>/dev/null
done

# 3. The morning's armed solver (no day_patch.py beside it): base unsure, Time Trial and Mastery 05 None
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/*/*.apk; do
  $R/.venv/bin/python $E/solvers/mobile-android/codec_search.py "$f" 2>/dev/null
done

# 4. By hand: the code in clear in the payload DEX of the three Day 20 APKs
for f in $A/artifact/*.apk $A/time_trial/artifact/*.apk $A/mastery/artifact/delivery-05/*.apk; do
  unzip -p "$f" assets/payload.dex | strings -n 4 | grep -oE 'ANS-[0-9A-F]{16}'
done
```

**Expected:** output follows.

### analysis: 8. Reproduce offline (command 2)

Work on a copy that keeps the day-20// layout of the original. Never run the tools in place on the saved attempt. These commands were run as written; the expected output follows. What each step prints: 1. "equals_key": true with "missing": [] and "unsure": [] for all three modes, in 0.001 to 0.004 s. 2. [medium] apk-string:dex for the base, the Time Trial and Mastery delivery 5, with no unsure in front (plain, because today's conventions.json holds the accepted name), and [high] with the judged

```bash
cat > $W/timeit.py /dev/null
done
```

**Expected:** output follows.

## Lessons Learned

- What cost the time: about 49 s on the Time Trial, with the Mastery waiting behind it.
- The retrospective counts 48.8 s on the Time Trial and 48.2 s on the Mastery (docs/retro/day-20/retro.md, item 7).
- The armed solver was right on the base and wrong on the Time Trial, for a reason that only showed up in the timed template.
- The armed solver searches the text of a document found in the app's code (the label record that app_bundles reads out of classes.dex) only when that text has at least CODE_DOC_SEARCH = 20 characters; the threshold applies to nothing else (its one use is the solve_doc(..., min_search=CODE_DOC_SEARCH)
- In the timed template, the STRUCTURAL field therefore got a full codec search, the search spent the whole budget, and the package look that had found the code on the base never ran.
- Three runs of the armed solver on cop

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-20/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
