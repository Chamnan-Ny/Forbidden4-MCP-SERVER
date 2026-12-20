# Day 27 — Warmups — "Monkey Business" ()

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3CA11169D97DF5F`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-27/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt. *"Ook. Ook? Ook! Someone seems chatty."* Delivery. Base and Time Trial: one text file, blob.txt. The base copy is 33,929 bytes (sha256 5b3672…fedef) and the Time Trial copy is 34,759 bytes (sha256 05e3a3…fe908). Each is a single line with no newline, made only of the words Ook. and Ook! separated by spaces. Mastery: one zip, warmups-day-27-mastery.zip (356,927 bytes, sha256 70c3b1…154d3). It holds blob-01.txt to blob-133.txt. The members are stored with no compression and no encryption, so unzip opens it without a password. Question. It is the same in every mode, with one question per set. The id is message on the base and Time Trial, and set1.message … set133.message on the Mastery. Each Mastery question's artifact field names its member (set7.message → blob-07.txt). Text: *"Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruc

## Concept

Prompt. *"Ook. Ook? Ook! Someone seems chatty."* Delivery. Base and Time Trial: one text file, blob.txt. The base copy is 33,929 bytes (sha256 5b3672…fedef) and the Time Trial copy is 34,759 bytes (sha256 05e3a3…fe908). Each is a single line with no newline, made only of the words Ook. and Ook! separated by spaces. Mastery: one zip, warmups-day-27-mastery.zip (356,927 bytes, sha256 70c3b1…154d3). It holds blob-01.txt to blob-133.txt. The members are stored with no compression and no encryption, so unzip opens it without a password. Question. It is the same in every mode, with one question per set. The id is message on the base and Time Trial, and set1.message … set133.message on the Mastery. Each Mastery question's artifact field names its member (set7.message → blob-07.txt). Text: *"Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruc

## Objective

Reproduce the documented solution for Day 27 — Warmups — "Monkey Business" () and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2a. Base and Time Trial: one Ook! program
- 2a. Base and Time Trial: one Ook! program (command 2)
- 2a. Base and Time Trial: one Ook! program (command 3)
- 2b. Mastery: a cumulative blob of 27 records

## Tools

python, file

## Phases

### analysis: 2a. Base and Time Trial: one Ook! program

Look at the blob (all commands in this section run from the repository root): Ook! is read two words at a time, and each pair stands for one Brainfuck instruction: Counting the pairs in our base blob shows that only three of the eight occur: So the program is the single-cell Brainfuck of Day 26 (+, - and . only) spelled in Ook!. There is no tape movement and no loop, and Ook? never appears in this blob, in the Time Trial blob or in any Mastery member. The Ook? in the prompt is flavour. The 108 p

```bash
python3 -I -c "
import re,collections,sys
w=re.findall(r'Ook[.?!]',open(sys.argv[1]).read())
print(len(w), collections.Counter(w[i]+' '+w[i+1] for i in range(0,len(w),2)))" \
  challenges/day-27/warmups-day-27/artifact/blob.txt
6786 Counter({'Ook. Ook.': 1667, 'Ook! Ook!': 1618, 'Ook! Ook.': 108})
```

**Expected:** $ head -c 200 challenges/day-27/warmups-day-27/artifact/blob.txt | fold -w 80
Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook.
...

### analysis: 2a. Base and Time Trial: one Ook! program (command 2)

Look at the blob (all commands in this section run from the repository root): Ook! is read two words at a time, and each pair stands for one Brainfuck instruction: Counting the pairs in our base blob shows that only three of the eight occur: So the program is the single-cell Brainfuck of Day 26 (+, - and . only) spelled in Ook!. There is no tape movement and no loop, and Ook? never appears in this blob, in the Time Trial blob or in any Mastery member. The Ook? in the prompt is flavour. The 108 p

```python
# ook.py: translate Ook! to Brainfuck and run it
import re, sys
MAP = {('.', '?'): '>', ('?', '.'): '': p += 1
    elif c == '<': p -= 1
    elif c == '+': tape[p] = (tape[p] + 1) & 255
    elif c == '-': tape[p] = (tape[p] - 1) & 255
    elif c == '.': out.append(chr(tape[p]))
    elif c == '[' and tape[p] == 0: i = jump[i]
    elif c == ']' and tape[p] != 0: i = jump[i]
    i += 1
print(''.join(out))
```

**Expected:** $ head -c 200 challenges/day-27/warmups-day-27/artifact/blob.txt | fold -w 80
Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook.
...

### analysis: 2a. Base and Time Trial: one Ook! program (command 3)

Look at the blob (all commands in this section run from the repository root): Ook! is read two words at a time, and each pair stands for one Brainfuck instruction: Counting the pairs in our base blob shows that only three of the eight occur: So the program is the single-cell Brainfuck of Day 26 (+, - and . only) spelled in Ook!. There is no tape movement and no loop, and Ook? never appears in this blob, in the Time Trial blob or in any Mastery member. The Ook? in the prompt is flavour. The 108 p

```bash
python3 -I /path/to/scratch/ook.py challenges/day-27/warmups-day-27/artifact/blob.txt
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: hearty-castle-fern-71
python3 -I /path/to/scratch/ook.py challenges/day-27/warmups-day-27/time_trial/artifact/blob.txt
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: spiffy-river-clover-65
```

**Expected:** $ head -c 200 challenges/day-27/warmups-day-27/artifact/blob.txt | fold -w 80
Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook.
...

### analysis: 2b. Mastery: a cumulative blob of 27 records

Extract the zip to a scratch directory first (the unzip lines of section 7). Each blob-NN.txt has 27 lines of (no newline after the last): Record *k* is written in Day k's encoding, and the 27 decoded pieces join into one crib sentence. The sentence (length L, 109 for set 1) is cut at floor(k·L/27) for k = 0 … 27, so record k holds the characters from floor((k-1)·L/27) up to floor(k·L/27), encoded in Day k's scheme. For set 1 (the step names are the solver's own chain from solve_blob, section 3;

Documented artifact:
$ cut -c1-60 /tmp/d27mast/blob-01.txt
01	TmljZQ==
02	 jbe
03	6b206465
...
26	+++++++++++++++++++++++++++++++++++++++++++++++++++++++++
27	Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Ook. Oo

### analysis: 2b. Mastery: a cumulative blob of 27 records (command 2)

Extract the zip to a scratch directory first (the unzip lines of section 7). Each blob-NN.txt has 27 lines of (no newline after the last): Record *k* is written in Day k's encoding, and the 27 decoded pieces join into one crib sentence. The sentence (length L, 109 for set 1) is cut at floor(k·L/27) for k = 0 … 27, so record k holds the characters from floor((k-1)·L/27) up to floor(k·L/27), encoded in Day k's scheme. For set 1 (the step names are the solver's own chain from solve_blob, section 3;

```bash
awk -F'\t' '$1=="27"{print $2}' /tmp/d27mast/blob-01.txt > r27.txt && python3 -I ook.py r27.txt
er-16
awk -F'\t' '$1=="26"{print $2}' /tmp/d27mast/blob-01.txt | python3 -I -c "
import sys; c=0; o=''
for ch in sys.stdin.read():
    if ch=='+': c=(c+1)%256
    elif ch=='-': c=(c-1)%256
    elif ch=='.': o+=chr(c)
print(repr(o))"
'clov'
```

### exploitation: 3. How the solver does it

Entry point. solvers/warmups/crib_decode.py, the shipped Warmups solver. It has solve_set(questions, files, ctx) for the runners and solve_blob(data, day=…) for a single blob. It tries strict decoders (packs such as PACK9) in chains and keeps a chain only when its output reproduces the known crib sentence. The Ook! reader is not new. crib_decode.d_bf(b) has been in PACK9 since the Day 9 build (commit , rows 109 and 110). It works like this: When the text contains Ook, it converts the program wit

**Expected:** $ .venv/bin/python solvers/warmups/crib_decode.py challenges/day-27/warmups-day-27/artifact/blob.txt
challenges/day-27/warmups-day-27/artifact/blob.txt: hearty-castle-fern-71   [bf]   74 ms
    'Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: hearty-castle-fern-71'

### analysis: 7. Reproduce offline

None of these commands makes a Game Master request. All of them read the saved bytes or work on copies, so nothing in the saved attempts changes. Never run tools/run.py (even with --offline) on the real attempt folders, because it rewrites files inside them. To decode by hand without the solver, save ook.py from section 2a in a scratch directory and run python3 -I ook.py on a base or Time Trial blob, or on a record cut out with awk as in section 2b.

```bash
cd ~/huntress-ctf

# Base / Time Trial: decode with the shipped solver (read-only)
.venv/bin/python solvers/warmups/crib_decode.py challenges/day-27/warmups-day-27/artifact/blob.txt
.venv/bin/python solvers/warmups/crib_decode.py challenges/day-27/warmups-day-27/time_trial/artifact/blob.txt
# each prints the slug, the step [bf], and the full sentence

# Mastery: extract the 133 blobs to a scratch dir (stored zip, no password)
rm -rf /tmp/d27mast && mkdir -p /tmp/d27mast && cd /tmp/d27mast
unzip -oq ~/huntress-ctf/challenges/day-27/warmups-day-27/mastery/artifact/warmups-day-27-mastery.zip
cd ~/huntress-ctf

# one Mastery blob -> slug, per-record chain, reconstructed sentence
.venv/bin/python -c "import sys; sys.path[:0]=['solvers/warmups','solvers/common']; \
import crib_decode as C; \
slug,chain,text = C.solve_blob(open('/tmp/d27mast/blob-01.txt','rb').read(), day=27); \
print(slug); print(chain[-2:]); print(text)"

# Full replay of all three modes on COPIES
rm -rf /tmp/d27replay && mkdir -p /tmp/d27replay
cp -R challenges/day-27/warmups-day-27            /tmp/d27replay/base
cp -R challenges/day-27/warmups-day-27/time_trial /tmp/d27replay/tt
cp -R challenges/day-27/warmups-day-27/mastery    /tmp/d27replay/mastery
for d in base tt mastery; do
  echo "== $d"
  .venv/bin/python tools/preflight.py --replay /tmp/d27replay/$d \
      --solver solvers/warmups/crib_decode.py 2>/dev/null \
    | .venv/bin/python -c "import json,sys; d=json.load(sys.stdin); \
        print('equals_key=',d['equals_key'],'answered=',d['answered'],'/',d['questions'], \
              'missing=',len(d['missing']),'unsure=',len(d['unsure']),'seconds=',d['seconds'])"
done
# expected: equals_key= True for all three; mastery answered= 133 / 133, missing= 0, unsure= 0
```

## Lessons Learned

- The prompt names the language. "Ook. Ook? Ook!" is Ook!. A blob about ten times the size of the day before,
- Read in pairs. Ook! is two words per instruction. A blob that uses only Ook. and Ook! is still Ook!;
- The Brainfuck reader covered it ahead of time. d_bf was written on Day 9 to accept Ook! and sized for a
- Two of three first bloods. The Time Trial lost first blood to Team A within the same board second. Our
- What to check first next time: does the blob draw on a tiny alphabet or a repeated token (+-<>[]., for

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-27/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
