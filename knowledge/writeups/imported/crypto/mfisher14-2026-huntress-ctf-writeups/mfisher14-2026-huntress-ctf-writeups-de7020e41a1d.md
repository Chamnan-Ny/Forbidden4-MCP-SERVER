# Day 29 — Warmups — " Rotten Base"

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DC16CB1DFA630E2`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-29/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Every Warmups challenge asks exactly one question, under the answer id message. On Day 29 the question text (identical for the base, the Time Trial, and every Mastery set) is: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format (answer_format.kind = "pattern"): three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only with normalization: "trim". So the expected answer is a slug like word-word-word-NN, and the challenge name "Rotten Base" plus the prompt are the whole hint: "Sixty-four" → Base64. "invited thirteen over" → ROT13 was laid over it. "Things got scrambled" / "Rotten Base" → the base64 text has been *rotted* (ROT13) on top of the base64 step. "Rotten" = ROT13; "Base" = base64. What is delivered differs by mode: Base and Time Trial deliver a sin

## Concept

Every Warmups challenge asks exactly one question, under the answer id message. On Day 29 the question text (identical for the base, the Time Trial, and every Mastery set) is: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format (answer_format.kind = "pattern"): three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only with normalization: "trim". So the expected answer is a slug like word-word-word-NN, and the challenge name "Rotten Base" plus the prompt are the whole hint: "Sixty-four" → Base64. "invited thirteen over" → ROT13 was laid over it. "Things got scrambled" / "Rotten Base" → the base64 text has been *rotted* (ROT13) on top of the base64 step. "Rotten" = ROT13; "Base" = base64. What is delivered differs by mode: Base and Time Trial deliver a sin

## Objective

Reproduce the documented solution for Day 29 — Warmups — " Rotten Base" and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- Base / Time Trial — one rot13+base64 line
- Base / Time Trial — one rot13+base64 line (command 2)
- Mastery — a tour of encodings, one record per day

## Tools

python, strings, file

## Phases

### analysis: 1. The task

Every Warmups challenge asks exactly one question, under the answer id message. On Day 29 the question text (identical for the base, the Time Trial, and every Mastery set) is: Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format (answer_format.kind = "pattern"): three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only with normalization: "trim". So the expected

Documented artifact:
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master:

### analysis: Base / Time Trial — one rot13+base64 line

ROT13 only moves ASCII letters; digits, +, /, and = pass through untouched. So "scrambled" base64 means: un-rotate the letters first, *then* base64-decode. With coreutils: On our base variant this prints: so the slug is jovial-comet-nugget-31 (variant-specific). The Time Trial variant decodes the same way to gentle-lantern-wizard-26 (variant-specific). The intermediate step is worth seeing once — after ROT13 the blob is clean base64: Order matters: base64 first would fail, because the delivered

```bash
# blob.txt is the one delivered line
tr 'A-Za-z' 'N-ZA-Mn-za-m' < blob.txt | base64 -d; echo
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: jovial-comet-nugget-31

### analysis: Base / Time Trial — one rot13+base64 line (command 2)

ROT13 only moves ASCII letters; digits, +, /, and = pass through untouched. So "scrambled" base64 means: un-rotate the letters first, *then* base64-decode. With coreutils: On our base variant this prints: so the slug is jovial-comet-nugget-31 (variant-specific). The Time Trial variant decodes the same way to gentle-lantern-wizard-26 (variant-specific). The intermediate step is worth seeing once — after ROT13 the blob is clean base64: Order matters: base64 first would fail, because the delivered

```bash
tr 'A-Za-z' 'N-ZA-Mn-za-m'  TmljZSB3b3JrIGRlY29kaW5nIHRoaXMgd2FybXVwISBUbyBzb2x2ZSwgc3VibWl0IHRoaXMg...
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: jovial-comet-nugget-31

### analysis: Mastery — a tour of encodings, one record per day

Unzip (no password — the Mastery zip is stored, not AES-encrypted): Each blob-NN.txt is a set of tab-separated numbered records, 01…29, one per day of the event so far. Each record holds a fragment of the same sentence, encoded in that day's scheme; concatenating the decoded fragments in numeric order rebuilds the sentence, whose tail is the slug. For blob-01.txt the first records are: Three records are easy landmarks that match the lane's history: Record 12 is the text reversed (us , → , su) —

```bash
unzip -o warmups-day-29-mastery.zip -d x/
sed -n '1,5p' x/blob-01.txt
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: silly-coral-lagoon-22

### analysis: Mastery — a tour of encodings, one record per day (command 2)

Unzip (no password — the Mastery zip is stored, not AES-encrypted): Each blob-NN.txt is a set of tab-separated numbered records, 01…29, one per day of the event so far. Each record holds a fragment of the same sentence, encoded in that day's scheme; concatenating the decoded fragments in numeric order rebuilds the sentence, whose tail is the slug. For blob-01.txt the first records are: Three records are easy landmarks that match the lane's history: Record 12 is the text reversed (us , → , su) —

Documented artifact:
01	Tmlj                         base64            -> "Nic"
02	r jb                         rot13             -> "e wo"
03	726b2064                     hex               -> "rk d"
04	01100101 01100011 01101111   binary            -> "eco"
05	100 105 110 103              decimal bytes     -> "ding"
06	040 164 150 151              octal bytes       -> " thi"
07	%73%20%77%61                 URL percent       -> "s wa"
08	&#114;&#109;&#117;            HTML entities     -> "rmu"
09	"\u0070\u0021\u0020\u0054"   \u escapes  -> "p! T"
10	N4QHG3Y=                     base32            -> "o so"
11	bHZl                         base64            -> "lve"
12	us ,                         reversed text     -> ", su"
13	ynrg                         atbash            -> "bmit"
...
16	--... ---.. ...              Morse
17	aaaba aaaaa aabba ...        baconhex (hex nibbles as a/b groups, Day 17) -> " ans"
19	fffe74006f00...              UTF-16LE + BOM
20	feff00740068...

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: silly-coral-lagoon-22

### analysis: 7. Reproduce offline

Everything replays from the saved attempt with no Game Master call. Work on a copy so no tool rewrites the saved attempt folder: solver is required here only because the copy is outside the day-NN// tree that preflight.py reads the solver path from; replaying in place would infer it. The Mastery replay rebuilds the sibling context and re-proves the day chains cold, so run it on an otherwise-idle machine: under heavy CPU load the cold day-chain proving can be cut short and the sets read back as N

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
WORK=/tmp/day29-warmups
rm -rf "$WORK" && mkdir -p "$WORK"
cp -R challenges/day-29/warmups-day-29         "$WORK/base"
cp -R challenges/day-29/warmups-day-29/mastery "$WORK/mastery"

# Base / Time Trial: the one-liner, by hand
tr 'A-Za-z' 'N-ZA-Mn-za-m'  Nice work ... Game Master: jovial-comet-nugget-31   (variant-specific)

# Base: the shipped solver, straight on the blob
$PY solvers/warmups/crib_decode.py "$WORK/base/artifact/blob.txt"
#  -> blob.txt: jovial-comet-nugget-31   [rot13+b64]   ~26 ms

# Mastery: unzip and read one set's 29-record tour
$PY - <<'PYEOF'
import zipfile
z=zipfile.ZipFile("/tmp/day29-warmups/mastery/artifact/warmups-day-29-mastery.zip")
print("members:", len(z.namelist()))
print(z.read("blob-01.txt").decode()[:120])
PYEOF

# Full replay of both modes against their saved key.json (makes no request)
$PY tools/preflight.py --replay "$WORK/base"    --solver solvers/warmups/crib_decode.py
$PY tools/preflight.py --replay "$WORK/mastery" --solver solvers/warmups/crib_decode.py
#  both: equals_key = True, unsure = [], diffs = {}
#  base 1/1 in ~0.03 s; mastery 143/143 in ~1.2 s cold
```

## Lessons Learned

- No dead ends this day. The lane replayed clean and cold, the qdiff against Day 28 showed 0 changed and 0 new ids, and the opener closed all three modes with one submission each. The only delivery change qdiff noted was the base blob.txt shrinking from 220 bytes (Day 28) to 148 bytes — a different sl
- The prompt is the whole hint. "Sixty-four … thirteen … scrambled" and the title "Rotten Base" name base64 + ROT13 directly. The thing to get right by hand is the order: remove ROT13 first, then base64-decode. Trying base64 first fails because the rotted text is not valid base64.
- Mastery is a day-by-day tour, not a single scheme. If you only read the base/Time Trial you would assume one rot13+base64 line; each Mastery blob is instead 29 records, record k encoded in day k's scheme, concatenated. Decode per-record and stitch; use the known sentence as the anchor rather than tr
- A historical cliff that is now behind us: on Day 28 the Mastery delivery grew past tools/run.py's old 256 KiB sibling-context cap, which starved consensus() and left every set None. That cap was removed in the Day 28 close-out fold; Day 29's 143-set delivery got full sibling context and vouched the
- Check first next time: read the prompt and the title for the named transforms; confirm the base64 alphabet and whether letters are rotated before reaching for anything cryptographic; for Mastery, split on the numbered records and map record k → day k's scheme.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-29/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
