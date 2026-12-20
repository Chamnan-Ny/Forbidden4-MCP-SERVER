# Day 26 — Warmups — "Food for Thought" ()

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE1CADDB131052D1`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-26/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt. *"A very small language has quite a lot to say."* Delivery. One text file, blob.txt, per attempt. There is no archive and no password on the base or Time Trial. The Mastery delivers one zip, warmups-day-26-mastery.zip, holding blob-01.txt … blob-128.txt (one plain-text blob per set, no encryption). Question (identical in every mode, one per set). id message (base/TT), setN.message (Mastery), submitted under the matching answer_id. Text: *"Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit?"* answer_format.kind = "pattern", syntax: *"three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only"* — e.g. happy-comet-blossom-79. normalization: "trim". So every blob, in every mode, decodes to one copy of the Warmups crib: and the job is to recover . The base and Time

## Concept

Prompt. *"A very small language has quite a lot to say."* Delivery. One text file, blob.txt, per attempt. There is no archive and no password on the base or Time Trial. The Mastery delivers one zip, warmups-day-26-mastery.zip, holding blob-01.txt … blob-128.txt (one plain-text blob per set, no encryption). Question (identical in every mode, one per set). id message (base/TT), setN.message (Mastery), submitted under the matching answer_id. Text: *"Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit?"* answer_format.kind = "pattern", syntax: *"three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only"* — e.g. happy-comet-blossom-79. normalization: "trim". So every blob, in every mode, decodes to one copy of the Warmups crib: and the job is to recover . The base and Time

## Objective

Reproduce the documented solution for Day 26 — Warmups — "Food for Thought" () and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2a. The base and Time Trial — one Brainfuck program
- 2a. The base and Time Trial — one Brainfuck program (command 2)
- 2b. The Mastery — a cumulative 26-record blob

## Tools

python, file

## Phases

### analysis: 1. The task

Prompt. *"A very small language has quite a lot to say."* Delivery. One text file, blob.txt, per attempt. There is no archive and no password on the base or Time Trial. The Mastery delivers one zip, warmups-day-26-mastery.zip, holding blob-01.txt … blob-128.txt (one plain-text blob per set, no encryption). Question (identical in every mode, one per set). id message (base/TT), setN.message (Mastery), submitted under the matching answer_id. Text: *"Decode the assigned blob completely. What exact a

Documented artifact:
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master:

### analysis: 2a. The base and Time Trial — one Brainfuck program

Open blob.txt. It is a single line made only of +, - and .: There are no > < [ ] , cells or jumps — this is the single-cell dialect: one memory cell, +/- move its value up and down (wrapping mod 256), and each . prints the current cell as one character. Counting the +/- runs between dots and printing gives the text directly. A ten-line interpreter does it: The final non-empty line is the whole sentence; the slug is the tail after the colon: happy-comet-blossom-79 (base, variant-specific). The Ti

```python
# bf.py — single-cell Brainfuck
import sys
cell = 0; out = []
for c in open(sys.argv[1]).read():
    if   c == '+': cell = (cell + 1) & 0xff
    elif c == '-': cell = (cell - 1) & 0xff
    elif c == '.': out.append(chr(cell))
print(''.join(out))
```

**Expected:** $ head -c 80 challenges/day-26/warmups-day-26/artifact/blob.txt
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++.+

### analysis: 2a. The base and Time Trial — one Brainfuck program (command 2)

Open blob.txt. It is a single line made only of +, - and .: There are no > < [ ] , cells or jumps — this is the single-cell dialect: one memory cell, +/- move its value up and down (wrapping mod 256), and each . prints the current cell as one character. Counting the +/- runs between dots and printing gives the text directly. A ten-line interpreter does it: The final non-empty line is the whole sentence; the slug is the tail after the colon: happy-comet-blossom-79 (base, variant-specific). The Ti

```bash
python3 bf.py challenges/day-26/warmups-day-26/artifact/blob.txt
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: happy-comet-blossom-79
```

**Expected:** $ head -c 80 challenges/day-26/warmups-day-26/artifact/blob.txt
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++.+

### analysis: 2b. The Mastery — a cumulative 26-record blob

Each blob-NN.txt has 26 tab-separated numbered records: Record k is encoded in Day k's encoding, and together the 26 decoded fragments spell one crib sentence. The full sentence is cut into 26 slices at floor(k·L/N) (L = sentence length, N = 26), and slice k is then encoded in Day k's scheme. For set 1 (L = 115): (The step names come from the solver's own chain output, §4.) Record 26 is the new Day 26 record, Brainfuck, and it carries the end of the slug. By hand you would decode each record wit

```bash
sed -n '1,6p' blob-01.txt
01	TmljZQ==
02	 jbe
03	6b20646563
04	01101111 01100100 01101001 01101110
05	103 32 116 104 105
06	163 040 167 141
```

**Expected:** output, §4.

### exploitation: 4. How the solver does it

Entry point: solvers/warmups/crib_decode.py (the shipped Warmups solver; exposes solve_set(questions, files, ctx) for the runners and solve_blob(bytes, day) for one blob). It is a crib-anchored wrapper around layered_decode.py and the format packs (formats_more.py, esolangs.py, classical.py, lossy_codes.py, …). Brainfuck reader. crib_decode.d_bf(b) is a strict decoder in PACK9. It requires the text to be + - [ ] . , and whitespace only, with both + and . present (or an Ook! program, which it con

```text
$ .venv/bin/python -c "import sys; sys.path[:0]=['solvers/warmups','solvers/common']; \
  import crib_decode as C; \
  print(C.solve_blob(open('/tmp/d26mast/blob-01.txt','rb').read(), day=26)[0])"
snappy-starfish-waterfall-81
```

**Expected:** $ .venv/bin/python solvers/warmups/crib_decode.py challenges/day-26/warmups-day-26/artifact/blob.txt
challenges/day-26/warmups-day-26/artifact/blob.txt: happy-comet-blossom-79   [bf]   38 ms
    'Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: happy-comet-blossom-79'

### analysis: 8. Reproduce offline

All of the following make no Game Master request and work on a copy, so nothing in the saved attempt is mutated. Use .venv/bin/python. Note: tools/preflight.py --replay and crib_decode.py read the saved bytes and make no network call. Do not run tools/run.py (even --offline) against the real attempt folders — it rewrites files inside them; always copy to /tmp first, as above.

```bash
cd ~/huntress-ctf

# --- Base / Time Trial: decode the Brainfuck blob directly ---
.venv/bin/python solvers/warmups/crib_decode.py \
    challenges/day-26/warmups-day-26/artifact/blob.txt
.venv/bin/python solvers/warmups/crib_decode.py \
    challenges/day-26/warmups-day-26/time_trial/artifact/blob.txt
# each prints the slug and the full crib sentence, step [bf]

# --- Mastery: extract the 128 blobs to a scratch dir (text zip, no password) ---
mkdir -p /tmp/d26mast && cd /tmp/d26mast
unzip -oq ~/huntress-ctf/challenges/day-26/warmups-day-26/mastery/artifact/warmups-day-26-mastery.zip
cd ~/huntress-ctf

# one blob -> slug + per-record chain + reconstructed sentence
.venv/bin/python -c "import sys; sys.path[:0]=['solvers/warmups','solvers/common']; \
  import crib_decode as C; \
  slug,chain,text = C.solve_blob(open('/tmp/d26mast/blob-01.txt','rb').read(), day=26); \
  print(slug); print(text)"

# --- Full replay of all three modes on a COPY (never run tools in place) ---
rm -rf /tmp/d26replay && mkdir -p /tmp/d26replay
cp -R challenges/day-26/warmups-day-26            /tmp/d26replay/base
cp -R challenges/day-26/warmups-day-26/time_trial /tmp/d26replay/tt
cp -R challenges/day-26/warmups-day-26/mastery    /tmp/d26replay/mastery
for d in base tt mastery; do
  echo "== $d =="
  .venv/bin/python tools/preflight.py --replay /tmp/d26replay/$d \
      --solver solvers/warmups/crib_decode.py 2>/dev/null \
    | .venv/bin/python -c "import json,sys; d=json.load(sys.stdin); \
        print('equals_key=',d['equals_key'],'answered=',d['answered'],'/',d['questions'], \
              'missing=',len(d['missing']),'unsure=',len(d['unsure']),'seconds=',d['seconds'])"
done
# expect equals_key=True for all three; mastery answered 128/128, 0 missing, 0 unsure
```

## Lessons Learned

- The "very small language" prompt is the tell. A one-character-alphabet esolang (Brainfuck /
- Single-cell vs. full Brainfuck. This blob used only + - . (no tape movement or loops), so a
- The Mastery is self-checking, so read records by day, not by trial. The walk-by-days
- What to check first next time: is the blob a restricted alphabet (+-.<>[], → Brainfuck;

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-26/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
