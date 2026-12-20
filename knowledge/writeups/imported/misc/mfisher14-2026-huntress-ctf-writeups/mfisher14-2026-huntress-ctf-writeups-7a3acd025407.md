# Warmups - Day 17 - "Bacon Bits" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27BB1D97C307A7E0`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-17/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same in all three modes): Sixteen guests. Five little a's and b's apiece. "Sixteen" points at the 16 hex digits. "Five little a's and b's apiece" describes the groups of five a/b symbols, one group per hex digit. The name "Bacon Bits" points at Bacon's cipher. What is delivered Base: one file, blob.txt, 1,295 bytes (sha256 5d383d7e...b924e67413). It is one line of 216 groups of five, separated by single spaces, with no trailing newline. 216 hex digits make 108 bytes of text. Time Trial: one blob.txt, 1,283 bytes (sha256 f69de16c...63bcc55c8), 214 groups, 107 bytes of text. Mastery: one delivery, warmups-day-17-mastery.zip (49,038 bytes, sha256 5faf8072...1222439). It is a plain zip, with no password and no compression, holding 83 members, blob-01.txt to blob-83.txt (40,882 bytes in all, about 490 each). Their layout is in section 3 (Mastery) and section 5. Question. Every mod

## Concept

Prompt (the same in all three modes): Sixteen guests. Five little a's and b's apiece. "Sixteen" points at the 16 hex digits. "Five little a's and b's apiece" describes the groups of five a/b symbols, one group per hex digit. The name "Bacon Bits" points at Bacon's cipher. What is delivered Base: one file, blob.txt, 1,295 bytes (sha256 5d383d7e...b924e67413). It is one line of 216 groups of five, separated by single spaces, with no trailing newline. 216 hex digits make 108 bytes of text. Time Trial: one blob.txt, 1,283 bytes (sha256 f69de16c...63bcc55c8), 214 groups, 107 bytes of text. Mastery: one delivery, warmups-day-17-mastery.zip (49,038 bytes, sha256 5faf8072...1222439). It is a plain zip, with no password and no compression, holding 83 members, blob-01.txt to blob-83.txt (40,882 bytes in all, about 490 each). Their layout is in section 3 (Mastery) and section 5. Question. Every mod

## Objective

Reproduce the documented solution for Warmups - Day 17 - "Bacon Bits" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 8. Reproduce offline
- 8. Reproduce offline (command 2)
- 8. Reproduce offline (command 3)

## Tools

python, strings, file

## Phases

### analysis: 8. Reproduce offline

Never run the tools on the saved folders. They can rewrite files. Work on a copy. The first three replays use the live fix solvers/warmups/day_patch.py as it stands in the checkout (untracked); once it is folded into crib_decode.py and deleted, the folded solver should give the same result. To decode every Mastery set by hand with the per-day table of section 3, save this as $T/mastery_by_hand.py (outside the attempt folder and outside the repository). It prints 83 slugs, and all 83 equal key.js

```bash
REPO=~/huntress-ctf
T=$(mktemp -d); cp -R $REPO/challenges/day-17/warmups-day-17 $T/w17
cd $REPO

# the base and the Time Trial by the lane solver with today's day_patch.py (equals_key true)
.venv/bin/python tools/preflight.py --replay $T/w17 --solver solvers/warmups/crib_decode.py
.venv/bin/python tools/preflight.py --replay $T/w17/time_trial --solver solvers/warmups/crib_decode.py

# the Mastery (83 of 83, about 0.9 s)
.venv/bin/python tools/preflight.py --replay $T/w17/mastery --solver solvers/warmups/crib_decode.py

# the members, for reading by hand
python3 -m zipfile -e $T/w17/mastery/artifact/warmups-day-17-mastery.zip $T/out
```

### analysis: 8. Reproduce offline (command 2)

Never run the tools on the saved folders. They can rewrite files. Work on a copy. The first three replays use the live fix solvers/warmups/day_patch.py as it stands in the checkout (untracked); once it is folded into crib_decode.py and deleted, the folded solver should give the same result. To decode every Mastery set by hand with the per-day table of section 3, save this as $T/mastery_by_hand.py (outside the attempt folder and outside the repository). It prints 83 slugs, and all 83 equal key.js

```python
import sys, glob, json, base64, html, urllib.parse
MORSE = {'-----': '0', '.----': '1', '..---': '2', '...--': '3', '....-': '4', '.....': '5',
         '-....': '6', '--...': '7', '---..': '8', '----.': '9',
         '.-': 'a', '-...': 'b', '-.-.': 'c', '-..': 'd', '.': 'e', '..-.': 'f'}
def rot(s, n):
    return ''.join(chr((ord(c) - b + n) % 26 + b) if c.isalpha() else c
                   for c in s for b in [97 if c.islower() else 65])
def b64(s):
    return base64.b64decode(s + '=' * (-len(s) % 4)).decode()
def bacon_hex(s):
    v = [int(g.translate(str.maketrans('ab', '01')), 2) for g in s.split()]
    return bytes(16 * v[i] + v[i + 1] for i in range(0, len(v), 2)).decode()
DAY = {1: b64, 2: lambda s: rot(s, 13), 3: lambda s: bytes.fromhex(s).decode(),
       4: lambda s: ''.join(chr(int(x, 2)) for x in s.split()),
       5: lambda s: ''.join(chr(int(x)) for x in s.split()),
       6: lambda s: ''.join(chr(int(x, 8)) for x in s.split()),
       7: urllib.parse.unquote, 8: html.unescape, 9: json.loads,
       10: lambda s: base64.b32decode(s).decode(), 11: b64, 12: lambda s: s[::-1],
       13: lambda s: ''.join(chr(219 - ord(c)) if c.islower() else chr(155 - ord(c)) if c.isupper() else c for c in s),
       14: lambda s: rot(s, -7),
       15: lambda s: ''.join(chr(33 + (ord(c) + 14) % 94) if 33 <= ord(c) <= 126 else c for c in s),
       16: lambda s: bytes.fromhex(''.join(MORSE[t] for t in s.split())).decode(),
       17: bacon_hex}
for f in sorted(glob.glob(sys.argv[1] + '/blob-*.txt')):
    recs = [line.split('\t', 1) for line in open(f).read().split('\n') if line.strip()]
    text = ''.join(DAY[int(n)](p) for n, p in recs)
    print(f.rsplit('/', 1)[1], text.rsplit(': ', 1)[1])
```

### analysis: 8. Reproduce offline (command 3)

Never run the tools on the saved folders. They can rewrite files. Work on a copy. The first three replays use the live fix solvers/warmups/day_patch.py as it stands in the checkout (untracked); once it is folded into crib_decode.py and deleted, the folded solver should give the same result. To decode every Mastery set by hand with the per-day table of section 3, save this as $T/mastery_by_hand.py (outside the attempt folder and outside the repository). It prints 83 slugs, and all 83 equal key.js

```bash
python3 -I $T/mastery_by_hand.py $T/out | head -3
# blob-01.txt merry-pillow-maple-81
# blob-02.txt quick-daisy-ripple-65
# blob-03.txt deft-storm-clover-78
```

## Lessons Learned

- The base cost about a minute because no reader existed, and the docs said it never
- The first Mastery start answered 6 of 83, because the template's answer() does not
- No gate tested the patch on a Mastery before the Mastery started. The first Mastery
- The Day 16 fold held. On Day 16 the walk stopped at record 9 in 45 of 78 sets
- What to check first next time: (1) decode the base by hand (the alphabet count gives

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-17/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-17/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
