# Day 24 — Emulator Alibi (Mobile Android)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3537D2A27A5F562C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-24/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Every Mobile Android challenge delivers one Android package (.apk) and asks exactly one question with the id answer (Mastery renames it set1.answer … set8.answer, one per delivery). The answer is always a *backend answer code*: Answer format: ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text. ({"kind":"pattern", ...}, normalization exact.) The question text names a per-variant case (e.g. MOB-24-D222D6F58D) and package (com.huntress.mobile.d24.vd222d6f58d31), then restates the prompt. The case id and package differ on every variant and are not part of the answer; the answer is only the ANS-… code. The puzzle is carried in one member of the APK, assets/huntress_puzzle.json. There are two shapes of that document on Day 24, and *which* one you get depends on the mode: Schema v1, codec split — the answer is sitting in the document, cut into pieces tha

## Concept

When the document says codec analysis and carries no data, there is nothing to decode. The answer is produced by the app. Concretely, inside classes.dex there is a method that loads the string literal "ANS-" and then builds the 16 hex digits by running a constant seed through a chain of integer/long transforms, often across several small helper methods (and, on some variants, a straight-line transform in a bundled native .so). The challenge framing — "defeat app-owned environment checks," "the same pinned emulator used by the solve oracle" — is the cover story: the dex ships decoy environment-detection machinery (a Probe class and methods named KQemu…, KSensor…, KBoard…, plus client_secret/p

## Objective

Reproduce the documented solution for Day 24 — Emulator Alibi (Mobile Android) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The deliveries
- 3a. The split base
- 8. Reproduce offline

## Tools

python, strings

## Phases

### analysis: 2. The deliveries

Base (emulator_alibi.apk, 6 members): a thin fixture. Its assets/huntress_puzzle.json (128 bytes, our variant) was: The classes.dex (2596 bytes) holds only decorative activity classes — strings like EmulatorAlibi, ChallengeActivity, and the case banner "Day 24 / Emulator Alibi / cross the emulator environment detection boundary". None of that is needed: the whole answer is in the JSON. Time Trial (emulator_alibi_time_trial.apk): assets/huntress_puzzle.json was the v2 analysis shape with no paylo

**Expected:** {"schema":"huntress.mobile.puzzle.v1","day":24,"codec":"split","data":"","parts":["A67781B05","ANS-7","0755D5"],"order":[2,0,1]}
...
{"schema":"huntress.mobile.puzzle.v2","day":24,"codec":"analysis","build":"3d2feb28e097"}

### analysis: 3a. The split base

split:by-order means: parts is the storage order of the fragments, and order[i] is the final position of parts[i]. Reassemble by scattering each part to its destination index: For our variant parts=["A67781B05","ANS-7","0755D5"], order=[2,0,1]: parts[0]="A67781B05" → position 2 parts[1]="ANS-7" → position 0 parts[2]="0755D5" → position 1 giving "ANS-7" + "0755D5" + "A67781B05" = ANS-70755D5A67781B05 (variant-specific). Sanity-check against the format: ANS- + 16 uppercase hex. Done. No bytecode n

```python
import json, zipfile
z = zipfile.ZipFile("artifact/emulator_alibi.apk")
p = json.loads(z.read("assets/huntress_puzzle.json"))
out = [None] * len(p["parts"])
for i, pos in enumerate(p["order"]):
    out[pos] = p["parts"][i]
print("".join(out))
```

### analysis: 8. Reproduce offline

All of this replays from the saved attempt with no Game Master request. Do not run tools/run.py (even offline) against the saved folders — it rewrites files inside them. Copy first if you want to use a runner. The commands below only read. To exercise the full shipped path (both codecs) on a copy, replicate an attempt folder under /tmp and point tools/run.py … --offline at the copy — never at the folders under challenges/day-24/. Verified while writing this: the base reconstructs to the key, the

```bash
cd ~/huntress-ctf
PY=~/huntress-ctf/.venv/bin/python
BASE=challenges/day-24/mobile-android-day-24-emulator-alibi

# --- base: split:by-order, straight from the puzzle JSON ---
$PY -  ANS-70755D5A67781B05 (variant-specific)
EOF

# --- time trial: analysis dex-chain ---
$PY -I -c "
import sys, zipfile; sys.path.insert(0,'solvers/mobile-android')
import dex_chain_codec as dcc
z = zipfile.ZipFile('$BASE/time_trial/artifact/emulator_alibi_time_trial.apk')
m = {n: z.read(n) for n in z.namelist()}
print('time_trial:', dcc.recover(m))   # -> ANS-E88C9543E21C1D4E (variant-specific)
"

# --- mastery: all 8 analysis deliveries, checked against key.json ---
$PY -I -c "
import sys, json, zipfile; sys.path.insert(0,'solvers/mobile-android')
import dex_chain_codec as dcc
root = '$BASE/mastery'
key = json.load(open(root+'/key.json'))['answers']
for i in range(1, 9):
    z = zipfile.ZipFile('%s/artifact/delivery-%02d/emulator_alibi_mastery_%02d.apk' % (root, i, i))
    m = {n: z.read(n) for n in z.namelist()}
    got = dcc.recover(m); want = key['set%d.answer' % i]
    print('set%d: %s  match=%s' % (i, got, got == want))
"
```

**Expected:** returns the TT key, and all eight Mastery deliveries recover() to their key.

## Lessons Learned

- The base codec is not the lane's codec. The base delivered split (an easy, payload-carrying document),
- The expensive lesson was Day 23, not Day 24. The analysis codec first appeared on Day 23 ("Hook, Line, and
- The cover story is a decoy. "Emulator / environment detection" (a Probe class, KQemu/KSensor/KBoard
- What to check first next time: (1) read the puzzle codec and whether data is empty before anything

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-24/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
