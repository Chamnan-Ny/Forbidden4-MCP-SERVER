# Day 30 — Warmups — " Percent Percent"

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3C0C9EF85AC6D4A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-30/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Every Warmups challenge asks one question, under the answer id message. On Day 30 the base, the Time Trial and all 148 Mastery sets ask the same text (attempt.json): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? answer_format.kind: pattern syntax: "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only" normalization: trim What is delivered: The hint is in the name and the prompt. The "address bar problem" is URL (percent) encoding, the lane's Day 7 encoding, where each byte is written as %XX. "Percent Percent" and "it happened twice" say the text was percent-encoded, and then that output was percent-encoded again.

## Concept

Every Warmups challenge asks one question, under the answer id message. On Day 30 the base, the Time Trial and all 148 Mastery sets ask the same text (attempt.json): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? answer_format.kind: pattern syntax: "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only" normalization: trim What is delivered: The hint is in the name and the prompt. The "address bar problem" is URL (percent) encoding, the lane's Day 7 encoding, where each byte is written as %XX. "Percent Percent" and "it happened twice" say the text was percent-encoded, and then that output was percent-encoded again.

## Objective

Reproduce the documented solution for Day 30 — Warmups — " Percent Percent" and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Base and Time Trial
- Mastery
- 3. How the solver does it
- 7. Reproduce offline

## Tools

python, file

## Phases

### analysis: Base and Time Trial

1. Look at the bytes. The base blob is one line of 972 characters with no newline, and it opens like this: %25%34%65%25%36%39%25%36%33 Every character is a %XX triplet. %25 is % itself, so the first decode yields more percent escapes. That is the sign of double encoding. 2. Decode once. %25%34%65 becomes %4e, and the whole blob becomes %4e%69%63%65%20%77%6f…. That is Day 7's form: every byte as %XX with lowercase hex. 3. Decode again. %4e%69%63%65 becomes Nice, and so on. The result is the lane'

```bash
python3 -I -c '
import re, sys, urllib.parse
s = open(sys.argv[1]).read().strip()
n = 0
while re.search(r"%[0-9A-Fa-f]{2}", s):
    s = urllib.parse.unquote(s); n += 1
print(n, "layers:", s)
print(s.splitlines()[-1].split(": ")[-1])' challenges/day-30/warmups-day-30/artifact/blob.txt
```

**Expected:** The result is the lane's usual sentence followed by the slug.

### analysis: Mastery

The Mastery is not the base format 148 times. It is the lane's cumulative Mastery, the same shape seen every day since Day 4. Each member blob-NN.txt is the blob for set NN (attempt.json: question setNN.message names artifact blob-NN.txt). Each blob holds 30 numbered records, one per line, written as NNpayload. Record k is written in Day k's encoding. Joined in order, the records spell the same sentence and slug. Record k holds the characters from floor((k-1)·L/30) to floor(k·L/30), where L is t

```python
# records.py — usage: python3 -I records.py  blob-01.txt
import sys, zipfile, base64, codecs, html, json, gzip, zlib, urllib.parse, re
MORSE = {'-----':'0','.----':'1','..---':'2','...--':'3','....-':'4','.....':'5','-....':'6','--...':'7',
         '---..':'8','----.':'9','.-':'a','-...':'b','-.-.':'c','-..':'d','.':'e','..-.':'f'}
def bf(code):
    cell, out = 0, []
    for c in code:
        if c == '+': cell = (cell + 1) % 256
        elif c == '-': cell = (cell - 1) % 256
        elif c == '.': out.append(chr(cell))
    return ''.join(out)
def ook(code):
    t = re.findall(r'Ook[.!?]', code)
    m = {('Ook.','Ook.'): '+', ('Ook!','Ook!'): '-', ('Ook!','Ook.'): '.'}
    return bf(''.join(m.get((t[i], t[i+1]), '') for i in range(0, len(t) - 1, 2)))
def atbash(s): return ''.join(chr(219-ord(c)) if c.islower() else chr(155-ord(c)) if c.isupper() else c for c in s)
def caesar(s, k): return ''.join(chr((ord(c)-97+k)%26+97) if c.islower() else chr((ord(c)-65+k)%26+65) if c.isupper() else c for c in s)
def rot47(s): return ''.join(chr(33+(ord(c)-33+47)%94) if 33  {out[-1]!r}')
print(''.join(out))
```

### exploitation: 3. How the solver does it

Files. The entry point is solvers/warmups/crib_decode.py (solve_set, solve_blob, _solve_once). It wraps the strict decoders of solvers/warmups/layered_decode.py; percent decoding is d_url, which uses urllib.parse.unquote_to_bytes and runs only on a payload that contains a %XX. Nothing was written for Day 30: no day_patch.py, no new reader. The shipped code read the day as it was armed (export , named in _open/warmups.log). Base and Time Trial (generic). The solver does not try to recognise "doub

**Expected:** .../artifact/blob.txt: calm-prairie-ridge-16   [url+url]   9 ms
.../time_trial/artifact/blob.txt: zesty-coral-flint-89   [url+url]   8 ms

### analysis: 7. Reproduce offline

Make no Game Master request. Copy the saved attempt to scratch and replay the copy. tools/run.py --offline with --no-save writes no file and says so. The solver also reads (read-only) the saved blobs of Days 1 to 30 under the repository's challenges/ to prove each day's chain. Expected: each run ends with RUN result=offline remaining=- unsure=0 missing=0 infra=false and no-save: nothing was written. Without --quiet the answers are printed as = . Checked against each folder's key.json, the base g

```bash
cd ~/huntress-ctf
S=$(mktemp -d)/day-30
mkdir -p "$S" && cp -R challenges/day-30/warmups-day-30 "$S/"

# The base, the Time Trial and the Mastery, each against its own copied attempt folder.
.venv/bin/python tools/run.py warmups-day-30 solvers/warmups/crib_decode.py --offline "$S/warmups-day-30" --no-save
.venv/bin/python tools/run.py warmups-day-30/time_trial solvers/warmups/crib_decode.py --offline "$S/warmups-day-30/time_trial" --no-save
.venv/bin/python tools/run.py warmups-day-30/mastery solvers/warmups/crib_decode.py --offline "$S/warmups-day-30/mastery" --no-save --quiet
```

### analysis: 7. Reproduce offline (command 2)

Make no Game Master request. Copy the saved attempt to scratch and replay the copy. tools/run.py --offline with --no-save writes no file and says so. The solver also reads (read-only) the saved blobs of Days 1 to 30 under the repository's challenges/ to prove each day's chain. Expected: each run ends with RUN result=offline remaining=- unsure=0 missing=0 infra=false and no-save: nothing was written. Without --quiet the answers are printed as = . Checked against each folder's key.json, the base g

```bash
.venv/bin/python solvers/warmups/crib_decode.py "$S/warmups-day-30/artifact/blob.txt" "$S/warmups-day-30/time_trial/artifact/blob.txt"
```

## Lessons Learned

- There were none on the morning. The lane finished at 09:00:08.274 by Game Master time with no agent
- A single Mastery member cannot be solved alone. crib_decode.py run from the command line on one
- The gate's Mastery projection said 0.01 s for one set today x 88 set(s), while the delivery held 148
- What to check first next time. On a Warmups morning, look at the first few characters of the base blob

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-30/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-30/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
