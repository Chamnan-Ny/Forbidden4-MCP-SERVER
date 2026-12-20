# Warmups — Day 22 — "Deflated Ego" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE248F7C260BAE62`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-22/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt and delivery. The base attempt (attempt.json) carries one question with id message and one artifact, blob.txt — a 136-byte ASCII text file. There is no archive and nothing encrypted on the base or Time Trial; the Mastery is a single unencrypted zip (see §5). The question. All three modes ask the exact same thing (the Mastery just prefixes the id with setN. and repeats it once per set): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? The answer format (identical for every id, kind: pattern): three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only normalization is trim. So each answer is a slug of the shape word-word-word-NN. Our variant's base answer was tidy-cloud-tulip-70 and the Time Trial's was quiet-anchor-grove-99 — both variant-specific; the next ro

## Concept

Prompt and delivery. The base attempt (attempt.json) carries one question with id message and one artifact, blob.txt — a 136-byte ASCII text file. There is no archive and nothing encrypted on the base or Time Trial; the Mastery is a single unencrypted zip (see §5). The question. All three modes ask the exact same thing (the Mastery just prefixes the id with setN. and repeats it once per set): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? The answer format (identical for every id, kind: pattern): three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only normalization is trim. So each answer is a slug of the shape word-word-word-NN. Our variant's base answer was tidy-cloud-tulip-70 and the Time Trial's was quiet-anchor-grove-99 — both variant-specific; the next ro

## Objective

Reproduce the documented solution for Warmups — Day 22 — "Deflated Ego" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)

## Tools

python, file

## Phases

### analysis: 1. The task

Prompt and delivery. The base attempt (attempt.json) carries one question with id message and one artifact, blob.txt — a 136-byte ASCII text file. There is no archive and nothing encrypted on the base or Time Trial; the Mastery is a single unencrypted zip (see §5). The question. All three modes ask the exact same thing (the Mastery just prefixes the id with setN. and repeats it once per set): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instru

Documented artifact:
Nice work decoding this warmup! To solve, submit this exact answer to the Game
Master:

### exploitation: 2. The solve path by hand

You never need the solver to see the trick. The blob is short enough to decode in two library calls. Step 1 — look at the blob. It is base64 text beginning eNol…: Step 2 — identify the wrapper by its first bytes. Base64-decode and look at the magic. eNol is base64 of 78 da …. The byte 0x78 is a zlib header; the second byte sets the compression level: 78 01 is "no/low", 78 9c is default, and 78 da (what we have, and what eNol… always starts with) is best compression. By contrast 1f 8b would be gz

```bash
cat challenges/day-22/warmups-day-22/artifact/blob.txt
eNolyTEOgzAMBdCr/O5E6obUC3SCiQu4iVUsEoxih5Tbd+Ctb5bI6Fo3JI6aZP/CVzF0qqUdDywK03zyAGufIn4v/yg6aLfOFa7wlfGmwpjInOsLLukKMWtLwVuWI4zPPwZ3Jg8=
```

### exploitation: 2. The solve path by hand (command 2)

You never need the solver to see the trick. The blob is short enough to decode in two library calls. Step 1 — look at the blob. It is base64 text beginning eNol…: Step 2 — identify the wrapper by its first bytes. Base64-decode and look at the magic. eNol is base64 of 78 da …. The byte 0x78 is a zlib header; the second byte sets the compression level: 78 01 is "no/low", 78 9c is default, and 78 da (what we have, and what eNol… always starts with) is best compression. By contrast 1f 8b would be gz

```text
$ .venv/bin/python -I -c "
import base64
raw = base64.b64decode(open('challenges/day-22/warmups-day-22/artifact/blob.txt','rb').read().strip())
print(raw[:4].hex())"
78da25c9
```

### exploitation: 2. The solve path by hand (command 3)

You never need the solver to see the trick. The blob is short enough to decode in two library calls. Step 1 — look at the blob. It is base64 text beginning eNol…: Step 2 — identify the wrapper by its first bytes. Base64-decode and look at the magic. eNol is base64 of 78 da …. The byte 0x78 is a zlib header; the second byte sets the compression level: 78 01 is "no/low", 78 9c is default, and 78 da (what we have, and what eNol… always starts with) is best compression. By contrast 1f 8b would be gz

```text
$ .venv/bin/python -I -c "
import base64, zlib
raw = base64.b64decode(open('challenges/day-22/warmups-day-22/artifact/blob.txt','rb').read().strip())
print(zlib.decompress(raw).decode())"
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: tidy-cloud-tulip-70
```

### exploitation: 3. How the solver does it

The shipped solver is solvers/warmups/crib_decode.py, which wraps the generic layered decoder solvers/warmups/layered_decode.py. Nothing lane-specific was added for Day 22 — the zlib reader has been in the generic decoder since the lane's first commit. The reader. layered_decode.d_compress(b) tries each compression magic in turn — 1f 8b → gzip.decompress, BZh → bz2, fd 37 7a 58 5a → lzma, and \x78 → zlib.decompress. For Day 22's blob the base64 layer is peeled first and the 0x78 branch inflates

Documented artifact:
$ .venv/bin/python solvers/warmups/crib_decode.py \
    challenges/day-22/warmups-day-22/artifact/blob.txt
challenges/day-22/warmups-day-22/artifact/blob.txt: tidy-cloud-tulip-70   [b64+compress]   5 ms
    'Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: tidy-cloud-tulip-70'

### analysis: 4. Time Trial and Mastery

What the opener did. The player's switches had start=regular, so every timed id got a plain start. Both the Time Trial and the Mastery came back as *regular* attempts: run_for_time: false, hall_of_fame_eligible: false, deadline: null. The points count; no Hall of Fame time is earned. Both start responses reported unique_attempts_remaining: 256, regular_variants_remaining: 127, variant_fresh: true. Each mode was CORRECT at its single start — tt_starts = 1, Mastery starts = 1, 0 probes, 0 incorrec

Documented artifact:
01  TmljZQ==                      base64             -> "Nice"
02   jbex                         rot13              -> " work"
03  206465636f                    hex                -> " deco"
04  01100100 01101001 ...         binary (8-bit)     -> "ding "
05  116 104 105 115 32            decimal codes      -> "this "
06  167 141 162 155 165           octal codes        -> "warmu"
07  %70%21%20%54%6f               url-encode         -> "p! To"
08  &#32;&#115;&#111;...          html entities      -> " solv"
09  "\u0065\u002c\u0020..."     \u escapes         -> "e, su"
10  MJWWS5BA                      base32             -> "bmit "
11  dGhpcyA                       base64             -> "this "
12  caxe                          reversed string    -> "exac"
13  g zmh                         atbash             -> "t ans"
14  dly a                         caesar (shift -7)  -> "wer t"
15  @ E96                         rot47              -> "o the"
16  ..--- ----- ....-

**Expected:** NOTE warmups warm(): 44 of 44 day chain(s) proved ahead in 0.239 s (row 412)

### analysis: 7. Reproduce offline

Everything below reads the saved attempts and makes no Game Master request. Copy the attempt folders out of the repo first, because tools/run.py rewrites files inside an attempt folder even with --offline; tools/preflight.py --replay is read-only but working on a copy keeps the originals untouched. Expected: step 2 and step 3 print the sentence ending in the slug; step 4 reports equals_key: true for both; step 5 shows the 22 numbered records (01\tTmljZQ==, 02\t jbex, …, 22\teNpL…), one per day's

```bash
cd ~/huntress-ctf

# 1. copy the three saved attempts to /tmp
rm -rf /tmp/w22 && mkdir -p /tmp/w22
cp -R challenges/day-22/warmups-day-22            /tmp/w22/base
cp -R challenges/day-22/warmups-day-22/time_trial /tmp/w22/tt
cp -R challenges/day-22/warmups-day-22/mastery    /tmp/w22/mast

# 2. decode the base blob by hand (base64 -> zlib inflate)
.venv/bin/python -I -c "
import base64, zlib
raw = base64.b64decode(open('/tmp/w22/base/artifact/blob.txt','rb').read().strip())
print('magic', raw[:4].hex())          # 78da... = zlib, best compression
print(zlib.decompress(raw).decode())"  # ...: tidy-cloud-tulip-70 (variant-specific)

# 3. run the shipped solver on the base and the Time Trial blobs
.venv/bin/python solvers/warmups/crib_decode.py /tmp/w22/base/artifact/blob.txt
.venv/bin/python solvers/warmups/crib_decode.py /tmp/w22/tt/artifact/blob.txt
#   -> each prints the slug, the chain [b64+compress], and ~5 ms

# 4. replay the saved attempts against their keys (no requests)
.venv/bin/python tools/preflight.py --replay /tmp/w22/base \
    --solver solvers/warmups/crib_decode.py          # equals_key: true, ~0.005 s
.venv/bin/python tools/preflight.py --replay /tmp/w22/mast \
    --solver solvers/warmups/crib_decode.py          # answered 108, equals_key, ~0.33 s

# 5. (optional) see the Mastery's cumulative structure: 22 encoded records per blob
.venv/bin/python -I -c "
import zipfile
z = zipfile.ZipFile('/tmp/w22/mast/artifact/warmups-day-22-mastery.zip')
for line in z.read('blob-01.txt').decode('latin1').splitlines():
    print(repr(line[:60]))"
```

**Expected:** shows the 22 numbered records (01\tTmljZQ==, 02\t jbex, …, 22\teNpL…), one per day's encoding.

## Lessons Learned

- The fix-packet was generated and unused. At 09:00:03.100 (just before the base
- A harmless Mastery-start artifact. The notes record that the plain Mastery start
- What to check first next time. On any warmup, read the base64-decoded magic

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-22/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-22/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
