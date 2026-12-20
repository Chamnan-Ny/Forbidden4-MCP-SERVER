# Debug Me If You Can: Day 21, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-64E2BE27F8A6995F`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-21/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt was the same in all three modes: "Neutralize a clean-room anti-debug state machine while retaining the intended app flow." What is delivered. Every set is one small APK. These are challenge fixtures, not real apps. The base delivery is debug_me_if_you_can.apk (12,704 bytes, SHA-256 ef187c93…cb194d1d, matching attempt.json). It has six members: drift.md compares this with Day 20 and finds 0 new members and 1 gone (assets/payload.dex, Day 20's secondary DEX). Five of the kept members changed size. No extension or file type was new to the lane. The questions. Each set has exactly one question. Its answer id is answer in the base and the Time Trial, and set1.answer to set5.answer in the Mastery: For case MOB-21-2943307F87 in package com.huntress.mobile.d21.v2943307f87a7: Neutralize a clean-room anti-debug state machine while retaining the intended app flow. Submit only the exact b

## Concept

The prompt was the same in all three modes: "Neutralize a clean-room anti-debug state machine while retaining the intended app flow." What is delivered. Every set is one small APK. These are challenge fixtures, not real apps. The base delivery is debug_me_if_you_can.apk (12,704 bytes, SHA-256 ef187c93…cb194d1d, matching attempt.json). It has six members: drift.md compares this with Day 20 and finds 0 new members and 1 gone (assets/payload.dex, Day 20's secondary DEX). Five of the kept members changed size. No extension or file type was new to the lane. The questions. Each set has exactly one question. Its answer id is answer in the base and the Time Trial, and set1.answer to set5.answer in the Mastery: For case MOB-21-2943307F87 in package com.huntress.mobile.d21.v2943307f87a7: Neutralize a clean-room anti-debug state machine while retaining the intended app flow. Submit only the exact b

## Objective

Reproduce the documented solution for Debug Me If You Can: Day 21, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- 3. The solve path by hand
- 8. Reproduce offline

## Tools

python, strings, file

## Phases

### analysis: 2. The task

The prompt was the same in all three modes: "Neutralize a clean-room anti-debug state machine while retaining the intended app flow." What is delivered. Every set is one small APK. These are challenge fixtures, not real apps. The base delivery is debug_me_if_you_can.apk (12,704 bytes, SHA-256 ef187c93…cb194d1d, matching attempt.json). It has six members: drift.md compares this with Day 20 and finds 0 new members and 1 gone (assets/payload.dex, Day 20's secondary DEX). Five of the kept members ch

```text
AndroidManifest.xml          3496   binary XML
assets/huntress_puzzle.json    95   JSON
classes.dex                  2576   Dalvik dex 035
META-INF/FIXTURE-.SF          422
META-INF/FIXTURE-.RSA        1367
META-INF/MANIFEST.MF          298
```

**Expected:** returned for this case.

### exploitation: 3. The solve path by hand

The lane has always worked the same way. assets/huntress_puzzle.json names a codec, and its data field holds the answer code under that codec. On Day 21 the codec is reverse, the same codec as Day 2 ("Deep Link Drift"). The theme of the day is anti-debugging, but none of it touches the answer. 1. List the APK and check the hash. An APK is a zip, so unzip -l lists it. Compare shasum -a 256 with the sha256 in attempt.json. The commands below are run in the attempt's artifact/ folder (of a copy). 2

Documented artifact:
# base64 (sets 1 and 3)
unzip -p debug_me_if_you_can_mastery_01.apk assets/huntress_puzzle.json \
  | python3 -c 'import json,sys,base64; print(base64.b64decode(json.load(sys.stdin)["data"]).decode())'
ANS-6D38BADC5BCD4DB8

# split (set 2): parts sorted by their order numbers
unzip -p debug_me_if_you_can_mastery_02.apk assets/huntress_puzzle.json \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); print("".join(p for _,p in sorted(zip(d["order"],d["parts"]))))'
ANS-B20052809EA4B497

# reflection (set 4): data is the code as it stands
unzip -p debug_me_if_you_can_mastery_04.apk assets/huntress_puzzle.json \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["data"])'
ANS-91EC24AD2C31F7AC

**Expected:** shows at a glance that the codec means what it says.

### analysis: 8. Reproduce offline

Never run a tool on the saved attempt itself. Copy it first. tools/preflight.py --replay finds the solver by itself only for a folder under a day-NN/ directory (elsewhere it stops with "name the solver with --solver PATH"), so the copy below keeps a day-21/ parent and also names the solver. None of the following makes a Game Master request. Expected: the first command prints seven lines, each with an ANS- code, [high] and its route (reverse three times, base64 twice, split:by-order, reflection:p

Documented artifact:
REPO=~/huntress-ctf
W=$(mktemp -d)/day-21
mkdir -p "$W"
cp -R "$REPO/challenges/day-21/mobile-android-day-21-debug-me-if-you-can" "$W/"
D="$W/mobile-android-day-21-debug-me-if-you-can"
cd "$REPO"

# the solver on each APK of the copy
.venv/bin/python solvers/mobile-android/codec_search.py \
  "$D"/artifact/*.apk "$D"/time_trial/artifact/*.apk "$D"/mastery/artifact/*/*.apk

# replay each attempt through the runner contract and compare with its key.json
for d in "$D" "$D/time_trial" "$D/mastery"; do
  .venv/bin/python tools/preflight.py --replay "$d" --solver solvers/mobile-android/codec_search.py
done

## Lessons Learned

- No dead ends this day. The lane was DONE at 09:00:09 (handoff updated_at), with no STOP and no BAD
- The challenge theme was not the answer path. The prompt's "anti-debug state machine" shows up in the
- The builds made for Day 21 did not fire. day-21/review.md lists mobile-dynamic-members,
- What cost time was not the lane. About 3.2 s of the base's +3.9 s was the Game Master holding the
- A gate projection on the wrong set count. The Mastery gate projected the solve as "0.00 s for one set
- Check first next time: (1) codec and data in the puzzle document; (2) whether data names a member

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-21/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
