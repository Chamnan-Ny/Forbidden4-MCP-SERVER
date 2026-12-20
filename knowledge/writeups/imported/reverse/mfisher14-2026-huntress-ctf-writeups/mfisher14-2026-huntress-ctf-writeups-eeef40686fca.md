# Warmups — Day 28 — " Back in Sixteen"

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-893D39AD1E679E73`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-28/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt. Our sixteen-fingered friend is walking backwards. Delivery. One text file, blob.txt (base and Time Trial). The base blob is 220 hex characters on a single line; the Time Trial blob is 214. The Mastery delivery is a single AES-less zip, warmups-day-28-mastery.zip (303,140 bytes), holding 138 members blob-01.txt … blob-138.txt, one per set. Questions. Every mode asks the same single question, repeated per set in the Mastery: id message (base/TT), setN.message (Mastery) — *"Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit?"* answer_format.kind: pattern answer_format.syntax: *"three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only"* normalization: trim So the answer is always a slug of the shape word-word-word-NN (for example speedy-button-nugget-52, our base

## Concept

Prompt. Our sixteen-fingered friend is walking backwards. Delivery. One text file, blob.txt (base and Time Trial). The base blob is 220 hex characters on a single line; the Time Trial blob is 214. The Mastery delivery is a single AES-less zip, warmups-day-28-mastery.zip (303,140 bytes), holding 138 members blob-01.txt … blob-138.txt, one per set. Questions. Every mode asks the same single question, repeated per set in the Mastery: id message (base/TT), setN.message (Mastery) — *"Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit?"* answer_format.kind: pattern answer_format.syntax: *"three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only"* normalization: trim So the answer is always a slug of the shape word-word-word-NN (for example speedy-button-nugget-52, our base

## Objective

Reproduce the documented solution for Warmups — Day 28 — " Back in Sixteen" and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- Base and Time Trial
- Mastery
- Mastery (command 2)

## Tools

python, file

## Phases

### analysis: 1. The task

Prompt. Our sixteen-fingered friend is walking backwards. Delivery. One text file, blob.txt (base and Time Trial). The base blob is 220 hex characters on a single line; the Time Trial blob is 214. The Mastery delivery is a single AES-less zip, warmups-day-28-mastery.zip (303,140 bytes), holding 138 members blob-01.txt … blob-138.txt, one per set. Questions. Every mode asks the same single question, repeated per set in the Mastery: id message (base/TT), setN.message (Mastery) — *"Decode the assig

Documented artifact:
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master:

### analysis: Base and Time Trial

The blob is one long run of hex digits. The prompt tells you the trick: sixteen fingers (hex), walking backwards (reversed). Reverse the whole hex string first, then hex-decode: Output: The slug on that final line is the answer: speedy-button-nugget-52 (base, variant-specific). The Time Trial blob decodes the same way to silly-chimney-ivy-29. Two sanity checks tell you the direction is right: Reverse first, then decode — not decode then reverse. If you hex-decode the raw string you get garbage;

```bash
cd ~/huntress-ctf
.venv/bin/python -I -c "
h = open('challenges/day-28/warmups-day-28/artifact/blob.txt').read().strip()
print(len(h), 'hex chars')          # 220
print(bytes.fromhex(h[::-1]).decode('latin1'))
"
```

**Expected:** 220 hex chars
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: speedy-button-nugget-52

### analysis: Mastery

Each Mastery set blob is cumulative: it is not one hex string, but 28 numbered records, one per day of the event, each record encoded in *that day's* scheme. Concatenated, the records spell out the same Nice work … : sentence. Look at blob-01.txt (set 1): Record NN is Day NN's encoding of the next slice of the sentence+slug. Decode each by its day's scheme and join: 01 Tmlj → base64 → Nic 02 r jb → rot13 → e wo 03 726b2064 → hex → rk d … (Day 16 Morse, Day 17 Bacon, Day 19 UTF-16LE, Day 20 UTF-1

Documented artifact:
01	Tmlj
02	r jb
03	726b2064
...
16	--... ....- ..--- ----- -.... .---- -.... .
17	aabbb aaabb aabbb aabbb aabba aabab aabbb aaaba
...
24	1:h,1:i,1:n,1:g,
...
27	Ook. Ook. Ook. ...
28	9363d277

### analysis: Mastery (command 2)

Each Mastery set blob is cumulative: it is not one hex string, but 28 numbered records, one per day of the event, each record encoded in *that day's* scheme. Concatenated, the records spell out the same Nice work … : sentence. Look at blob-01.txt (set 1): Record NN is Day NN's encoding of the next slice of the sentence+slug. Decode each by its day's scheme and join: 01 Tmlj → base64 → Nic 02 r jb → rot13 → e wo 03 726b2064 → hex → rk d … (Day 16 Morse, Day 17 Bacon, Day 19 UTF-16LE, Day 20 UTF-1

```bash
.venv/bin/python -I -c "print(bytes.fromhex('9363d277'[::-1]).decode())"   # -> w-69
```

### analysis: 4. The live fix that closed the Mastery

The shipped solver returned None on every Mastery set (section 7). A lane agent wrote solvers/warmups/day_patch.py (the lane's live-fix file; written 09:12:04), which adds Day 28's encoding as a single strict decoder rather than a two-step chain: The patch loads a *private copy* of crib_decode.py and registers decode() via add_strict (it refuses plain words, so it qualifies as a strict decoder and lands in _STRICT_NAMES). Its _prove_today() then checks that decode() alone reads both of today's s

```python
NAME = "revhex"

def decode(b: bytes):
    s = "".join(bytes(b).decode("ascii").split())   # strip whitespace / trailing newline
    if not s or len(s) % 2:
        return None
    try:
        return bytes.fromhex(s[::-1])               # reverse the hex string, then hex-decode
    except ValueError:
        return None                                 # not valid reversed-hex -> refuse (strict)
```

**Expected:** returned None on every Mastery set (section 7).

### analysis: 4. The live fix that closed the Mastery (command 2)

The shipped solver returned None on every Mastery set (section 7). A lane agent wrote solvers/warmups/day_patch.py (the lane's live-fix file; written 09:12:04), which adds Day 28's encoding as a single strict decoder rather than a two-step chain: The patch loads a *private copy* of crib_decode.py and registers decode() via add_strict (it refuses plain words, so it qualifies as a strict decoder and lands in _STRICT_NAMES). Its _prove_today() then checks that decode() alone reads both of today's s

```bash
.venv/bin/python -I solvers/warmups/day_patch.py challenges/day-28/warmups-day-28/artifact/blob.txt
# decode() is taken as a strict decoder: revhex
# .../blob.txt: speedy-button-nugget-52   [revhex]
```

**Expected:** returned None on every Mastery set (section 7).

### analysis: 8. Reproduce offline

All commands read saved bytes only; none contacts the Game Master. Use .venv/bin/python. Replays are run on a copy under /tmp so nothing rewrites the saved attempt. Decode the base and Time Trial by hand: Decode Mastery record 28 of set 1 (the Day 28 slice): Run the live-fix patch standalone on any blob: Replay the saved attempts with the shipped solver + the lane's day_patch.py (copy to /tmp first; the dir must sit under a day-NN// path so the tool can find the lane's patch): Expected (verified

```bash
cd ~/huntress-ctf
for f in artifact/blob.txt time_trial/artifact/blob.txt; do
  .venv/bin/python -I -c "
h=open('challenges/day-28/warmups-day-28/$f').read().strip()
print('$f ->', bytes.fromhex(h[::-1]).decode('latin1').rsplit(': ',1)[-1])
"
done
# artifact/blob.txt -> speedy-button-nugget-52
# time_trial/artifact/blob.txt -> silly-chimney-ivy-29
```

### analysis: 8. Reproduce offline (command 2)

All commands read saved bytes only; none contacts the Game Master. Use .venv/bin/python. Replays are run on a copy under /tmp so nothing rewrites the saved attempt. Decode the base and Time Trial by hand: Decode Mastery record 28 of set 1 (the Day 28 slice): Run the live-fix patch standalone on any blob: Replay the saved attempts with the shipped solver + the lane's day_patch.py (copy to /tmp first; the dir must sit under a day-NN// path so the tool can find the lane's patch): Expected (verified

```bash
.venv/bin/python -I -c "print(bytes.fromhex('9363d277'[::-1]).decode())"   # -> w-69
```

### analysis: 8. Reproduce offline (command 3)

All commands read saved bytes only; none contacts the Game Master. Use .venv/bin/python. Replays are run on a copy under /tmp so nothing rewrites the saved attempt. Decode the base and Time Trial by hand: Decode Mastery record 28 of set 1 (the Day 28 slice): Run the live-fix patch standalone on any blob: Replay the saved attempts with the shipped solver + the lane's day_patch.py (copy to /tmp first; the dir must sit under a day-NN// path so the tool can find the lane's patch): Expected (verified

```bash
.venv/bin/python -I solvers/warmups/day_patch.py challenges/day-28/warmups-day-28/artifact/blob.txt
```

## Lessons Learned

- Record 28 is the last, slug-only record, contributing only slug characters (w-69), fewer than PIN
- Its chain ('reverse','hex') is _any_text (it reads something) but not _self_pinning — reverse is a
- For such a record _by_days demands the *delivery's* consensus vouch (ctx['siblings']) to confirm the
- Owner (day_patch.py, shipped): revhex as a single strict decoder → last record self-pins.
- Helper 1 (patch-helper1.py): an override() that fills each None set via the same reverse-hex strict step.
- Helper 2 (patch-helper2.py): a walk-aware patch that answers a None only when the walk completes and each

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-28/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
