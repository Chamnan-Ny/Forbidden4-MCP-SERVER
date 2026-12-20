# Day 29 — Mobile Android: White Box Key Recovery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-055F55FF0E9759AC`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-29/mobile-android.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/mobile-android.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

One question per attempt, always under the answer id answer (Mastery uses set1.answer … set13.answer). The prompt is constant across variants: Recover an equivalent key operation from challenge-owned table transformations, not a third-party protected binary. Each question is phrased "For case MOB-29-… in package com.huntress.mobile.d29.…: … Submit only the exact backend answer code returned for this case." The answer format is a strict pattern, exact normalization: ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text. So every answer is a 20-character string: the literal ANS- plus 16 hex digits. The delivery is an Android APK (a zip). Its members are the usual set — AndroidManifest.xml, classes.dex, assets/huntress_puzzle.json, and the META-INF/FIXTURE-.{SF,RSA} / MANIFEST.MF signing files. The whole challenge turns on one asset and the dex. The Day

## Concept

One question per attempt, always under the answer id answer (Mastery uses set1.answer … set13.answer). The prompt is constant across variants: Recover an equivalent key operation from challenge-owned table transformations, not a third-party protected binary. Each question is phrased "For case MOB-29-… in package com.huntress.mobile.d29.…: … Submit only the exact backend answer code returned for this case." The answer format is a strict pattern, exact normalization: ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text. So every answer is a 20-character string: the literal ANS- plus 16 hex digits. The delivery is an Android APK (a zip). Its members are the usual set — AndroidManifest.xml, classes.dex, assets/huntress_puzzle.json, and the META-INF/FIXTURE-.{SF,RSA} / MANIFEST.MF signing files. The whole challenge turns on one asset and the dex. The Day

## Objective

Reproduce the documented solution for Day 29 — Mobile Android: White Box Key Recovery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand (base, schema v1 `table`)
- 2. The solve path by hand (base, schema v1 `table`) (command 2)
- 2. The solve path by hand (base, schema v1 `table`) (command 3)
- 7. Reproduce offline

## Tools

python, strings

## Phases

### exploitation: 2. The solve path by hand (base, schema v1 `table`)

Pull the puzzle asset out of the APK: data is the hex of 20 bytes and key is an integer (variant-specific: here 41). Twenty output bytes decode to exactly the 20-character ANS-… string — one byte per character. Peeking at classes.dex confirms the mechanism name: the CONTROL string is white_box_table and the dex carries DAY-29:white_box_table:clean-room table transformation. The transform is a per-position affine cipher. Each delivered byte is the answer character pushed up by a key schedule that

```bash
A=artifact/white_box_key_recovery.apk
python3 -c "import zipfile; print(zipfile.ZipFile('$A').read('assets/huntress_puzzle.json').decode())"
# {"schema":"huntress.mobile.puzzle.v1","day":29,"codec":"table",
#  "data":"6a7a825f767a6c82787c8b8d8592948a9d9597a5","key":41}
```

**Expected:** output bytes decode to exactly the 20-character ANS-… string — one byte per character.

### exploitation: 2. The solve path by hand (base, schema v1 `table`) (command 2)

Pull the puzzle asset out of the APK: data is the hex of 20 bytes and key is an integer (variant-specific: here 41). Twenty output bytes decode to exactly the 20-character ANS-… string — one byte per character. Peeking at classes.dex confirms the mechanism name: the CONTROL string is white_box_table and the dex carries DAY-29:white_box_table:clean-room table transformation. The transform is a per-position affine cipher. Each delivered byte is the answer character pushed up by a key schedule that

Documented artifact:
data[i] = (code[i] + key + step*i) mod 256

**Expected:** output bytes decode to exactly the 20-character ANS-… string — one byte per character.

### exploitation: 2. The solve path by hand (base, schema v1 `table`) (command 3)

Pull the puzzle asset out of the APK: data is the hex of 20 bytes and key is an integer (variant-specific: here 41). Twenty output bytes decode to exactly the 20-character ANS-… string — one byte per character. Peeking at classes.dex confirms the mechanism name: the CONTROL string is white_box_table and the dex carries DAY-29:white_box_table:clean-room table transformation. The transform is a per-position affine cipher. Each delivered byte is the answer character pushed up by a key schedule that

```bash
python3 -c "
import json,zipfile
p=json.loads(zipfile.ZipFile('$A').read('assets/huntress_puzzle.json'))
raw=bytes.fromhex(p['data']); key=p['key']
step=((raw[1]-ord('N'))-(raw[0]-ord('A')))%256   # recovered from the ANS- prefix
print('key',key,'step',step)
print(bytes((raw[i]-key-step*i)%256 for i in range(len(raw))).decode())
"
# key 41 step 3
# ANS-AB1D78DC8BA4D98C
```

**Expected:** output bytes decode to exactly the 20-character ANS-… string — one byte per character.

### analysis: 7. Reproduce offline

All commands read saved bytes only; none contacts the Game Master. Use the repo venv and copy any attempt before replaying so nothing is rewritten in place. To replay through the real runner instead (which rewrites attempt files), copy first and point --replay at the copy, e.g. cp -r "$BASE/time_trial" /tmp/tt29 && $PY tools/preflight.py --replay /tmp/tt29. Never run run.py/preflight.py --replay against the folders under challenges/day-29/.

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
BASE=challenges/day-29/mobile-android-day-29-white-box-key-recovery

# (a) base, by hand: table codec (schema v1)
A="$BASE/artifact/white_box_key_recovery.apk"
$PY -I -c "
import json,zipfile
p=json.loads(zipfile.ZipFile('$A').read('assets/huntress_puzzle.json'))
raw=bytes.fromhex(p['data']); key=p['key']
step=((raw[1]-ord('N'))-(raw[0]-ord('A')))%256
print(bytes((raw[i]-key-step*i)%256 for i in range(len(raw))).decode())
"   # -> ANS-AB1D78DC8BA4D98C  (variant-specific)

# (b) any delivery, through the shipped solver (no files are modified)
$PY -I - <<'PYEOF'
import sys, io, zipfile
sys.path[:0] = ['solvers/mobile-android', 'solvers/common']
import codec_search
def run(path, qid='answer', setno=None):
    raw = open(path, 'rb').read()
    z = zipfile.ZipFile(io.BytesIO(raw))
    files = {n: z.read(n) for n in z.namelist() if not n.endswith('/')}
    q = {'id': qid, 'answer_format': {'kind': 'pattern',
         'syntax': 'ANS- followed by exactly 16 uppercase hexadecimal characters; no spaces or explanatory text'}}
    if setno: q['set'] = setno
    ctx = {'delivery': raw, 'delivery_name': path.split('/')[-1], 'partial': {}, 'attempt': {}}
    return codec_search.solve_set([q], dict(files), ctx)
B = 'challenges/day-29/mobile-android-day-29-white-box-key-recovery'
print('base', run(B + '/artifact/white_box_key_recovery.apk'))
print('tt  ', run(B + '/time_trial/artifact/white_box_key_recovery_time_trial.apk'))
md = B + '/mastery/artifact'
print('m01 ', run(md + '/delivery-01/white_box_key_recovery_mastery_01.apk', 'set1.answer', 1))
print('m12 ', run(md + '/delivery-12/white_box_key_recovery_mastery_12.apks', 'set12.answer', 12))
print('m13 ', run(md + '/delivery-13/white_box_key_recovery_mastery_13.apk', 'set13.answer', 13))
PYEOF

# (c) compare against what was banked
cat "$BASE/key.json" "$BASE/time_trial/key.json" "$BASE/mastery/key.json"
```

## Lessons Learned

- The shipped solver answered None on the base, and that was correct behavior, not a bug. table was an unseen codec; the never-guess contract made the solver decline rather than emit a wrong plain answer. The whole Day 29 cost in this lane was writing and promoting a ~40-line reader (verify.py first r
- Don't assume the single-solve schema carries over to the clocks. The base was the easy v1 table form; the Time Trial and Mastery were v2 analysis (dex white-box). A reader written only for the asset-exposed table would have solved the base and then returned None on every timed set. The existing dex_
- The ANS- prefix is the lever for every codec here. For table it recovers step; for analysis it anchors which dex method is the real chain. A reader that keys on the known prefix is robust across variants; one that guesses the schedule from a single byte is not.
- Fold cold. Because the patch was folded into codec_more.py/codec_search.py after the day (and the untracked day_patch.py removed), the base now replays with no live fix — verified by driving the shipped solver on a copy.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-29/mobile-android.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/mobile-android.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
