# String Theory - Day 24, Warmups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DE2B49B1639F9BE`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-24/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt. Count carefully. The comma knows where to stop. Question (id message, for every mode): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format. kind: pattern, syntax: *three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only*. Normalization: trim. In other words the answer is a slug like word-word-word-NN, and you submit only the slug, not the sentence around it. What is delivered. Base and Time Trial: a single blob.txt (444 bytes on our base variant, 436 on our Time Trial variant). One line of comma-separated : groups. Mastery: one archive warmups-day-24-mastery.zip (not encrypted). Our variant held 118 sets, one blob-NN.txt per set (blob-01.txt ... blob-118.txt). Each set is one question, setN.message, with the same format as the base. (The archiv

## Concept

Prompt. Count carefully. The comma knows where to stop. Question (id message, for every mode): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format. kind: pattern, syntax: *three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only*. Normalization: trim. In other words the answer is a slug like word-word-word-NN, and you submit only the slug, not the sentence around it. What is delivered. Base and Time Trial: a single blob.txt (444 bytes on our base variant, 436 on our Time Trial variant). One line of comma-separated : groups. Mastery: one archive warmups-day-24-mastery.zip (not encrypted). Our variant held 118 sets, one blob-NN.txt per set (blob-01.txt ... blob-118.txt). Each set is one question, setN.message, with the same format as the base. (The archiv

## Objective

Reproduce the documented solution for String Theory - Day 24, Warmups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Base and Time Trial
- Mastery
- 3. How the solver does it
- 7. Reproduce offline

## Tools

python

## Phases

### analysis: Base and Time Trial

The blob is one long line that *looks* like a plain character list: Each group is then : then exactly one literal character, and a , ends the group (the comma after the last group is optional). To decode, repeat the character after the colon count times and concatenate every group: On our base variant this prints: The final non-empty line's slug is jaunty-compass-mosaic-76 (variant-specific), and that is the answer. The Time Trial variant decodes the same sentence with the slug dapper-canoe-ripp

```bash
python3 -  i and s[j] == ":"          # a : prefix
    count = int(s[i:j])
    ch = s[j+1]                            # the literal char is exactly one, taken as-is
    out.append(ch * count)
    i = j + 2
    if i < n:                             # a comma terminates each group
        assert s[i] == ","
        i += 1
print("".join(out))
PY
```

**Expected:** 1:N,1:i,1:c,1:e,1: ,1:w,1:o,1:r,1:k,1: ,1:d,1:e,1:c,...
...
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: jaunty-compass-mosaic-76

### analysis: Mastery

Each blob-NN.txt is 24 tab-separated numbered records: Record N holds a *slice* of the full sentence+slug, encoded with day N's technique, and the slices concatenate (in record order) into the whole sentence. The first nine records of set 1 decode and join as: Joined: Nice work decoding this warmup! To solve -- the start of the crib sentence. The remaining records (10-23) carry the rest of the sentence and the first words of the slug in their own days' encodings, and record 24 is the day's run-l

Documented artifact:
01	TmljZQ==
02	 jbex
03	20646563
04	01101111 01100100 01101001 01101110 01100111
05	32 116 104 105
06	163 040 167 141 162
07	%6d%75%70%21
08	&#32;&#84;&#111;&#32;&#115;
09	"\u006f\u006c\u0076\u0065"
...
24	1:e,1:r,1:-,1:4,1:5,

### exploitation: 3. How the solver does it

The whole lane is driven by solvers/warmups/crib_decode.py (the shipped Warmups solver), which wraps a chain search over dozens of decoders and anchors on the known crib sentence "Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: " (the constant CRIB). For the Mastery it does a "walk by the days": record N is read by the chain proven for day N from our own saved base and Time Trial blobs, and the slices are concatenated. The one thing crib_decode.py did not s

**Expected:** base       equals_key: true   answered 1    missing 0  unsure 0   ~0.21 s
time_trial equals_key: true   answered 1    missing 0  unsure 0   ~0.22 s
mastery    equals_key: true   answered 118  missing 0  unsure 0   ~1.10 s

### analysis: 7. Reproduce offline

Everything below is offline (no Game Master request, no token). Work on a copy of the saved attempt, because the replay/run tools rewrite files inside an attempt folder. A. Decode the base and Time Trial blobs by hand: Prints the crib sentence with slug jaunty-compass-mosaic-76 (base) and dapper-canoe-ripple-43 (Time Trial) -- both variant-specific. B. Look at the Mastery record structure: Shows 118 members and the 24 numbered records of set 1; record 24 is the run-length slice. C. Replay the so

```bash
cd ~/huntress-ctf
python3 - :
        i = j + 2
        if i ", "".join(out))
PY
```

**Expected:** True 1 answered 0 missing 0 unsure 0.21 s
True 1 answered 0 missing 0 unsure 0.22 s
True 118 answered 0 missing 0 unsure 1.1 s

### analysis: 7. Reproduce offline (command 2)

Everything below is offline (no Game Master request, no token). Work on a copy of the saved attempt, because the replay/run tools rewrite files inside an attempt folder. A. Decode the base and Time Trial blobs by hand: Prints the crib sentence with slug jaunty-compass-mosaic-76 (base) and dapper-canoe-ripple-43 (Time Trial) -- both variant-specific. B. Look at the Mastery record structure: Shows 118 members and the 24 numbered records of set 1; record 24 is the run-length slice. C. Replay the so

```bash
cd ~/huntress-ctf
.venv/bin/python -I -c "import zipfile; z=zipfile.ZipFile('challenges/day-24/warmups-day-24/mastery/artifact/warmups-day-24-mastery.zip'); print(len(z.namelist()),'members'); print(z.read('blob-01.txt').decode())"
```

**Expected:** True 1 answered 0 missing 0 unsure 0.21 s
True 1 answered 0 missing 0 unsure 0.22 s
True 118 answered 0 missing 0 unsure 1.1 s

### analysis: 7. Reproduce offline (command 3)

Everything below is offline (no Game Master request, no token). Work on a copy of the saved attempt, because the replay/run tools rewrite files inside an attempt folder. A. Decode the base and Time Trial blobs by hand: Prints the crib sentence with slug jaunty-compass-mosaic-76 (base) and dapper-canoe-ripple-43 (Time Trial) -- both variant-specific. B. Look at the Mastery record structure: Shows 118 members and the 24 numbered records of set 1; record 24 is the run-length slice. C. Replay the so

```bash
cd ~/huntress-ctf
SP=/tmp/warmups-d24-replay
rm -rf "$SP"; mkdir -p "$SP/day-24"
cp -R challenges/day-24/warmups-day-24 "$SP/day-24/"
for t in day-24/warmups-day-24 day-24/warmups-day-24/time_trial day-24/warmups-day-24/mastery; do
  .venv/bin/python -I tools/preflight.py --replay "$SP/$t" --solver solvers/warmups/crib_decode.py \
    | .venv/bin/python -I -c 'import sys,json;d=json.load(sys.stdin);print(d["equals_key"],d["answered"],"answered",len(d["missing"]),"missing",len(d["unsure"]),"unsure",round(d["seconds"],3),"s")'
done
```

**Expected:** True 1 answered 0 missing 0 unsure 0.21 s
True 1 answered 0 missing 0 unsure 0.22 s
True 118 answered 0 missing 0 unsure 1.1 s

## Lessons Learned

- The shipped solver legitimately read nothing. crib_decode.py had no run-length step, so its
- A banked base does not mean the lane is finished. The proposer closing the base with a lucky model
- Do not strip the counts. The single real trap in the encoding is treating N:X as "take X and
- What to check first next time a Warmups blob looks like a delimited character list: read the

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-24/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
