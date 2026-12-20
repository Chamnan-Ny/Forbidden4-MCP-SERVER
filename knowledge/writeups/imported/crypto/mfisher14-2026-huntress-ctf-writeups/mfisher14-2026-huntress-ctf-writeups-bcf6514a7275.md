# Day 22 — Mobile Android — " Root of Trust"

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB9F46302398203F`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-22/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Delivered. One file per attempt: an Android package. The base delivery is root_of_trust.apk (sha256 356527e3…a70d5), a 6-member zip: It is a tiny synthetic fixture, not a real app — the dex is a stub and the signature block is a self-signed FIXTURE- placeholder. Everything that matters is in one asset, assets/huntress_puzzle.json. The question. Each attempt has exactly one question, answer id answer (Mastery prefixes the ids setN.answer). The base question reads: For case MOB-22-D2F383E9D8 in package com.huntress.mobile.d22.vd2f383e9d829: Model and bypass multiple synthetic root signals without globally patching success. Submit only the exact backend answer code returned for this case. The case code (MOB-22-…) and the package suffix are variant-specific tags; they do not feed the answer. The answer format is fixed for every attempt and every mode: So the deliverable is always a 20-charac

## Concept

Delivered. One file per attempt: an Android package. The base delivery is root_of_trust.apk (sha256 356527e3…a70d5), a 6-member zip: It is a tiny synthetic fixture, not a real app — the dex is a stub and the signature block is a self-signed FIXTURE- placeholder. Everything that matters is in one asset, assets/huntress_puzzle.json. The question. Each attempt has exactly one question, answer id answer (Mastery prefixes the ids setN.answer). The base question reads: For case MOB-22-D2F383E9D8 in package com.huntress.mobile.d22.vd2f383e9d829: Model and bypass multiple synthetic root signals without globally patching success. Submit only the exact backend answer code returned for this case. The case code (MOB-22-…) and the package suffix are variant-specific tags; they do not feed the answer. The answer format is fixed for every attempt and every mode: So the deliverable is always a 20-charac

## Objective

Reproduce the documented solution for Day 22 — Mobile Android — " Root of Trust" and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 3. How the solver does it

## Tools

python, strings, file

## Phases

### analysis: 1. The task

Delivered. One file per attempt: an Android package. The base delivery is root_of_trust.apk (sha256 356527e3…a70d5), a 6-member zip: It is a tiny synthetic fixture, not a real app — the dex is a stub and the signature block is a self-signed FIXTURE- placeholder. Everything that matters is in one asset, assets/huntress_puzzle.json. The question. Each attempt has exactly one question, answer id answer (Mastery prefixes the ids setN.answer). The base question reads: For case MOB-22-D2F383E9D8 in pa

```text
AndroidManifest.xml        3476 bytes
assets/huntress_puzzle.json 102 bytes
classes.dex                2576 bytes
META-INF/FIXTURE-.SF        422 bytes
META-INF/FIXTURE-.RSA      1367 bytes
META-INF/MANIFEST.MF        298 bytes
```

**Expected:** kind: pattern
syntax: ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text
normalization: exact

### exploitation: 2. The solve path by hand

A person solves any Mobile Android case the same way: pull the one asset, read its codec, apply that transform to its data, and the plaintext is the ANS- code. Step 1 — read the puzzle asset. An APK is just a zip, so no Android tooling is needed: The document declares schema huntress.mobile.puzzle.v1, codec: "base64", and a data string. That is the whole recipe: the codec field names the transform and data carries the payload. Step 2 — apply the named codec. For base64, decode data: That string

```bash
unzip -p root_of_trust.apk assets/huntress_puzzle.json
# {"schema":"huntress.mobile.puzzle.v1","day":22,"codec":"base64","data":"QU5TLTcyNTk5MTc5NEU1RTYxMUY="}
```

**Expected:** shows the full menu: plain (use data as-is), hex (bytes.

### exploitation: 2. The solve path by hand (command 2)

A person solves any Mobile Android case the same way: pull the one asset, read its codec, apply that transform to its data, and the plaintext is the ANS- code. Step 1 — read the puzzle asset. An APK is just a zip, so no Android tooling is needed: The document declares schema huntress.mobile.puzzle.v1, codec: "base64", and a data string. That is the whole recipe: the codec field names the transform and data carries the payload. Step 2 — apply the named codec. For base64, decode data: That string

```bash
echo -n 'QU5TLTcyNTk5MTc5NEU1RTYxMUY=' | base64 -d; echo
# ANS-725991794E5E611F
```

**Expected:** shows the full menu: plain (use data as-is), hex (bytes.

### exploitation: 3. How the solver does it

The shipped solver is solvers/mobile-android/codec_search.py (the lane's run.py entry point), backed by a set of helper modules under solvers/mobile-android/ (codec_more.py, codec_classical.py, asset_docs.py, apk_resources.py, apk_facts.py, app_bundles.py, dynamic_members.py, and others). It exposes the runner contract solve_set(questions, files, ctx) so the same file drives the base and both timed modes. Its generic path, which is all Day 22 needed: 1. Locate assets/huntress_puzzle.json among t

Documented artifact:
NOTE mobile set 0: {"answer": "ANS-725991794E5E611F", "confidence": "high",
  "route": "base64", "key": "mobile.codec/base64", "seconds": 0.001, ...}

**Expected:** return it as a plain, high-confidence answer, because base64 (and plain, hex, caesar, indexed) are codec names the judge has already accepted — recorded in solvers/mobile-android/conventions.

### analysis: 7. Reproduce offline

These commands replay the solve from the saved attempts on a copy, with no Game Master request. Running a tool in place on a saved attempt (even tools/run.py --offline) rewrites files inside the attempt folder, so copy first. The expected plain answers (variant-specific) are in each attempt's key.json: base ANS-725991794E5E611F; Time Trial ANS-124EDFA831868F04; Mastery sets 1–6 ANS-E8F2CEA3A048C5DA, ANS-31142DE57B846037, ANS-9042D84D8A8C2F9D, ANS-EE24C0851C140FD0, ANS-AB68B78677251DE9, ANS-DA42E

```bash
cd ~/huntress-ctf
PY=.venv/bin/python

# --- Pull the answer straight from the asset (base / TT), no solver needed ---
$PY -I -c "import zipfile,base64;
z=zipfile.ZipFile('challenges/day-22/mobile-android-day-22-root-of-trust/artifact/root_of_trust.apk');
import json; d=json.loads(z.read('assets/huntress_puzzle.json'));
print(d['codec'], base64.b64decode(d['data']).decode())"
# -> base64 ANS-725991794E5E611F   (matches key.json)

# --- Decode all six Mastery sets by their declared codec ---
$PY -I - ', out)
EOF

# --- Or replay through the shipped solver on a /tmp copy (never in place) ---
cp -R challenges/day-22/mobile-android-day-22-root-of-trust /tmp/d22-mob-base
$PY tools/run.py mobile-android-day-22-root-of-trust solvers/mobile-android/codec_search.py \
    --offline /tmp/d22-mob-base
```

## Lessons Learned

- Read the codec field, not the prompt. The prompt ("bypass multiple synthetic root signals without
- Validate the ANS- shape before submitting. The lane's one way to send a wrong plain answer is a decoy
- Regular attempts, not clocks. Because the day's modes came back untimed (run_for_time:false,
- No live fix needed. Confirm the codec is one already in conventions.json; if it is, the shipped

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-22/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
