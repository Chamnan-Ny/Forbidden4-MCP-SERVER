# Warmups - Day 23: "Eighty-Five Alive" (lane: warmups)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDBCFCB55820A520`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-23/warmups.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/warmups.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (all three modes): *"The alphabet got bigger. Adobe might recognize the neighbors."* Delivered: Base and Time Trial: a single blob.txt (143 bytes for our base variant, 141 for the Time Trial), one Adobe-ASCII85 stream. Mastery: warmups-day-23-mastery.zip, an unencrypted zip of 113 members blob-01.txt ... blob-113.txt (510-541 bytes each; the three long-slug "waterfall" sets below are the 541-byte maximum). Each member is one *set*. The one question, repeated per set (message, and set1.message ... set113.message in the Mastery): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format (answer_format.kind = "pattern"): *"three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only"*, normalization trim. So every answer looks like crisp-starfish-quartz-70. T

## Concept

Prompt (all three modes): *"The alphabet got bigger. Adobe might recognize the neighbors."* Delivered: Base and Time Trial: a single blob.txt (143 bytes for our base variant, 141 for the Time Trial), one Adobe-ASCII85 stream. Mastery: warmups-day-23-mastery.zip, an unencrypted zip of 113 members blob-01.txt ... blob-113.txt (510-541 bytes each; the three long-slug "waterfall" sets below are the 541-byte maximum). Each member is one *set*. The one question, repeated per set (message, and set1.message ... set113.message in the Mastery): Decode the assigned blob completely. What exact answer slug does its final non-empty decoded line instruct you to submit? Answer format (answer_format.kind = "pattern"): *"three lowercase words separated by hyphens, followed by a hyphen and a two-digit number; submit the slug only"*, normalization trim. So every answer looks like crisp-starfish-quartz-70. T

## Objective

Reproduce the documented solution for Warmups - Day 23: "Eighty-Five Alive" (lane: warmups) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- Base and Time Trial
- Mastery
- 6. Dead ends and lessons

## Tools

python, strings

## Phases

### analysis: 1. The task

Prompt (all three modes): *"The alphabet got bigger. Adobe might recognize the neighbors."* Delivered: Base and Time Trial: a single blob.txt (143 bytes for our base variant, 141 for the Time Trial), one Adobe-ASCII85 stream. Mastery: warmups-day-23-mastery.zip, an unencrypted zip of 113 members blob-01.txt ... blob-113.txt (510-541 bytes each; the three long-slug "waterfall" sets below are the 541-byte maximum). Each member is one *set*. The one question, repeated per set (message, and set1.mes

Documented artifact:
Nice work decoding this warmup! To solve, submit this exact answer to the Game Master:

### analysis: Base and Time Trial

The blob is framed , which is Adobe's ASCII85. Python decodes it directly: For our base variant this prints: The slug on the final line is the answer: crisp-starfish-quartz-70 (base) and lively-sparrow-opal-27 (Time Trial) - both variant-specific. Nothing else is needed; ASCII85 is a strict, lossless decode, so the digits (70, 27) are read straight from the bytes. Watch the variant family: base85 has look-alikes. Adobe ASCII85 uses the frame and the z/y shortcuts; Z85 and RFC1924 base85 use diff

```bash
python3 - <<'PY'
import base64
data = open("challenges/day-23/warmups-day-23/artifact/blob.txt","rb").read().strip()
print(base64.a85decode(data, adobe=True).decode())
PY
```

**Expected:** Nice work decoding this warmup! To solve, submit this exact answer to the Game Master: crisp-starfish-quartz-70

### analysis: Mastery

Each member is a cumulative blob: 23 tab-separated records, one per line, of the shape NN, where NN is 01..23. Record *k* is the slice of the full sentence+slug encoded in Day k's encoding, so record 23 is the day's own Adobe ASCII85. Concatenating all 23 decoded slices reproduces the whole sentence+slug; the cut points fall at floor(k*L/N) of the full string of length L over N=23 records. Look at set 1 (blob-01.txt), record by record: Record 1 is base64 (Nice), record 2 rot13 (work), record 3 h

```bash
python3 - 3} {pay[:40]!r}")
# sample slices:
print("rec01 base64 ->", base64.b64decode("TmljZQ==").decode())          # 'Nice'
print("rec02 rot13  ->", codecs.decode("jbex", "rot13"))                 # 'work'
print("rec03 hex    ->", binascii.unhexlify("20646563").decode())        # ' dec'
print("rec23 a85    ->", base64.a85decode("", adobe=True).decode())  # 'el-46'
PY
```

**Expected:** the result is the crib sentence, and read the slug off the end.

### analysis: 6. Dead ends and lessons

What cost the time: +15m02s on the Mastery. The retro's own accounting (docs/retro/day23-slowness-rootcause.md) attributes warmups' late close to exactly the three None sets at the gate. The base and Time Trial were done at +0:02 and +0:05; the Mastery dragged to +15:02 because of the offline fix and resume. Why the three sets failed - the real root cause. All three had the long third slug word "waterfall", making a 26-character slug. The 23-record cut then places the sentence->slug boundary ins

```bash
# set65 record 18 is 'ecr :' ; rail-fence(3) decode ->
#   'er: c'   (i.e. "...Mast[er: ]c..." - 2 sentence letters, then the first slug char)
# set1  record 18 is 'Mats'  ; rail-fence(3) decode -> 'Mast'  (4 sentence letters, fine)
```

**Expected:** returned the reconstructed slug only when the walk reached exactly the full sentence length with the slug complete and the cut was the ruled floor(k*L/N) cut.

### analysis: 7. Reproduce offline

Never run tools/run.py (even --offline) against the saved attempt - it rewrites files inside the attempt folder. Work on a copy. Base / Time Trial, pure Python (no tools): Replay the whole attempt against the solver, on a copy: Both were run for this write-up: base equals_key: true in 0.009 s; Mastery answered 113, missing 0, unsure 0, equals_key True, recovering clever-castle-waterfall-68, nimble-crater-waterfall-17 and dainty-banner-waterfall-36 via the proven day walk.

```bash
cd ~/huntress-ctf
.venv/bin/python -I -c '
import base64
for p in ["challenges/day-23/warmups-day-23/artifact/blob.txt",
          "challenges/day-23/warmups-day-23/time_trial/artifact/blob.txt"]:
    data = open(p,"rb").read().strip()
    print(base64.a85decode(data, adobe=True).decode())
'
# -> the crib sentence; the last word of each is the slug to submit
```

### analysis: 7. Reproduce offline (command 2)

Never run tools/run.py (even --offline) against the saved attempt - it rewrites files inside the attempt folder. Work on a copy. Base / Time Trial, pure Python (no tools): Replay the whole attempt against the solver, on a copy: Both were run for this write-up: base equals_key: true in 0.009 s; Mastery answered 113, missing 0, unsure 0, equals_key True, recovering clever-castle-waterfall-68, nimble-crater-waterfall-17 and dainty-banner-waterfall-36 via the proven day walk.

```bash
cd ~/huntress-ctf
TMP="$(mktemp -d)"
cp -R challenges/day-23/warmups-day-23 "$TMP/warmups-day-23"

# base: equals_key true in ~0.01 s
.venv/bin/python tools/preflight.py --replay "$TMP/warmups-day-23" \
    --solver solvers/warmups/crib_decode.py

# mastery: 113 answered, 0 missing, equals_key true
#   (the current crib_decode.py carries the day23 fold, so the three waterfall
#    sets are recovered directly; stderr shows the "day23 fold" NOTE lines)
.venv/bin/python tools/preflight.py --replay "$TMP/warmups-day-23/mastery" \
    --solver solvers/warmups/crib_decode.py
```

## Lessons Learned

- What cost the time: +15m02s on the Mastery.
- The retro's own accounting (docs/retro/day23-slowness-rootcause.md) attributes warmups' late close to exactly the three None sets at the gate.
- The base and Time Trial were done at +0:02 and +0:05; the Mastery dragged to +15:02 because of the offline fix and resume.
- Why the three sets failed - the real root cause.
- All three had the long third slug word "waterfall", making a 26-character slug.
- The 23-record cut then places the sentence->slug boundary inside record 18 (Day 18's 3-rail rail fence).

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-23/warmups.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-23/warmups.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
