# Big Entrance: Day 20, Warmups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0679F69BF8FA6CE9`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-20/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt was "Same bar. This time the big one goes first." It answers Day 19's prompt, "Two bytes walk into a bar. The little one goes first." Day 19 was little-endian and Day 20 is big-endian. The base and the Time Trial each deliver one file, blob.txt. Each is 440 bytes of lowercase hex on one line, with no line break. There is one question, under answer id message: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format: pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. The Mastery asks the same question 98 times, under ids set1.message to set98.message. Set N names the file blob-NN.txt. All 98 files come in one delivery, warmups-day-20-mastery.zip (58,088 bytes). It is a plain zip with stored members and no encr

## Concept

The prompt was "Same bar. This time the big one goes first." It answers Day 19's prompt, "Two bytes walk into a bar. The little one goes first." Day 19 was little-endian and Day 20 is big-endian. The base and the Time Trial each deliver one file, blob.txt. Each is 440 bytes of lowercase hex on one line, with no line break. There is one question, under answer id message: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format: pattern, "three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only". Normalization: trim. The Mastery asks the same question 98 times, under ids set1.message to set98.message. Set N names the file blob-NN.txt. All 98 files come in one delivery, warmups-day-20-mastery.zip (58,088 bytes). It is a plain zip with stored members and no encr

## Objective

Reproduce the documented solution for Big Entrance: Day 20, Warmups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Base and Time Trial
- Mastery
- Mastery (command 2)
- 8. Reproduce offline

## Tools

python, file, git

## Phases

### analysis: Base and Time Trial

The hex starts with feff004e00690063. Undo the hex and you get the byte order mark FE FF, followed by two-byte units whose high byte is 00. That is UTF-16 in big-endian order with its mark ("the big one goes first"). Day 19's blob started fffe4e00..., the same text in little-endian order. Both blobs decode to the lane's usual sentence (the saved base blobs of Days 1 to 19 all decode to the same sentence with their own slugs): The answer is the slug after Game Master: . Ours was deft-blanket-clov

```bash
cp challenges/day-20/warmups-day-20/artifact/blob.txt /tmp/blob.txt
xxd -r -p /tmp/blob.txt | head -c 16 | xxd          # feff 004e 0069 0063 ...  ->  BOM, then N i c
xxd -r -p /tmp/blob.txt | iconv -f UTF-16 -t UTF-8   # iconv reads the BOM and picks big-endian
# or: python3 -c "import sys;print(bytes.fromhex(open(sys.argv[1]).read().strip()).decode('utf-16'))" /tmp/blob.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: deft-blanket-clover-43

### analysis: Mastery

Each blob-NN.txt is the same sentence plus that set's slug, cut into 20 pieces. Piece k covers the characters from floor((k-1)·L/20) up to floor(k·L/20), where L is the full length. Piece k is then encoded with Day k's encoding. Here is set 1, decoded by the script below (the slug is variant-specific): Joined, the pieces give ... Game Master: perky-sprout-juniper-35. Across the 98 sets, slugs run from 19 to 26 characters, so L is between 106 and 113. Three things follow from that range: Records

```python
# records20.py: decode a Day 20 Warmups Mastery blob; record N is in Day N's encoding.
import base64, codecs, html, json, re, sys, urllib.parse

MORSE = {'-----': '0', '.----': '1', '..---': '2', '...--': '3', '....-': '4', '.....': '5',
         '-....': '6', '--...': '7', '---..': '8', '----.': '9', '.-': 'a', '-...': 'b',
         '-.-.': 'c', '-..': 'd', '.': 'e', '..-.': 'f'}

def rot(s, n):
    return ''.join(chr((ord(c) - (97 if c.islower() else 65) + n) % 26 + (97 if c.islower() else 65))
                   if c.isalpha() else c for c in s)

def atbash(s):
    return ''.join(chr(219 - ord(c)) if c.islower() else chr(155 - ord(c)) if c.isupper() else c for c in s)

def rot47(s):
    return ''.join(chr(33 + (ord(c) - 33 + 47) % 94) if 33 <= ord(c) <= 126 else c for c in s)

def unrail(s, rails=3):  # rail fence, offset 0
    n = len(s)
    zig = (list(range(rails)) + list(range(rails - 2, 0, -1))) * n
    order = sorted(range(n), key=lambda i: (zig[i], i))
    out = [''] * n
    for ch, i in zip(s, order):
        out[i] = ch
    return ''.join(out)

def b64(s):
    return base64.b64decode(s + '=' * (-len(s) % 4)).decode()

DAY = {
    1: b64, 2: lambda s: codecs.decode(s, 'rot13'), 3: lambda s: bytes.fromhex(s).decode(),
    4: lambda s: ''.join(chr(int(t, 2)) for t in s.split()),
    5: lambda s: ''.join(chr(int(t)) for t in s.split()),
    6: lambda s: ''.join(chr(int(t, 8)) for t in s.split()),
    7: urllib.parse.unquote, 8: html.unescape, 9: json.loads,
    10: lambda s: base64.b32decode(s).decode(), 11: b64, 12: lambda s: s[::-1],
    13: atbash, 14: lambda s: rot(s, -7), 15: rot47,
    16: lambda s: bytes.fromhex(''.join(MORSE[t] for t in s.split())).decode(),
    17: lambda s: bytes.fromhex(''.join('%x' % int(g.replace('a', '0').replace('b', '1'), 2)
                                        for g in s.split())).decode(),
    18: unrail,
    19: lambda s: bytes.fromhex(s).decode('utf-16'),   # BOM ff fe: little-endian
    20: lambda s: bytes.fromhex(s).decode('utf-16'),   # BOM fe ff: big-endian
}

for path in sys.argv[1:]:
    text = ''
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.strip():
            num, _, payload = line.partition('\t')
            text += DAY[int(num)](payload)
    print(path, text.split('Game Master: ')[1] if 'Game Master: ' in text else repr(text))
```

### analysis: Mastery (command 2)

Each blob-NN.txt is the same sentence plus that set's slug, cut into 20 pieces. Piece k covers the characters from floor((k-1)·L/20) up to floor(k·L/20), where L is the full length. Piece k is then encoded with Day k's encoding. Here is set 1, decoded by the script below (the slug is variant-specific): Joined, the pieces give ... Game Master: perky-sprout-juniper-35. Across the 98 sets, slugs run from 19 to 26 characters, so L is between 106 and 113. Three things follow from that range: Records

```bash
mkdir -p /tmp/wu20/mx && unzip -q -o challenges/day-20/warmups-day-20/mastery/artifact/warmups-day-20-mastery.zip -d /tmp/wu20/mx
python3 -I records20.py /tmp/wu20/mx/blob-*.txt      # one slug per set
```

### analysis: 8. Reproduce offline

No Game Master request is needed. Work on a copy, because tools/run.py rewrites files inside an attempt folder. tools/preflight.py --replay finds the lane's solver from the folder's path and refuses a folder that is not under day-NN// unless --solver PATH is given, so keep that shape in the copy. From the repository root: The first replays use the current checkout. It has gained Day 21 readers since ( is that tag's export), and it gives the same answers as the morning's key.json files in all thr

```bash
mkdir -p /tmp/wu20r/day-20
cp -R challenges/day-20/warmups-day-20 /tmp/wu20r/day-20/

# base and Time Trial through the command line (the day is read from "-day-20" in the path)
.venv/bin/python solvers/warmups/crib_decode.py \
  /tmp/wu20r/day-20/warmups-day-20/artifact/blob.txt \
  /tmp/wu20r/day-20/warmups-day-20/time_trial/artifact/blob.txt
#   .../artifact/blob.txt: deft-blanket-clover-43   [hex+utf16]   8 ms       (the ms vary run to run)
#   .../time_trial/artifact/blob.txt: crisp-compass-coral-68   [hex+utf16]   6 ms

# each mode against its key.json, as the gate replays it (JSON: answered, missing, unsure, equals_key, seconds)
.venv/bin/python tools/preflight.py --replay /tmp/wu20r/day-20/warmups-day-20
.venv/bin/python tools/preflight.py --replay /tmp/wu20r/day-20/warmups-day-20/time_trial
.venv/bin/python tools/preflight.py --replay /tmp/wu20r/day-20/warmups-day-20/mastery
#   base and time_trial: questions 1, answered 1, equals_key true, seconds about 0.007
#   mastery: questions 98, answered 98, missing [], unsure [], equals_key true, seconds about 0.40

# the morning's armed solver instead of the current one (the export has no challenges/ of its own,
# so point it at the repository's, where the earlier days' blobs are)
HUNTRESS_CHALLENGES="$PWD/challenges" .venv/bin/python tools/preflight.py --replay \
  /tmp/wu20r/day-20/warmups-day-20/mastery \
  --solver /solvers/warmups/crib_decode.py
#   answered 98, unsure [], equals_key true, seconds about 0.44
```

## Lessons Learned

- No dead end on the day. The look-ahead had staged hex of UTF-16BE as plain, and Layer 1 closed the lane in about 10 s without an agent.
- The time we lost was before the solver started. We were 3.0 to 4.5 s behind the first solves in every mode. The solver itself took 0.02 s on the Time Trial and 0.44 s on the Mastery.
- The Mastery's cold chain proofs (0.23 s of 0.44 s) were the one cost inside the lane. They led to warm() (row 412).
- The Mastery solve depends on files outside the delivery. It needs the saved base and Time Trial blobs of every earlier day under challenges/, and ctx['siblings'] for the slug-only rail-fence record 18.
- Check these first next time:

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-20/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
