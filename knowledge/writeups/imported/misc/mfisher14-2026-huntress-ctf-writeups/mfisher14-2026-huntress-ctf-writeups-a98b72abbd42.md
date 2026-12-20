# Split Decision — Day 26, Mobile Android

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E24C842B0EE4B95`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-26/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (all three modes): *"Reassemble evidence distributed across base and configuration splits."* Base question (one question, id answer): For case MOB-26-BE982536CB in package com.huntress.mobile.d26.vbe982536cbed: Reassemble evidence distributed across base and configuration splits. Submit only the exact backend answer code returned for this case. Answer format (identical for every question in every mode): So each answer is a 20-character string ANS- + 16 hex digits. The case reference and the package name in the sentence change per variant but are not the answer and not an ingredient of it (see Dead ends). What is delivered. One artifact, split_decision.apks (sha256 98b2c4c9…1dee1449). It is a zip of two APKs, each itself a zip: The lane's usual anchor, assets/huntress_puzzle.json, lives in base.apk; the piece it needs lives in feature.apk. The three modes and their question shapes:

## Concept

Prompt (all three modes): *"Reassemble evidence distributed across base and configuration splits."* Base question (one question, id answer): For case MOB-26-BE982536CB in package com.huntress.mobile.d26.vbe982536cbed: Reassemble evidence distributed across base and configuration splits. Submit only the exact backend answer code returned for this case. Answer format (identical for every question in every mode): So each answer is a 20-character string ANS- + 16 hex digits. The case reference and the package name in the sentence change per variant but are not the answer and not an ingredient of it (see Dead ends). What is delivered. One artifact, split_decision.apks (sha256 98b2c4c9…1dee1449). It is a zip of two APKs, each itself a zip: The lane's usual anchor, assets/huntress_puzzle.json, lives in base.apk; the piece it needs lives in feature.apk. The three modes and their question shapes:

## Objective

Reproduce the documented solution for Split Decision — Day 26, Mobile Android and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2a. The base — a `split` codec with an empty part filled from the feature split
- 2a. The base — a `split` codec with an empty part filled from the feature split (command 2)
- 2a. The base — a `split` codec with an empty part filled from the feature split (command 3)

## Tools

python, strings, file

## Phases

### analysis: 1. The task

Prompt (all three modes): *"Reassemble evidence distributed across base and configuration splits."* Base question (one question, id answer): For case MOB-26-BE982536CB in package com.huntress.mobile.d26.vbe982536cbed: Reassemble evidence distributed across base and configuration splits. Submit only the exact backend answer code returned for this case. Answer format (identical for every question in every mode): So each answer is a 20-character string ANS- + 16 hex digits. The case reference and t

Documented artifact:
split_decision.apks
├── base.apk       (base module: AndroidManifest, classes.dex, assets/huntress_puzzle.json, META-INF)
└── feature.apk    (AndroidManifest with split="arena_feature", assets/huntress_feature.json, META-INF)

**Expected:** kind: pattern
syntax: ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text

### analysis: 2a. The base — a `split` codec with an empty part filled from the feature split

Unzip the bundle, then unzip each APK, and read the two JSON assets: For our variant this prints: The base document is the lane's familiar split codec: a list of parts and an order list that permutes them. The twist is parts[0] == "" — a hole. The feature split's asset supplies that hole: part_index: 0, part: "4754DEA01". Fill it, then arrange by the judged *by-order* reading (by[order[i]] = parts[i]): The alternative *take-order* reading ("".join(parts[k] for k in order)) gives E37D134754DEA01A

```bash
python3 - <<'PY'
import zipfile, io, json
z = zipfile.ZipFile("split_decision.apks")
base = zipfile.ZipFile(io.BytesIO(z.read("base.apk")))
feat = zipfile.ZipFile(io.BytesIO(z.read("feature.apk")))
print("base   :", base.read("assets/huntress_puzzle.json").decode("utf-8-sig"))
print("feature:", feat.read("assets/huntress_feature.json").decode("utf-8-sig"))
PY
```

### analysis: 2a. The base — a `split` codec with an empty part filled from the feature split (command 2)

Unzip the bundle, then unzip each APK, and read the two JSON assets: For our variant this prints: The base document is the lane's familiar split codec: a list of parts and an order list that permutes them. The twist is parts[0] == "" — a hole. The feature split's asset supplies that hole: part_index: 0, part: "4754DEA01". Fill it, then arrange by the judged *by-order* reading (by[order[i]] = parts[i]): The alternative *take-order* reading ("".join(parts[k] for k in order)) gives E37D134754DEA01A

Documented artifact:
base   : {"schema":"huntress.mobile.puzzle.v1","day":26,"codec":"split","data":"",
          "parts":["","ANS-7","E37D13"],"order":[2,0,1]}
feature: {"codec":"split","day":26,"feature":"arena_feature","part":"4754DEA01","part_index":0}

### analysis: 2a. The base — a `split` codec with an empty part filled from the feature split (command 3)

Unzip the bundle, then unzip each APK, and read the two JSON assets: For our variant this prints: The base document is the lane's familiar split codec: a list of parts and an order list that permutes them. The twist is parts[0] == "" — a hole. The feature split's asset supplies that hole: part_index: 0, part: "4754DEA01". Fill it, then arrange by the judged *by-order* reading (by[order[i]] = parts[i]): The alternative *take-order* reading ("".join(parts[k] for k in order)) gives E37D134754DEA01A

Documented artifact:
parts filled = ["4754DEA01", "ANS-7", "E37D13"]      # index 0 came from feature.apk
order        = [2, 0, 1]
by[2]=parts[0], by[0]=parts[1], by[1]=parts[2]
            => ["ANS-7", "E37D13", "4754DEA01"]
joined       => ANS-7E37D134754DEA01                 # variant-specific

### analysis: 2b. Time Trial — a `split_apk` dex chain that reads a feature asset at runtime

The Time Trial variant is not a split document. Its base.apk puzzle is schema v2, codec analysis, with no data: codec: analysis is the lane's "the answer is computed by the app's own code" family (judged since Day 23). You recover it by emulating the Dalvik bytecode in base.apk/classes.dex. The interesting strings in that dex are: The chain is: Release.code() → Assets.readSplit("huntress_feature.bin"). readSplit is the part that crosses the boundary: on a real device it would call getApplication

**Expected:** # base.apk/assets/huntress_puzzle.json  (TT variant)
{"schema":"huntress.mobile.puzzle.v2","day":26,"codec":"analysis","build":"6cf3e49032b4"}
...
Lcom/huntress/mobile/d26/vaa3cd5de3f13/Assets;      Lcom/.../Release;   Lcom/.../SplitDecision;
readSplit   code   encode   getApplicationInfo   splitSourceDirs   huntress_feature.bin   ANS-

### analysis: 4. Time Trial and Mastery: what changed and how they were played

What changes between variants. Only the per-case values: the case reference, the package name, the build hash in the puzzle document, the feature-split bytes, and therefore the ANS code. The shape* is fixed — base split-with-hole (Single Solve) and analysis + readSplit (timed). The qdiff against the Day-25 base recorded exactly one changed id (answer) and one new extension, apks. What only appeared in timed variants. The entire analysis / readSplit dex-chain mechanism is timed-only: the Single S

Documented artifact:
set1  d02  …_01.apk     set6  d16  …_06.apk
set2  d03  …_02.apk     set7  d19  …_07.apk
set3  d06  …_03.apk     set8  d21  …_08.apk
set4  d11  …_04.apk     set9  d25  …_09.apk
set5  d13  …_05.apk     set10 d26  …_10.apks   <- the only split bundle

**Expected:** returned None (incorrect, nothing banked) and wrote a fix packet (STOP/BASE_OPEN).

### analysis: 7. Reproduce offline

All commands are read-only and make no Game Master request. Work on a copy so no tool rewrites the saved attempt. Expected: step 2 prints ANS-7E37D134754DEA01; step 3 prints equals_key True for all three (base ~0.002 s, tt ~0.43 s, mastery ~0.49 s). The solver reproduces the saved keys cold because solvers/mobile-android/day_patch.py is present in the tree. After the day that patch is folded into codec_search.py / dex_chain_codec.py and deleted, so a future cold replay uses the shipped readers d

```bash
cd ~/huntress-ctf
PY=.venv/bin/python

# 0) copy the saved attempts to /tmp (never replay in place)
rm -rf /tmp/d26mob && mkdir -p /tmp/d26mob
cp -R challenges/day-26/mobile-android-day-26-split-decision          /tmp/d26mob/base
cp -R challenges/day-26/mobile-android-day-26-split-decision/time_trial /tmp/d26mob/tt
cp -R challenges/day-26/mobile-android-day-26-split-decision/mastery    /tmp/d26mob/mastery

# 1) see the split bundle and the two puzzle documents (base variant)
$PY -I - ", inner.read(n).decode("utf-8-sig"))
PY

# 2) reassemble the base by hand (prints ANS-7E37D134754DEA01 for our variant)
$PY -I - &1 and scan for the JSON object that carries equals_key.
for d in base tt mastery; do
  echo "== $d =="
  $PY -I tools/preflight.py --replay /tmp/d26mob/$d \
      --solver solvers/mobile-android/codec_search.py 2>&1 \
    | $PY -I -c '
import sys; from json import JSONDecoder
r=sys.stdin.read(); dec=JSONDecoder()
for i,ch in enumerate(r):
    if ch=="{":
        try:
            o,_=dec.raw_decode(r[i:])
        except Exception: continue
        if isinstance(o,dict) and "equals_key" in o:
            print("answered",o["answered"],"equals_key",o["equals_key"],"seconds",round(o["seconds"],3)); break'
done
```

## Lessons Learned

- The case id / package name is a decoy. The proposer spent its first probe on a case-id-derived
- Don't solve base.apk alone. The base's puzzle document is deliberately incomplete
- The base and the timed modes are different puzzles. It is tempting to assume the Time Trial is
- A racer built for a mismatched hypothesis. A helper wrote patch-racer.py
- No clock pressure, so no panic. Because the route is run_for_time_supported and start=regular

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-26/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
