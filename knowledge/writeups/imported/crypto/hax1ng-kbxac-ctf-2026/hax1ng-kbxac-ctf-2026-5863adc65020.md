# Crossword 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAF277644C830A7C`
> Repository: hax1ng/kBxAc-CTF-2026
> Original path: crypto/crossword-1/README.md
> Source: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/crypto/crossword-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

This is a codeword puzzle (a crossword where every letter is replaced by a number 1–26, and you have to work out the substitution yourself) dressed up as a football quiz. We OCR'd the grid, solved the substitution by matching each word to football-themed vocabulary, and then burned *hours* trying to turn the recovered cipher key into a flag before realising the challenge shipped a second attachment — instructions.txt — that we'd never downloaded, which spelled out in plain English exactly how to build the flag from the solved grid. Moral of the story: always enumerate every file CTFd actually gives you, not just the ones sitting in your local folder.

## Concept

Reproduce the documented solution for Crossword 1 and recover the flag.

## Objective

Reproduce the documented solution for Crossword 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- The Vulnerability / Core Concept
- The Vulnerability / Core Concept (command 2)
- Building the Exploit
- Building the Exploit (command 2)

## Tools

python, file

## Phases

### analysis: The Vulnerability / Core Concept

There's no "vulnerability" in the crypto sense here — it's a logic puzzle. The trick has two layers, and the second caused far more pain than the first. Layer 1 — solving the substitution. With no clues, every three-or-more-letter run has to be a *real* (football) word: 1. OCR by pixel-pattern clustering. Because the image is a clean render, every cell showing "7" has byte-for-byte identical pixels to every other "7". Hashing each 36×36 cell crop gives exactly 26 distinct hashes — one per digit.

Documented artifact:
1=C  2=T  3=I  4=X  5=A  6=Y  7=P  8=W  9=R  10=L  11=D  12=Z  13=Q
14=N 15=B 16=K 17=V 18=U 19=S 20=F 21=M 22=H 23=J 24=E 25=O 26=G

**Expected:** showing "7" has byte-for-byte identical pixels to every other "7".

### analysis: The Vulnerability / Core Concept (command 2)

There's no "vulnerability" in the crypto sense here — it's a logic puzzle. The trick has two layers, and the second caused far more pain than the first. Layer 1 — solving the substitution. With no clues, every three-or-more-letter run has to be a *real* (football) word: 1. OCR by pixel-pattern clustering. Because the image is a clean render, every cell showing "7" has byte-for-byte identical pixels to every other "7". Hashing each 36×36 cell crop gives exactly 26 distinct hashes — one per digit.

Documented artifact:
Read the alphabetical characters of the solved grid row by row, left to right.
For each row: extract the letters, keep rows top-to-bottom, separate rows with "_",
and enclose the whole thing in kBxAc{...}.

**Expected:** showing "7" has byte-for-byte identical pixels to every other "7".

### exploitation: Building the Exploit

The full pipeline is in solve.py. Three stages: 1. OCR the grid by pixel-pattern clustering. Binarise, slice into 40px cells, and for every mostly-white cell hash the raw pixel bytes and look up a pre-built HASHMAP (hash → digit): 2. Solve the substitution via signature matching + propagation: 3. Build the flag per instructions.txt:

```python
box = ab[r*40+2:r*40+38, c*40+2:c*40+38]
if box.mean() > 0.3:                      # white box == filled cell
    grid[r][c] = HASHMAP[hashlib.md5(box.tobytes()).hexdigest()[:8]]
```

### exploitation: Building the Exploit (command 2)

The full pipeline is in solve.py. Three stages: 1. OCR the grid by pixel-pattern clustering. Binarise, slice into 40px cells, and for every mostly-white cell hash the raw pixel bytes and look up a pre-built HASHMAP (hash → digit): 2. Solve the substitution via signature matching + propagation: 3. Build the flag per instructions.txt:

```python
def sig(seq):                             # repeat-pattern of a sequence
    mp = {}; o = []
    for x in seq:
        mp.setdefault(x, len(mp)); o.append(mp[x])
    return tuple(o)
# ... bucket the dictionary by (len, sig), then fixpoint-propagate single-candidate entries
```

### exploitation: Building the Exploit (command 3)

The full pipeline is in solve.py. Three stages: 1. OCR the grid by pixel-pattern clustering. Binarise, slice into 40px cells, and for every mostly-white cell hash the raw pixel bytes and look up a pre-built HASHMAP (hash → digit): 2. Solve the substitution via signature matching + propagation: 3. Build the flag per instructions.txt:

```python
rows = [''.join(num2let[grid[r][c]] for c in range(ncols) if grid[r][c]) for r in range(nrows)]
flag = 'kBxAc{' + '_'.join(rows) + '}'
```

### analysis: Running It

Squint at the row dumps and the football words are all there — SWEEPER, WORLDCUP, CHAMPIONS, GOALKEEPER, TOURNAMENT, SHINPAD, YELLOWCARD, QUARTERFINAL, PENALTYSHOOTOUT, CROSSBAR, TARGETMAN, STRIKER, DEFENDER, LINESMAN — smashed together with letters from crossing vertical answers, exactly as the instructions asked.

```bash
python3 solve.py
key (number->letter 1..26): CTIXAYPWRLDZQNBKVUSFMHJEOG
```

## Lessons Learned

- Enumerate every attachment the platform provides, via the API, not just your local folder. GET /api/v1/challenges/ returns a files array — the local zip had the PNG, the API also listed instructions.txt with the entire flag rule. We reverse-engineered for hours something handed to us for free.
- Codeword/cipher-crossword puzzles are solvable with no clues via (1) repeat-pattern signature matching and (2) constraint propagation across intersecting entries. A themed vocabulary list is often essential alongside a general dictionary.
- Cluster identical pixel regions instead of per-cell OCR when a puzzle is cleanly rendered — it's faster and far less error-prone.
- A recovered key that "looks like the answer" might not be the answer. Check whether the challenge told you what to do with it before grinding transforms against a rate limiter.

## Source

- Repository: `hax1ng/kBxAc-CTF-2026`
- Path: `crypto/crossword-1/README.md`
- Commit: `264f7206f9b5b6270bed2cb8b0ce64cc647984f5`
- URL: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/crypto/crossword-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
