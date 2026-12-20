# Warmups - Day 18 - "Off the Rails" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61D4CC0B5BD389D9`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-18/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Name: "👶 Off the Rails" Prompt: "Three rails. One very zigzag commute." Delivery (base and Time Trial): one file, blob.txt. The base blob is 109 bytes with sha256 f721b74e…9de0. The Time Trial blob is 110 bytes with sha256 50867f17…238b. Each is a single line with no line break at the end. Delivery (Mastery): one zip, warmups-day-18-mastery.zip (50,857 bytes, sha256 7ffaf150…03b8). It holds 88 members, blob-01.txt to blob-88.txt (42,211 bytes in all). The members are stored, not compressed, and not encrypted (zipinfo shows stor for all 88, and no member has the encryption flag set). Question (the same in every mode; in the Mastery it is asked once per set, set1.message to set88.message): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? tools/qdiff.py (drift.md beside each attempt) found nothing new against Day 17: t

## Concept

Name: "👶 Off the Rails" Prompt: "Three rails. One very zigzag commute." Delivery (base and Time Trial): one file, blob.txt. The base blob is 109 bytes with sha256 f721b74e…9de0. The Time Trial blob is 110 bytes with sha256 50867f17…238b. Each is a single line with no line break at the end. Delivery (Mastery): one zip, warmups-day-18-mastery.zip (50,857 bytes, sha256 7ffaf150…03b8). It holds 88 members, blob-01.txt to blob-88.txt (42,211 bytes in all). The members are stored, not compressed, and not encrypted (zipinfo shows stor for all 88, and no member has the encryption flag set). Question (the same in every mode; in the Mastery it is asked once per set, set1.message to set88.message): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? tools/qdiff.py (drift.md beside each attempt) found nothing new against Day 17: t

## Objective

Reproduce the documented solution for Warmups - Day 18 - "Off the Rails" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.1 Recognise a transposition
- 2.1 Recognise a transposition (command 2)
- 2.2 Undo the rail fence
- 2.2 Undo the rail fence (command 2)

## Tools

python, strings, file

## Phases

### analysis: 2.1 Recognise a transposition

Every Warmups blob of Days 1 to 17 decodes to the same 87-character sentence followed by a slug: This blob looks like scrambled English, N kcnhwuTo,b saaeoemararm-o9iewr eoigti amp osle .... It has the sentence's capitals, punctuation and spaces, and it has exactly the right length: 87 for the sentence plus 22 for a slug like dapper-summit-brook-29 (three words, three hyphens, two digits). Take the sentence's characters out of the blob as a multiset. Every one of them is there, and what is left

Documented artifact:
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master:

**Expected:** 109 ['-', '-', '-', '2', '9', 'a', 'b', 'd', 'e', 'i', 'k', 'm', 'm', 'o', 'o', 'p', 'p', 'r', 'r', 's', 't', 'u'] sentence all present: True

### analysis: 2.1 Recognise a transposition (command 2)

Every Warmups blob of Days 1 to 17 decodes to the same 87-character sentence followed by a slug: This blob looks like scrambled English, N kcnhwuTo,b saaeoemararm-o9iewr eoigti amp osle .... It has the sentence's capitals, punctuation and spaces, and it has exactly the right length: 87 for the sentence plus 22 for a slug like dapper-summit-brook-29 (three words, three hyphens, two digits). Take the sentence's characters out of the blob as a multiset. Every one of them is there, and what is left

```bash
.venv/bin/python -I -c "
import collections, sys
b = open(sys.argv[1]).read()
crib = 'Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: '
print(len(b), sorted((collections.Counter(b) - collections.Counter(crib)).elements()),
      'sentence all present:', not (collections.Counter(crib) - collections.Counter(b)))
" challenges/day-18/warmups-day-18/artifact/blob.txt
```

**Expected:** 109 ['-', '-', '-', '2', '9', 'a', 'b', 'd', 'e', 'i', 'k', 'm', 'm', 'o', 'o', 'p', 'p', 'r', 'r', 's', 't', 'u'] sentence all present: True

### analysis: 2.2 Undo the rail fence

To encrypt with three rails, write the characters on rows 0, 1, 2, 1, 0, 1, 2, 1, … (a cycle of four), then read row 0, then row 1, then row 2. Row 0 holds positions 0, 4, 8, …, row 1 every odd position, and row 2 positions 2, 6, 10, …. The first character of the blob is therefore the first character of the plain text. Here it is N, as in "Nice", and the next ones, , k, c, are positions 4, 8 and 12 of "Nice work decoding". To decrypt, work out which plain-text position each blob character belong

```python
# unrail.py: python unrail.py  [rails]
import sys
c = open(sys.argv[1], encoding="utf-8").read()
rails = int(sys.argv[2]) if len(sys.argv) > 2 else 3
cycle = 2 * (rails - 1)
row = [min(i % cycle, cycle - i % cycle) for i in range(len(c))]   # 0,1,2,1,0,1,2,1,...
order = sorted(range(len(c)), key=lambda i: (row[i], i))           # positions, rail by rail
plain = [""] * len(c)
for k, i in enumerate(order):
    plain[i] = c[k]
print("".join(plain))
```

**Expected:** output is gibberish, which confirms 3.

### analysis: 2.2 Undo the rail fence (command 2)

To encrypt with three rails, write the characters on rows 0, 1, 2, 1, 0, 1, 2, 1, … (a cycle of four), then read row 0, then row 1, then row 2. Row 0 holds positions 0, 4, 8, …, row 1 every odd position, and row 2 positions 2, 6, 10, …. The first character of the blob is therefore the first character of the plain text. Here it is N, as in "Nice", and the next ones, , k, c, are positions 4, 8 and 12 of "Nice work decoding". To decrypt, work out which plain-text position each blob character belong

Documented artifact:
$ .venv/bin/python -I unrail.py challenges/day-18/warmups-day-18/artifact/blob.txt
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: dapper-summit-brook-29
$ .venv/bin/python -I unrail.py challenges/day-18/warmups-day-18/time_trial/artifact/blob.txt
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: handy-pillow-juniper-48

**Expected:** output is gibberish, which confirms 3.

### analysis: 2.2 Undo the rail fence (command 3)

To encrypt with three rails, write the characters on rows 0, 1, 2, 1, 0, 1, 2, 1, … (a cycle of four), then read row 0, then row 1, then row 2. Row 0 holds positions 0, 4, 8, …, row 1 every odd position, and row 2 positions 2, 6, 10, …. The first character of the blob is therefore the first character of the plain text. Here it is N, as in "Nice", and the next ones, , k, c, are positions 4, 8 and 12 of "Nice work decoding". To decrypt, work out which plain-text position each blob character belong

Documented artifact:
$ .venv/bin/python -I solvers/common/classical.py challenges/day-18/warmups-day-18/artifact/blob.txt --crib 'Nice work decoding this warmup!'
LOOKS letters=86 ioc=0.0542 chi2=28
...
CRIB    rail:3.0       Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: dapper-summit-brook-29
SCORE   rail:3.0 (fitness -4.77)  ...
SCORE   rail:3.2 (fitness -4.77)  29Nice work decoding this warmup! ... Game Master: dapper-summit-brook-

**Expected:** output is gibberish, which confirms 3.

### analysis: 2.3 The Mastery blob

Each blob-NN.txt holds 18 numbered records, NNpayload, one per line (all 88 members have 18). Record *k* is written in Day k's encoding, and the records together make the sentence and that set's slug. Set 1 (payloads abridged): The slug of set 1 is lucky-pillow-copper-56 (variant-specific). The text is cut at floor(k*L/18), where L is the length of the sentence plus the slug. For a 109-character text every record but the last holds 6 characters and record 18 holds 7; for a 108-character text all

Documented artifact:
01	TmljZSB3                        base64              -> "Nice w"
02	bex qr                          rot13               -> "ork de"
03	636f64696e67                    hex                 -> "coding"
04	00100000 01110100 …             binary              -> " this "
05	119 97 114 109 …                decimal             -> "warmup"
06	041 040 124 157 …               octal               -> "! To s"
07	%6f%6c%76%65%2c%20              URL escapes         -> "olve, "
08	&#115;&#117;…                   HTML entities       -> "submit"
09	" th…"           \u escapes          -> " this "
10	MV4GCY3UEA======                base32              -> "exact "
11	YW5zd2Vy                        base64              -> "answer"
12	ht ot                           reversed            -> " to th"
13	v Tznv                          atbash              -> "e Game"
14	 Thzal                          Caesar, back 7      -> " Maste"
15	Ci =F4                          rot47

### analysis: 2.3 The Mastery blob (command 2)

Each blob-NN.txt holds 18 numbered records, NNpayload, one per line (all 88 members have 18). Record *k* is written in Day k's encoding, and the records together make the sentence and that set's slug. Set 1 (payloads abridged): The slug of set 1 is lucky-pillow-copper-56 (variant-specific). The text is cut at floor(k*L/18), where L is the length of the sentence plus the slug. For a 109-character text every record but the last holds 6 characters and record 18 holds 7; for a 108-character text all

```python
# records.py: decode one Mastery blob, record k with Day k's encoding
import base64, codecs, html, string, sys, urllib.parse

def unrail(c, rails=3):                       # the same as unrail.py
    cycle = 2 * (rails - 1)
    row = [min(i % cycle, cycle - i % cycle) for i in range(len(c))]
    order = sorted(range(len(c)), key=lambda i: (row[i], i))
    plain = [""] * len(c)
    for k, i in enumerate(order):
        plain[i] = c[k]
    return "".join(plain)

L, U = string.ascii_lowercase, string.ascii_uppercase
ATBASH = str.maketrans(L + U, L[::-1] + U[::-1])
BACK7 = str.maketrans(L + U, L[-7:] + L[:-7] + U[-7:] + U[:-7])
ROT47 = str.maketrans("".join(map(chr, range(33, 127))),
                      "".join(chr(33 + (i + 47) % 94) for i in range(94)))
MORSE = dict(zip("----- .---- ..--- ...-- ....- ..... -.... --... ---.. ----. .- -... -.-. -.. . ..-.".split(),
                 "0123456789abcdef"))
DAY = {
    1: lambda p: base64.b64decode(p).decode(),
    2: lambda p: codecs.decode(p, "rot13"),
    3: lambda p: bytes.fromhex(p).decode(),
    4: lambda p: "".join(chr(int(x, 2)) for x in p.split()),
    5: lambda p: "".join(chr(int(x)) for x in p.split()),
    6: lambda p: "".join(chr(int(x, 8)) for x in p.split()),
    7: urllib.parse.unquote,
    8: html.unescape,
    9: lambda p: p.strip('"').encode().decode("unicode_escape"),
    10: lambda p: base64.b32decode(p).decode(),
    11: lambda p: base64.b64decode(p).decode(),
    12: lambda p: p[::-1],
    13: lambda p: p.translate(ATBASH),
    14: lambda p: p.translate(BACK7),
    15: lambda p: p.translate(ROT47),
    16: lambda p: bytes.fromhex("".join(MORSE[x] for x in p.split())).decode(),
    17: lambda p: bytes.fromhex("".join("%x" % int(g.translate(str.maketrans("ab", "01")), 2)
                                       for g in p.split())).decode(),
    18: unrail,
}
out = []
for line in open(sys.argv[1], encoding="utf-8").read().splitlines():
    if line.strip():
        k, payload = line.split("\t", 1)
        out.append(DAY[int(k)](payload))
print("".join(out))
```

### analysis: 2.3 The Mastery blob (command 3)

Each blob-NN.txt holds 18 numbered records, NNpayload, one per line (all 88 members have 18). Record *k* is written in Day k's encoding, and the records together make the sentence and that set's slug. Set 1 (payloads abridged): The slug of set 1 is lucky-pillow-copper-56 (variant-specific). The text is cut at floor(k*L/18), where L is the length of the sentence plus the slug. For a 109-character text every record but the last holds 6 characters and record 18 holds 7; for a 108-character text all

```bash
W=$(mktemp -d) && unzip -oq challenges/day-18/warmups-day-18/mastery/artifact/warmups-day-18-mastery.zip -d "$W"
.venv/bin/python -I records.py "$W/blob-01.txt"
# Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: lucky-pillow-copper-56
```

### analysis: 7. Reproduce offline

Never run the tools inside challenges/. Work on a copy whose path keeps day-18/warmups-day-18, so preflight.py finds the lane's solver by the path. No Game Master request is made by any command below. Results on 2026-10-18: base 1/1 equals_key true in about 0.05 s, Time Trial 1/1 true in about 0.03 s, Mastery 88/88 true with nothing missing or unsure in about 0.48 s. The Mastery replay reads the saved Day 1 to 18 base and Time Trial blobs under the repository's challenges/ (read-only, through la

```bash
cd ~/huntress-ctf
W=$(mktemp -d)/day-18 && mkdir -p "$W"
cp -R challenges/day-18/warmups-day-18 "$W/"

# the solver on the two single blobs (prints the slug, the chain rail:3.0, the time, and the decoded text)
.venv/bin/python solvers/warmups/crib_decode.py "$W/warmups-day-18/artifact/blob.txt"
.venv/bin/python solvers/warmups/crib_decode.py "$W/warmups-day-18/time_trial/artifact/blob.txt"

# replay each saved attempt against its key.json (JSON: answered, missing, unsure, equals_key, seconds)
.venv/bin/python tools/preflight.py --replay "$W/warmups-day-18"
.venv/bin/python tools/preflight.py --replay "$W/warmups-day-18/time_trial"
.venv/bin/python tools/preflight.py --replay "$W/warmups-day-18/mastery"
```

## Lessons Learned

- A Time Trial gate NO for an answer that replays fine. The opener banked the base at 09:00:04. Its
- The solver files of the armed export () and the repository
- So the miss was not reproduced, and its cause was not established. The look-ahead had recorded one
- What to check first next time: if the base is CORRECT and a gate says missing, run
- Compared with Day 17, when the base stopped with no reader, a day_patch.py was written and the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-18/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
