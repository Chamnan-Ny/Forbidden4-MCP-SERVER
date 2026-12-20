# Little Things (): Day 19, Warmups lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C7B0EA976D7FBD0`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-19/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Name and prompt. "👶 Little Things". The prompt reads: *"Two bytes walk into a bar. The little one goes first."* This is the hint. A UTF-16 code unit is two bytes long, and "the little one goes first" means little-endian order: the low-order byte comes first. Base delivery. One file, blob.txt, 436 bytes (sha256 553c74cf…c465). It is a single line of lowercase hex with no trailing newline. Time Trial delivery. One file, blob.txt, 440 bytes (sha256 16bd1515…1de9), in the same form. Mastery delivery. One zip, warmups-day-19-mastery.zip, 54,118 bytes (sha256 44ebd8c4…10b5). It holds 93 members, blob-01.txt to blob-93.txt, 44,982 bytes once extracted. Every member is stored without compression and without encryption, so no password is needed. Each member has 19 numbered records, one per line, written NNpayload. The question. It is the same in every mode. The Mastery asks it once per set, under

## Concept

Name and prompt. "👶 Little Things". The prompt reads: *"Two bytes walk into a bar. The little one goes first."* This is the hint. A UTF-16 code unit is two bytes long, and "the little one goes first" means little-endian order: the low-order byte comes first. Base delivery. One file, blob.txt, 436 bytes (sha256 553c74cf…c465). It is a single line of lowercase hex with no trailing newline. Time Trial delivery. One file, blob.txt, 440 bytes (sha256 16bd1515…1de9), in the same form. Mastery delivery. One zip, warmups-day-19-mastery.zip, 54,118 bytes (sha256 44ebd8c4…10b5). It holds 93 members, blob-01.txt to blob-93.txt, 44,982 bytes once extracted. Every member is stored without compression and without encryption, so no password is needed. Each member has 19 numbered records, one per line, written NNpayload. The question. It is the same in every mode. The Mastery asks it once per set, under

## Objective

Reproduce the documented solution for Little Things (): Day 19, Warmups lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.1 Base and Time Trial: hex, then UTF-16LE
- 2.1 Base and Time Trial: hex, then UTF-16LE (command 2)
- 2.1 Base and Time Trial: hex, then UTF-16LE (command 3)
- 2.2 Mastery: 19 records, one per day's encoding

## Tools

python, file

## Phases

### analysis: 2.1 Base and Time Trial: hex, then UTF-16LE

The blob holds an even number of hex digits. Turn the hex back into bytes and look at what comes out: Two signs show what the bytes are: They begin with ff fe, the byte-order mark (BOM) that starts little-endian UTF-16 text. After that, every ASCII letter is followed by a 00 byte (4e 00 is N, 69 00 is i). That is UTF-16 with the low byte first. Decode the bytes as UTF-16. Both iconv and Python's utf-16 codec read the BOM, use it to pick the byte order, and drop it from the output: If you read th

```bash
cd ~/huntress-ctf
xxd -r -p challenges/day-19/warmups-day-19/artifact/blob.txt | xxd | head -2
# 00000000: fffe 4e00 6900 6300 6500 2000 7700 6f00  ..N.i.c.e. .w.o.
# 00000010: 7200 6b00 2000 6400 6500 6300 6f00 6400  r.k. .d.e.c.o.d.
```

**Expected:** show what the bytes are: They begin with ff fe, the byte-order mark (BOM) that starts little-endian UTF-16 text.

### analysis: 2.1 Base and Time Trial: hex, then UTF-16LE (command 2)

The blob holds an even number of hex digits. Turn the hex back into bytes and look at what comes out: Two signs show what the bytes are: They begin with ff fe, the byte-order mark (BOM) that starts little-endian UTF-16 text. After that, every ASCII letter is followed by a 00 byte (4e 00 is N, 69 00 is i). That is UTF-16 with the low byte first. Decode the bytes as UTF-16. Both iconv and Python's utf-16 codec read the BOM, use it to pick the byte order, and drop it from the output: If you read th

```bash
xxd -r -p challenges/day-19/warmups-day-19/artifact/blob.txt | iconv -f UTF-16 -t UTF-8
# Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: jaunty-raven-glade-73
```

**Expected:** show what the bytes are: They begin with ff fe, the byte-order mark (BOM) that starts little-endian UTF-16 text.

### analysis: 2.1 Base and Time Trial: hex, then UTF-16LE (command 3)

The blob holds an even number of hex digits. Turn the hex back into bytes and look at what comes out: Two signs show what the bytes are: They begin with ff fe, the byte-order mark (BOM) that starts little-endian UTF-16 text. After that, every ASCII letter is followed by a 00 byte (4e 00 is N, 69 00 is i). That is UTF-16 with the low byte first. Decode the bytes as UTF-16. Both iconv and Python's utf-16 codec read the BOM, use it to pick the byte order, and drop it from the output: If you read th

```bash
.venv/bin/python -I -c "
import sys
b = bytes.fromhex(open(sys.argv[1]).read().strip())
print('LE:', b.decode('utf-16')[:40])        # Nice work decoding this warmup! To solve
print('BE:', b[2:].decode('utf-16-be')[:12])  # 一椀挀攀 眀漀爀欀 搀攀
print(b.decode('utf-16').rsplit(' ', 1)[-1])  # jaunty-raven-glade-73
" challenges/day-19/warmups-day-19/artifact/blob.txt
```

**Expected:** show what the bytes are: They begin with ff fe, the byte-order mark (BOM) that starts little-endian UTF-16 text.

### analysis: 2.2 Mastery: 19 records, one per day's encoding

The Mastery is not a hex/UTF-16 blob. It is the lane's cumulative Mastery. In each blob-NN.txt: Record k is written in Day k's encoding. The records hold consecutive slices of the full sentence plus slug, so the 19 decoded slices joined in order give the whole line. Here is our set 1 (blob-01.txt, variant-specific). The encodings are the ones the solver learns from each earlier day's saved base blob (section 3), and the slices are what each record decodes to: Joined, the slices read Nice work de

```python
import base64, codecs, html, json, sys, urllib.parse

MORSE = dict(zip('----- .---- ..--- ...-- ....- ..... -.... --... ---.. ----. .- -... -.-. -.. . ..-.'.split(),
                 '0123456789abcdef'))
def shift(s, k):            # Caesar over letters only
    return ''.join(chr((ord(c) - b + k) % 26 + b) if c.isalpha() else c
                   for c in s for b in [65 if c.isupper() else 97])
def atbash(s):
    return ''.join(chr(155 - ord(c)) if c.isupper() else chr(219 - ord(c)) if c.islower() else c for c in s)
def rot47(s):
    return ''.join(chr(33 + (ord(c) - 33 + 47) % 94) if 33 <= ord(c) <= 126 else c for c in s)
def rail3(s):               # undo a 3-rail fence: rail 0 holds 0,4,8..; rail 1 holds 1,3,5..; rail 2 holds 2,6..
    order = sorted(range(len(s)), key=lambda i: ([0, 1, 2, 1][i % 4], i))
    out = [''] * len(s)
    for ch, pos in zip(s, order):
        out[pos] = ch
    return ''.join(out)

DECODE = {   # record number = the day whose encoding it uses
    1: lambda p: base64.b64decode(p).decode(),
    2: lambda p: codecs.decode(p, 'rot13'),
    3: lambda p: bytes.fromhex(p).decode(),
    4: lambda p: bytes(int(x, 2) for x in p.split()).decode(),
    5: lambda p: bytes(int(x) for x in p.split()).decode(),
    6: lambda p: bytes(int(x, 8) for x in p.split()).decode(),
    7: urllib.parse.unquote,
    8: html.unescape,
    9: json.loads,
    10: lambda p: base64.b32decode(p).decode(),
    11: lambda p: base64.b64decode(p + '=' * (-len(p) % 4)).decode(),
    12: lambda p: p[::-1],
    13: atbash,
    14: lambda p: shift(p, -7),
    15: rot47,
    16: lambda p: bytes.fromhex(''.join(MORSE[t] for t in p.split())).decode(),
    17: lambda p: bytes.fromhex(''.join('%x' % int(t.translate(str.maketrans('ab', '01')), 2)
                                        for t in p.split())).decode(),
    18: rail3,
    19: lambda p: bytes.fromhex(p).decode('utf-16'),
}

for path in sys.argv[1:]:
    recs = [line.split('\t', 1) for line in open(path, encoding='utf-8').read().splitlines() if line]
    text = ''.join(DECODE[int(n)](p) for n, p in recs)
    print(path.rsplit('/', 1)[-1], text.rsplit(' ', 1)[-1])
```

### analysis: 2.2 Mastery: 19 records, one per day's encoding (command 2)

The Mastery is not a hex/UTF-16 blob. It is the lane's cumulative Mastery. In each blob-NN.txt: Record k is written in Day k's encoding. The records hold consecutive slices of the full sentence plus slug, so the 19 decoded slices joined in order give the whole line. Here is our set 1 (blob-01.txt, variant-specific). The encodings are the ones the solver learns from each earlier day's saved base blob (section 3), and the slices are what each record decodes to: Joined, the slices read Nice work de

```bash
mkdir -p /tmp/wu19-zip
unzip -q challenges/day-19/warmups-day-19/mastery/artifact/warmups-day-19-mastery.zip -d /tmp/wu19-zip
.venv/bin/python -I /tmp/hand19.py /tmp/wu19-zip/blob-*.txt | head -2
# blob-01.txt plucky-canoe-maple-17
# blob-02.txt daring-anchor-quartz-55
```

### analysis: Base and Time Trial (one payload)

These go through solve_blob → _solve_once → _crib, a crib-anchored search over chains of up to six "strict" decoders (exact codecs, DEPTH = 6), plus one "loose" step (a rotation, atbash, rot47, a reversal or a single-byte xor). The winning chain is hex → utf16. Both decoders are in layered_decode.STRICT and have been there since the Day 4 commit (a51fec1): d_hex strips 0x, \x and separators, then calls bytes.fromhex. d_utf16 fires when the bytes start with an FF FE or FE FF BOM, or when they are

```bash
.venv/bin/python -I solvers/warmups/crib_decode.py \
  challenges/day-19/warmups-day-19/artifact/blob.txt \
  challenges/day-19/warmups-day-19/time_trial/artifact/blob.txt
# challenges/day-19/warmups-day-19/artifact/blob.txt: jaunty-raven-glade-73   [hex+utf16]   7 ms
#     'Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: jaunty-raven-glade-73'
# challenges/day-19/warmups-day-19/time_trial/artifact/blob.txt: calm-chimney-nugget-38   [hex+utf16]   5 ms
#     'Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: calm-chimney-nugget-38'
```

### analysis: 4.2 Sets and deliveries

The Mastery had one delivery, the zip, with 93 sets. Set N asks setN.message about member blob-NN.txt. All 93 slugs are different. The Mastery gate had projected the solve from the shape of Day 18's Mastery: The real delivery had 93 sets, not 88. That difference did not matter here.

**Expected:** projected Mastery solve 1.23 s (0.01 s for one set today x 88 set(s), the shape of day-18/warmups-day-18/mastery)
within the runner's budget 15.00 s

### analysis: 7. Reproduce offline

All of this reads the saved attempts and makes no Game Master request. tools/run.py --offline writes files (answers.dry-run.json) inside the folder it replays, so copy the attempts to a scratch directory first and never point it at challenges/ itself. To check without the solver, run the xxd … | iconv -f UTF-16 line in section 2.1 for the base and Time Trial, and the hand19.py script in section 2.2 for the Mastery. Both were checked against every saved key.json.

```bash
cd ~/huntress-ctf
SC=/tmp/wu19-replay
rm -rf "$SC"; mkdir -p "$SC"
cp -R challenges/day-19/warmups-day-19 "$SC/base"      # base, with time_trial/ and mastery/ inside

# Base and Time Trial
.venv/bin/python -I tools/run.py warmups-day-19 solvers/warmups/crib_decode.py --offline "$SC/base"
#   message = jaunty-raven-glade-73      (variant-specific)
#   RUN result=offline remaining=- unsure=0 missing=0 infra=false
.venv/bin/python -I tools/run.py warmups-day-19/time_trial solvers/warmups/crib_decode.py --offline "$SC/base/time_trial"
#   message = calm-chimney-nugget-38     (variant-specific)
#   RUN result=offline remaining=- unsure=0 missing=0 infra=false

# Mastery: 93 sets, then compare with the saved key
.venv/bin/python -I tools/run.py warmups-day-19/mastery solvers/warmups/crib_decode.py --offline "$SC/base/mastery" --quiet
#   mode=mastery ... questions=93 answered=93 format_problems=0
#   timing: ... solve=0.42s ...           (about 0.4 s; it varies a little from run to run)
.venv/bin/python -I - "$SC/base/mastery" <<'EOF'
import json, sys
d = sys.argv[1]
key = json.load(open(d + '/key.json'))['answers']
got = json.load(open(d + '/answers.dry-run.json'))
print(len(key), 'ids, mismatches:', [k for k in key if key[k] != got.get(k)])
EOF
#   93 ids, mismatches: []
```

## Lessons Learned

- The day itself had no dead ends. The lane closed 11.2 seconds after the release (the Mastery's
- The look-ahead aimed elsewhere, and that was fine. docs/retro/day-19/predictions-warmups.md weighted
- The prompt names the encoding. "Two bytes … the little one goes first" means UTF-16, little-endian. When you
- A Mastery blob is not a hex blob. Don't feed a Mastery member to a single-payload decoder. Split it into
- Use the right tool to replay the solver. A lone Mastery blob on the command line gives None, because there
- The gate's estimate came from the day before. It projected 88 sets (Day 18's count) where the delivery had 93.
- The next day was a near repeat. Day 20 ("Big Entrance", prompt "Same bar. This time the big one goes

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-19/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
