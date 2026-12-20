# Warmups — Day 25: " You Have a Point" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-86ACDD7A68CBCC64`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-25/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Every Warmups challenge is the same shape: one question, id message, "Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit?" The answer format is a pattern: *three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only* (normalization trim). Every decoded blob ends in the same crib sentence: so the slug is always word-word-word-NN and is what you submit. Base and Time Trial deliver one text file, blob.txt. Day 25's own encoding is a space-separated U+XXXX code-point list — each token is a Unicode scalar in hex, and each decodes to one character. Our base blob (762 bytes, challenges/day-25/warmups-day-25/artifact/blob.txt) begins U+004E U+0069 U+0063 U+0065 U+0020 ... = N i c e (space) .... The whole thing is the crib sentence; its tail is the slug. Base slug brave-beacon-w

## Concept

Every Warmups challenge is the same shape: one question, id message, "Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit?" The answer format is a pattern: *three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only* (normalization trim). Every decoded blob ends in the same crib sentence: so the slug is always word-word-word-NN and is what you submit. Base and Time Trial deliver one text file, blob.txt. Day 25's own encoding is a space-separated U+XXXX code-point list — each token is a Unicode scalar in hex, and each decodes to one character. Our base blob (762 bytes, challenges/day-25/warmups-day-25/artifact/blob.txt) begins U+004E U+0069 U+0063 U+0065 U+0020 ... = N i c e (space) .... The whole thing is the crib sentence; its tail is the slug. Base slug brave-beacon-w

## Objective

Reproduce the documented solution for Warmups — Day 25: " You Have a Point" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The task
- Base and Time Trial — a code-point list
- Mastery — one numbered record per day, cumulative
- Mastery — one numbered record per day, cumulative (command 2)

## Tools

python, file

## Phases

### analysis: 2. The task

Every Warmups challenge is the same shape: one question, id message, "Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit?" The answer format is a pattern: *three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only* (normalization trim). Every decoded blob ends in the same crib sentence: so the slug is always word-word-word-NN and is what you submit. Base and Time Trial delive

Documented artifact:
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master:

### analysis: Base and Time Trial — a code-point list

Each token is U+ followed by a hex scalar. Decode token → chr(int(hex, 16)), join, read the sentence, take what follows Master: : The Time Trial blob.txt is the same form with a different sentence tail (...Master: brisk-coral-badger-92).

```bash
cd challenges/day-25/warmups-day-25
python3 - <<'PY'
toks = open('artifact/blob.txt').read().split()
s = ''.join(chr(int(t[2:], 16)) for t in toks)
print(s)
print('slug =', s.split('Master: ')[1].strip())
PY
# Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: brave-beacon-wizard-34
# slug = brave-beacon-wizard-34
```

### analysis: Mastery — one numbered record per day, cumulative

Open the archive and look at one blob (infected is the standard event password): Each line is NN, and the records run 01 … 25 — one record for each day of the event so far, each written in that day's own Warmups encoding, and the 25 decoded fragments concatenate to exactly the crib sentence plus the slug. For our blob-01.txt the records decode like this (the day each record belongs to, the encoding, and the fragment it yields — *fragments are variant-specific*): Concatenated: Nice work decoding

```bash
cd challenges/day-25/warmups-day-25/mastery
mkdir -p /tmp/d25mx
python3 - <<'PY'
import pyzipper
with pyzipper.AESZipFile('artifact/warmups-day-25-mastery.zip') as z:
    z.extractall('/tmp/d25mx', pwd=b'infected')
PY
sed -n '1,25p' /tmp/d25mx/blob-01.txt
```

### analysis: Mastery — one numbered record per day, cumulative (command 2)

Open the archive and look at one blob (infected is the standard event password): Each line is NN, and the records run 01 … 25 — one record for each day of the event so far, each written in that day's own Warmups encoding, and the 25 decoded fragments concatenate to exactly the crib sentence plus the slug. For our blob-01.txt the records decode like this (the day each record belongs to, the encoding, and the fragment it yields — *fragments are variant-specific*): Concatenated: Nice work decoding

```bash
python3 - <<'PY'
import base64, codecs, gzip, zlib, html, urllib.parse
def atbash(s): return ''.join(chr(ord('z')-(ord(c)-ord('a'))) if 'a'<=c<='z' else c for c in s)
def caesar(s,k): return ''.join(chr((ord(c)-97+k)%26+97) if 'a'<=c<='z' else c for c in s)
def rot47(s): return ''.join(chr(33+(ord(c)-33+47)%94) if 33<=ord(c)<=126 else c for c in s)
MOR={'.----':'1','..---':'2','...--':'3','....-':'4','.....':'5','-....':'6','--...':'7','---..':'8','----.':'9','-----':'0','..-.':'F'}
def morse(s): return bytes.fromhex(''.join(MOR[t] for t in s.split())).decode()
def baconhex(s): return bytes.fromhex(''.join('%x'%int(g.replace('a','0').replace('b','1'),2) for g in s.split())).decode()
def rail(ct,r=3):
    pat=[];row=0;d=1
    for _ in ct:
        pat.append(row); d=1 if row==0 else -1 if row==r-1 else d; row+=d
    out=[None]*len(ct);i=0
    for rr in range(r):
        for j,p in enumerate(pat):
            if p==rr: out[j]=ct[i];i+=1
    return ''.join(out)
DEC={1:lambda s:base64.b64decode(s).decode(),2:lambda s:codecs.decode(s,'rot_13'),
3:lambda s:bytes.fromhex(s).decode(),4:lambda s:''.join(chr(int(b,2))for b in s.split()),
5:lambda s:''.join(chr(int(b))for b in s.split()),6:lambda s:''.join(chr(int(b,8))for b in s.split()),
7:urllib.parse.unquote,8:html.unescape,9:lambda s:codecs.decode(s.strip('"'),'unicode_escape'),
10:lambda s:base64.b32decode(s+'='*((8-len(s)%8)%8)).decode(),
11:lambda s:base64.b64decode(s+'='*((4-len(s)%4)%4)).decode(),12:lambda s:s[::-1],13:atbash,
14:lambda s:caesar(s,19),15:rot47,16:morse,17:baconhex,18:lambda s:rail(s,3),
19:lambda s:bytes.fromhex(s)[2:].decode('utf-16-le'),20:lambda s:bytes.fromhex(s)[2:].decode('utf-16-be'),
21:lambda s:gzip.decompress(base64.b64decode(s)).decode(),22:lambda s:zlib.decompress(base64.b64decode(s)).decode(),
23:lambda s:base64.a85decode(s,adobe=True).decode(),
24:lambda s:''.join(c*int(n) for n,c in (p.split(':') for p in s.split(',') if p)),
25:lambda s:''.join(chr(int(t[2:],16))for t in s.split())}
acc=''
for ln in open('/tmp/d25mx/blob-01.txt').read().splitlines():
    n,_,p=ln.partition('\t'); acc+=DEC[int(n)](p)
print(acc); print('slug =', acc.split('Master: ')[1])
PY
# ... Master: clever-lantern-tiger-13
```

### exploitation: 4. How the solver does it

The shipped solver is solvers/warmups/crib_decode.py (with helpers layered_decode.py, formats_more.py/formats_tables.py, esolang*.py, byte_order.py, lossy_codes.py, lossy_ciphers.py, subst_fill.py, transposition.py — all loaded by name). The design is crib-anchored: the module holds the fixed sentence (crib_decode.py:279) and a reading of a payload is accepted only when it reproduces that sentence; the slug is whatever trails it. Anchoring on known plaintext is what lets the solver try a large l

```python
CRIB = "Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: "
```

**Expected:** returns None, never a wrong slug.

### analysis: 8. Reproduce offline

Work on copies — tools/run.py rewrites files inside an attempt folder even with --offline, so never point it at the saved attempt. tools/preflight.py --replay makes no Game Master request and is the safe replay path; still copy first to keep the originals pristine. The §3 by-hand script, run against /tmp/d25mx/blob-01.txt, reconstructs the full sentence and prints slug = clever-lantern-tiger-13, matching challenges/day-25/warmups-day-25/mastery/key.json.

```bash
cd ~/huntress-ctf
PY=.venv/bin/python

# 1) Base: decode the code-point blob by hand
$PY -c "s=''.join(chr(int(t[2:],16)) for t in open('challenges/day-25/warmups-day-25/artifact/blob.txt').read().split()); print(s)"
#   -> ... Master: brave-beacon-wizard-34

# 2) Replay the base with the shipped solver on a copy
rm -rf /tmp/d25w && mkdir -p /tmp/d25w
cp -R challenges/day-25/warmups-day-25 /tmp/d25w/base
rm -rf /tmp/d25w/base/time_trial /tmp/d25w/base/mastery
$PY tools/preflight.py --replay /tmp/d25w/base --solver solvers/warmups/crib_decode.py
#   -> equals_key: true, answered 1/1, seconds ~0.009

# 3) Replay the Time Trial on a copy
cp -R challenges/day-25/warmups-day-25/time_trial /tmp/d25w/time_trial
$PY tools/preflight.py --replay /tmp/d25w/time_trial --solver solvers/warmups/crib_decode.py
#   -> equals_key: true  (slug brisk-coral-badger-92)

# 4) Replay the 123-set Mastery on a copy
cp -R challenges/day-25/warmups-day-25/mastery /tmp/d25w/mastery
$PY tools/preflight.py --replay /tmp/d25w/mastery --solver solvers/warmups/crib_decode.py
#   -> questions 123, answered 123, missing 0, unsure 0, equals_key true, seconds ~0.37

# 5) Inspect a Mastery blob's 25 records (AES zip, password 'infected')
mkdir -p /tmp/d25mx
$PY -c "import pyzipper;\
z=pyzipper.AESZipFile('challenges/day-25/warmups-day-25/mastery/artifact/warmups-day-25-mastery.zip');\
z.extractall('/tmp/d25mx', pwd=b'infected')"
sed -n '1,25p' /tmp/d25mx/blob-01.txt
```

## Lessons Learned

- The Mastery, not the base, is the whole difficulty. The base and Time Trial were a one-liner;
- Check the record count against the day number first. On a cumulative Warmups Mastery, record
- Regular vs timed. The two timed modes came back regular (run_for_time: false) and the base was

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-25/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
