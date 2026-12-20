# Warmups - Day 15 - "Room Forty-Seven" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4ACD563A1BB4B86`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-15/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt. Even the punctuation went for a spin. The challenge name is "Room Forty-Seven" - a strong hint, read together with "punctuation," that the cipher is ROT47. Delivered. Base and Time Trial: a single file blob.txt (107 bytes for our base variant), a one-line ROT47-encoded message. Mastery: a ZIP, warmups-day-15-mastery.zip, holding 73 members blob-01.txt ... blob-73.txt (one per set, plain - not encrypted). Each Mastery blob is structured differently from the base (see section 5). Questions and answer format. Every mode asks the same single question, under answer id message (Mastery prefixes it per set: set1.message ... set73.message): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? answer_format.kind: pattern answer_format.syntax: *three lowercase words separated by hyphens, followed by a hyphen and a two-dig

## Concept

Prompt. Even the punctuation went for a spin. The challenge name is "Room Forty-Seven" - a strong hint, read together with "punctuation," that the cipher is ROT47. Delivered. Base and Time Trial: a single file blob.txt (107 bytes for our base variant), a one-line ROT47-encoded message. Mastery: a ZIP, warmups-day-15-mastery.zip, holding 73 members blob-01.txt ... blob-73.txt (one per set, plain - not encrypted). Each Mastery blob is structured differently from the base (see section 5). Questions and answer format. Every mode asks the same single question, under answer id message (Mastery prefixes it per set: set1.message ... set73.message): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? answer_format.kind: pattern answer_format.syntax: *three lowercase words separated by hyphens, followed by a hyphen and a two-dig

## Objective

Reproduce the documented solution for Warmups - Day 15 - "Room Forty-Seven" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.1 The base (and Time Trial): one ROT47 pass
- 2.1 The base (and Time Trial): one ROT47 pass (command 2)
- 2.2 The Mastery blobs: fifteen records, one encoding each
- The Mastery, shipped solver

## Tools

python, strings, file

## Phases

### analysis: 2.1 The base (and Time Trial): one ROT47 pass

Look at the bytes. They are clearly printable but scrambled, and the scramble touches punctuation and digits, which rules out a letters-only cipher like ROT13: ROT47 rotates each character in the printable range (ASCII 33-126) by 47 positions, wrapping within that 94-character band. It is its own inverse applied twice, so one pass of "+47 mod 94" both encodes and decodes: The whole family uses the same fixed template: Nice work decoding this warmup! To solve, submit this exact answer to the Game

```bash
cat challenges/day-15/warmups-day-15/artifact/blob.txt
}:46 H@CFAP %@ D@=G6[ DF3>:E E9:D 6I24E 2?DH6C E@ E96 v2>6 |2DE6Ci DF??J\42DE=6\@A2=\he
```

**Fallback:** if the title did not give it away: every byte lands in the printable range, nothing decodes under ROT13 (letters move but }, digits and @ do not change, so the result stays gibberish), and a ROT47 pass produces clean English.

### analysis: 2.1 The base (and Time Trial): one ROT47 pass (command 2)

Look at the bytes. They are clearly printable but scrambled, and the scramble touches punctuation and digits, which rules out a letters-only cipher like ROT13: ROT47 rotates each character in the printable range (ASCII 33-126) by 47 positions, wrapping within that 94-character band. It is its own inverse applied twice, so one pass of "+47 mod 94" both encodes and decodes: The whole family uses the same fixed template: Nice work decoding this warmup! To solve, submit this exact answer to the Game

```text
$ .venv/bin/python -I - <<'PY'
blob = open("challenges/day-15/warmups-day-15/artifact/blob.txt","rb").read().decode()
def rot47(s):
    return "".join(chr(33+((ord(c)-33+47)%94)) if 33<=ord(c)<=126 else c for c in s)
print(rot47(blob))
PY
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: sunny-castle-opal-96
```

**Fallback:** if the title did not give it away: every byte lands in the printable range, nothing decodes under ROT13 (letters move but }, digits and @ do not change, so the result stays gibberish), and a ROT47 pass produces clean English.

### analysis: 2.2 The Mastery blobs: fifteen records, one encoding each

Each Mastery blob is not a single ROT47 line. Open one: It is fifteen tab-separated records, numbered 01..15. Record N is written in the encoding that was Day N's own warmup twist, and each record holds one consecutive slice of the same full message. Decode each record by its day's scheme and concatenate the pieces, and you get the familiar sentence plus this set's slug. The per-day schemes (the Warmups rotation, Days 1-15): The slice boundaries follow a fixed rule, cut at floor(k * L / N) where

```bash
cat challenges/day-15/warmups-day-15/mastery/members/blob-01.txt
01	TmljZSB3bw==
02	ex qrpb
03	64696e67207468
04	01101001 01110011 00100000 01110111 01100001 01110010 01101101
05	117 112 33 32 84 111 32 115
06	157 154 166 145 054 040 163
07	%75%62%6d%69%74%20%74
08	&#104;&#105;&#115;&#32;&#101;&#120;&#97;
09	"\u0063\u0074\u0020\u0061\u006e\u0073\u0077"
10	MVZCA5DPEB2GQ===
11	ZSBHYW1lIA
12	:retsaM
13	 grwb-y
14	hzrla-j
15	@AA6C\eg
```

**Expected:** $ .venv/bin/python -I solvers/warmups/day_patch.py \
    challenges/day-15/warmups-day-15/mastery/members/blob-01.txt
challenges/day-15/warmups-day-15/mastery/members/blob-01.txt tidy-basket-copper-68

### exploitation: The Mastery, shipped solver

crib_decode reads a numbered-record blob with its _by_days / _day_walk path: each record is decoded by the chain that reads both saved base blobs of its own day, the pieces are joined, and the result is accepted when it is the sentence plus one slug. This closed 70 of our 73 sets directly. The three it left open (sets 6, 16, 32) are the interesting ones. In each, the deterministic per-day read (_by_days / _day_walk) did not close the set, so it fell through to the broader cipher search, whose on

**Expected:** no answer: 1800 slug-shaped reading(s), none with enough known words
(best 'eager-squirrel-mosaic-25' has 3); record 15 of 15 is 8 bytes ...
best readings: 'Var\rAd' via b92 | 'Ine\rNq' via b92+rot13 | 'osaic-25' via rot47

### analysis: The Mastery fix, `day_patch.py`

The fix is tiny and deterministic. It defines only answer(q, files, ctx) (it is asked only about questions the shipped solver left None or unsure). It: 1. splits the blob into its 15 numbered records (REC = ^(\d{2})\t(.*)$), and bails unless they are exactly records 1..15; 2. decodes record N with a fixed decoder for day N (DAY table: base64, ROT13, hex, binary, decimal, octal, URL-unquote, HTML-unescape, JSON string, base32, unpadded base64, reverse, atbash, Caesar-7, ROT47); 3. refuses (return

Documented artifact:
NOTE warmups set 6 message: answered by day_patch.py (no answer: 1800 slug-shaped reading(s) ... via rot47)
NOTE warmups set 16 message: answered by day_patch.py (... the search was not made: day_patch.py was asked first (row (a)))
NOTE warmups set 32 message: answered by day_patch.py (...)
mode=mastery ... questions=73 answered=73 format_problems=0

**Expected:** return None) if a letters-only record (2, 13, 14) decoded to anything containing a digit - a guard against a mis-decode; 4.

### analysis: 8. Reproduce offline

All commands are read-only or run on a copy - tools/run.py (even offline) rewrites files inside the attempt folder, so never point it at the saved attempt directly. Use .venv/bin/python. From the repo root (~/huntress-ctf): Base (ROT47, one line): One Mastery set by hand (the patch's main joins the 15 per-day records and reads the slug; this only reads the file): Full offline replay through the runner (copy first, then replay the copy): To see the shipped solver's original gap (70/73, the fix di

```bash
.venv/bin/python -I -  sunny-castle-opal-96 (variant-specific)
PY
```

### analysis: 8. Reproduce offline (command 2)

All commands are read-only or run on a copy - tools/run.py (even offline) rewrites files inside the attempt folder, so never point it at the saved attempt directly. Use .venv/bin/python. From the repo root (~/huntress-ctf): Base (ROT47, one line): One Mastery set by hand (the patch's main joins the 15 per-day records and reads the slug; this only reads the file): Full offline replay through the runner (copy first, then replay the copy): To see the shipped solver's original gap (70/73, the fix di

```bash
.venv/bin/python -I solvers/warmups/day_patch.py \
  challenges/day-15/warmups-day-15/mastery/members/blob-06.txt
# -> blob-06.txt eager-squirrel-mosaic-25   (variant-specific)
```

### analysis: 8. Reproduce offline (command 3)

All commands are read-only or run on a copy - tools/run.py (even offline) rewrites files inside the attempt folder, so never point it at the saved attempt directly. Use .venv/bin/python. From the repo root (~/huntress-ctf): Base (ROT47, one line): One Mastery set by hand (the patch's main joins the 15 per-day records and reads the slug; this only reads the file): Full offline replay through the runner (copy first, then replay the copy): To see the shipped solver's original gap (70/73, the fix di

```bash
SP=/tmp/warmups-d15                 # any empty scratch dir
# -- base --
mkdir -p "$SP/base"
cp challenges/day-15/warmups-day-15/attempt.json "$SP/base/"
cp -R challenges/day-15/warmups-day-15/artifact   "$SP/base/"
.venv/bin/python -I tools/run.py warmups-day-15 \
  solvers/warmups/crib_decode.py --offline "$SP/base" --no-submit --quiet
cat "$SP/base/answers.dry-run.json"     # {"message": "sunny-castle-opal-96"}

# -- mastery (73 sets) --
cp -R challenges/day-15/warmups-day-15/mastery "$SP/mstry"
.venv/bin/python -I tools/run.py warmups-day-15/mastery \
  solvers/warmups/crib_decode.py --offline "$SP/mstry" --no-submit --quiet
# -> questions=73 answered=73 format_problems=0 ; sets 6/16/32 answered by day_patch.py
```

## Lessons Learned

- The base was a non-event. ROT47 had been staged as a candidate twist back
- The real gap was the Mastery's ROT47 slug-only record. The shipped
- Fail-closed was correct, not a bug. Returning None on an unvouchable
- Follow-up (post-day). The lane's notes.md records the plan: fold the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-15/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
