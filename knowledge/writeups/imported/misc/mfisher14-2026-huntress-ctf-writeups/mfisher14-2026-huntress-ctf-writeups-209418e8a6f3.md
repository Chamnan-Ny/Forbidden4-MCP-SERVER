# Warmups - Day 21 - "Under Pressure" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCBE04ED1CB7C5C7`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-21/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Name: "👶 Under Pressure" Prompt: "A familiar wrapper. Something compressed inside." Delivery (base): one file, blob.txt, 152 bytes, sha256 f15c6544…59f0. It is one line of base64 (one = of padding, no newline) and it starts with H4sI. Delivery (Time Trial): one file, blob.txt, 156 bytes, sha256 0b2613d3…706a. It has the same shape, with == padding. Delivery (Mastery): one zip, warmups-day-21-mastery.zip, 62,995 bytes, sha256 bd35f4a1…30bf. It holds 103 members, blob-01.txt … blob-103.txt (502 to 525 bytes each, 52,871 bytes in all). Every member is stored and not encrypted (unzip -Z -v reports "none (stored)" and "not encrypted" for all 103), so plain unzip opens it with no password. Each member is a 21-record file (section 5). Question: the same one in every mode. The Mastery asks it once per set, set1.message … set103.message, and each set names its own blob-NN.txt: Decode the assigned

## Concept

Name: "👶 Under Pressure" Prompt: "A familiar wrapper. Something compressed inside." Delivery (base): one file, blob.txt, 152 bytes, sha256 f15c6544…59f0. It is one line of base64 (one = of padding, no newline) and it starts with H4sI. Delivery (Time Trial): one file, blob.txt, 156 bytes, sha256 0b2613d3…706a. It has the same shape, with == padding. Delivery (Mastery): one zip, warmups-day-21-mastery.zip, 62,995 bytes, sha256 bd35f4a1…30bf. It holds 103 members, blob-01.txt … blob-103.txt (502 to 525 bytes each, 52,871 bytes in all). Every member is stored and not encrypted (unzip -Z -v reports "none (stored)" and "not encrypted" for all 103), so plain unzip opens it with no password. Each member is a 21-record file (section 5). Question: the same one in every mode. The Mastery asks it once per set, set1.message … set103.message, and each set names its own blob-NN.txt: Decode the assigned

## Objective

Reproduce the documented solution for Warmups - Day 21 - "Under Pressure" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.1 Recognise the two layers
- 3.1 Recognise the two layers (command 2)
- 3.2 Decompress and read the slug off the last line
- 3.2 Decompress and read the slug off the last line (command 2)

## Tools

python, strings, file

## Phases

### analysis: 3.1 Recognise the two layers

The base blob: The alphabet (A-Z a-z 0-9 + / with = padding) says base64. The opening H4sI says what is inside it: H4sI is how base64 writes the bytes 1f 8b 08, the gzip magic number followed by method 8 (deflate). The same trick identifies the other common compressors: zlib's usual 78 9c comes out as eJ, bzip2's BZh as Qlpo and xz's fd 37 7a 58 as /Td6 (checked with Python's own compressors). Decode and look: (On Linux, use base64 -d FILE. On macOS, base64 -d -i FILE.) The 10-byte gzip header h

Documented artifact:
H4sIAAAAAAACAyXJMQ7CQAwEwK8sPSfR0PABKqj4gHFWyQkcR7bD8XwKpp17V2J4vDBRferrjFp6YkjYvh3wcKS/Pzwi96f1+i+/ogVZczBQjlqIqxhxkyzGBZSZ0dRtk8xmntK1nU8/iFIChW4AAAA=

### analysis: 3.1 Recognise the two layers (command 2)

The base blob: The alphabet (A-Z a-z 0-9 + / with = padding) says base64. The opening H4sI says what is inside it: H4sI is how base64 writes the bytes 1f 8b 08, the gzip magic number followed by method 8 (deflate). The same trick identifies the other common compressors: zlib's usual 78 9c comes out as eJ, bzip2's BZh as Qlpo and xz's fd 37 7a 58 as /Td6 (checked with Python's own compressors). Decode and look: (On Linux, use base64 -d FILE. On macOS, base64 -d -i FILE.) The 10-byte gzip header h

```bash
base64 -d -i challenges/day-21/warmups-day-21/artifact/blob.txt | xxd | head -2
# 00000000: 1f8b 0800 0000 0000 0203 25c9 310e c240  ..........%.1..@
# 00000010: 0c04 c0af 2c3d 27d1 d0f0 012a a8f8 8071  ....,='....*...q
base64 -d -i challenges/day-21/warmups-day-21/artifact/blob.txt | file -
# /dev/stdin: gzip compressed data, max compression, from Unix
```

### analysis: 3.2 Decompress and read the slug off the last line

The same with only the Python standard library, for both single blobs: The text is the lane's fixed 87-character crib sentence followed by the slug, with no trailing newline. The question asks for the slug only: eager-compass-mosaic-50 for the base and silly-crater-boulder-37 for the Time Trial (both variant-specific).

```bash
base64 -d -i challenges/day-21/warmups-day-21/artifact/blob.txt | gunzip; echo
# Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: eager-compass-mosaic-50
```

### analysis: 3.2 Decompress and read the slug off the last line (command 2)

The same with only the Python standard library, for both single blobs: The text is the lane's fixed 87-character crib sentence followed by the slug, with no trailing newline. The question asks for the slug only: eager-compass-mosaic-50 for the base and silly-crater-boulder-37 for the Time Trial (both variant-specific).

```bash
.venv/bin/python -I -c "
import base64, gzip
for p in ['challenges/day-21/warmups-day-21/artifact/blob.txt',
          'challenges/day-21/warmups-day-21/time_trial/artifact/blob.txt']:
    print(gzip.decompress(base64.b64decode(open(p, 'rb').read())).decode().split(': ')[-1])
"
# eager-compass-mosaic-50
# silly-crater-boulder-37
```

### exploitation: 4. How the solver does it

The lane solver is solvers/warmups/crib_decode.py. Its command-line mode only reads blobs. For each one it prints the slug, the chain and the time, and then the decoded sentence: Inside, step by step: solve_blob runs a layered search over the blob that is anchored on the crib. It tries the strict decoders of solvers/warmups/layered_decode.py (STRICT) and the solver's own packs. It keeps a chain only when the result reproduces the crib sentence (CRIB = "Nice work decoding this warmup! To solve, s

```bash
.venv/bin/python -I solvers/warmups/crib_decode.py \
  challenges/day-21/warmups-day-21/artifact/blob.txt \
  challenges/day-21/warmups-day-21/time_trial/artifact/blob.txt
# challenges/day-21/warmups-day-21/artifact/blob.txt: eager-compass-mosaic-50   [b64+compress]   7 ms
#     'Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: eager-compass-mosaic-50'
# challenges/day-21/warmups-day-21/time_trial/artifact/blob.txt: silly-crater-boulder-37   [b64+compress]   4 ms
#     'Nice work decoding this warmup! ... Game Master: silly-crater-boulder-37'
```

**Expected:** output over MAX_BLOB (1 MiB) is dropped.

### analysis: 5.2 The Mastery is cumulative: one record per day's encoding

As in the lane's earlier Masteries, the Mastery blob is not one payload of the day's encoding. Each blob-NN.txt holds records 01 … 21, one per line, written as NNpayload. All 103 blobs are numbered 1 to 21 with no gaps. Record k is written in Day k's encoding. The full message (sentence plus slug, length L, 105 to 112 characters across our 103 sets) is cut into 21 slices at floor(k·L/21), and slice k is encoded with Day k's encoding. That cut rule reproduced the slices of all 103 sets exactly. B

```python
# by_hand.py: decode one Day 21 Warmups Mastery blob; record k is in Day k's encoding.
import base64, codecs, gzip, html, json, sys, urllib.parse

MORSE = {'-----': '0', '.----': '1', '..---': '2', '...--': '3', '....-': '4', '.....': '5',
         '-....': '6', '--...': '7', '---..': '8', '----.': '9', '.-': 'a', '-...': 'b',
         '-.-.': 'c', '-..': 'd', '.': 'e', '..-.': 'f'}

def b64(s): return base64.b64decode(s + '=' * (-len(s) % 4))
def atbash(s): return ''.join(chr(219 - ord(c)) if c.islower() else chr(155 - ord(c)) if c.isupper() else c for c in s)
def shift(s, n): return ''.join(chr((ord(c) - 97 + n) % 26 + 97) if c.islower() else chr((ord(c) - 65 + n) % 26 + 65) if c.isupper() else c for c in s)
def rot47(s): return ''.join(chr(33 + (ord(c) - 33 + 47) % 94) if 33 ', repr(s))
print(''.join(slices).rsplit(': ', 1)[1])
```

### analysis: 8. Reproduce offline

None of these commands makes a Game Master request. Every command that runs a lane tool works on a copy, because run.py --offline writes files (for example answers.dry-run.json) into the folder it replays. Base and Time Trial with the solver. The command-line mode only reads the blobs: By hand, without the solver: The Time Trial through the runner, on a copy: The Mastery by hand. The zip is not encrypted. Create /tmp/wu21-scripts and save the script from 5.2 there as by_hand.py, outside both the

```bash
cd ~/huntress-ctf
.venv/bin/python -I solvers/warmups/crib_decode.py \
  challenges/day-21/warmups-day-21/artifact/blob.txt \
  challenges/day-21/warmups-day-21/time_trial/artifact/blob.txt
# ...: eager-compass-mosaic-50   [b64+compress]   7 ms
# ...: silly-crater-boulder-37   [b64+compress]   4 ms
```

### analysis: 8. Reproduce offline (command 2)

None of these commands makes a Game Master request. Every command that runs a lane tool works on a copy, because run.py --offline writes files (for example answers.dry-run.json) into the folder it replays. Base and Time Trial with the solver. The command-line mode only reads the blobs: By hand, without the solver: The Time Trial through the runner, on a copy: The Mastery by hand. The zip is not encrypted. Create /tmp/wu21-scripts and save the script from 5.2 there as by_hand.py, outside both the

```bash
base64 -d -i challenges/day-21/warmups-day-21/artifact/blob.txt | xxd | head -1   # 1f8b 0800 ...
base64 -d -i challenges/day-21/warmups-day-21/artifact/blob.txt | gunzip; echo     # ... Game Master: eager-compass-mosaic-50
```

### analysis: 8. Reproduce offline (command 3)

None of these commands makes a Game Master request. Every command that runs a lane tool works on a copy, because run.py --offline writes files (for example answers.dry-run.json) into the folder it replays. Base and Time Trial with the solver. The command-line mode only reads the blobs: By hand, without the solver: The Time Trial through the runner, on a copy: The Mastery by hand. The zip is not encrypted. Create /tmp/wu21-scripts and save the script from 5.2 there as by_hand.py, outside both the

```bash
SC=/tmp/wu21
rm -rf "$SC"; mkdir -p "$SC"
cp -R challenges/day-21/warmups-day-21/time_trial "$SC/time_trial"
.venv/bin/python -I tools/run.py warmups-day-21/time_trial \
  solvers/warmups/crib_decode.py --offline "$SC/time_trial"
# ->   message = silly-crater-boulder-37
#    mode=time_trial attempt=dd37b936-... deliveries=1 questions=1 answered=1 format_problems=0
#    timing: ... solve=0.01s ...
#    RUN result=offline remaining=- unsure=0 missing=0 infra=false
cat "$SC/time_trial/answers.dry-run.json"   # {"message": "silly-crater-boulder-37"}
```

## Lessons Learned

- There were no dead ends. The lane's last CORRECT was stamped +9.8 s after the release, with no probe, no
- The fix packet was noise. At 09:00:03.226, before the bank, the adaptability build wrote fixpacket.md and
- Where the lane's 9.8 s went.
- Against the board. The first bloods were 09:00:01, 09:00:03 and 09:00:06 (day-21/first-bloods.md),
- The listing: 1.91 s. The prestart had the base attempt saved at +1.25 s, but every list poll waited until
- The first-clock barrier: 1.80 s. The Time Trial gate passed at +4.40 s, but the clock waited for the
- The submit round trips: 1.01 s for the base, 0.80 s for the Time Trial and 1.57 s for the 103-answer
- The row 413 probe. It sent its Mastery start 0.302 s after the Time Trial's submit left and was refused

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-21/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
