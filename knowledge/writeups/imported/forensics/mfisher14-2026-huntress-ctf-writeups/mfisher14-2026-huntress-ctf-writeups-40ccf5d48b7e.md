# Chunk Norris (Day 5, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF9E310EF24CB4FC`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-05/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-05. The opener saw Day 5 in the challenge list at 09:00:02. The Game Master's name string for all three is Chunk Norris with a magnifying-glass emoji in front. "Ours solved" is the at time of the CORRECT row in each attempt's verdicts.jsonl, taken on this machine's clock when the judge's answer arrived. The opener's own stream (challenges/day-05/_open/status.jsonl) agrees to the second: BASE_CORRECT at 09:00:17, TT_CORRECT at 09:00:19, DONE at 09:00:21. The judge's own solve timestamps are not on disk. All three results are CORRECT as returned. The saved responses carry no points and no pending field, so the points column is the event's stated value per mode and was not read from any saved file; confirm it in CourseStack. No first-solve time is recorded. The newest file under challenges/_retro/ was written at 07:26 on 2026-10-05, ahead of the rele

## Concept

All times are Eastern (UTC-4) on 2026-10-05. The opener saw Day 5 in the challenge list at 09:00:02. The Game Master's name string for all three is Chunk Norris with a magnifying-glass emoji in front. "Ours solved" is the at time of the CORRECT row in each attempt's verdicts.jsonl, taken on this machine's clock when the judge's answer arrived. The opener's own stream (challenges/day-05/_open/status.jsonl) agrees to the second: BASE_CORRECT at 09:00:17, TT_CORRECT at 09:00:19, DONE at 09:00:21. The judge's own solve timestamps are not on disk. All three results are CORRECT as returned. The saved responses carry no points and no pending field, so the points column is the event's stated value per mode and was not read from any saved file; confirm it in CourseStack. No first-solve time is recorded. The newest file under challenges/_retro/ was written at 07:26 on 2026-10-05, ahead of the rele

## Objective

Reproduce the documented solution for Chunk Norris (Day 5, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 4. How the solver does it

## Tools

python, file, exiftool

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what png.ihdr_dimensions_pixels means. A PNG is an 8-byte signature (89 50 4E 47 0D 0A 1A 0A) followed by chunks. Every chunk has the same frame: The first chunk is IHDR, the image header. Its 13 data bytes are: Because the signature is 8 bytes and the chunk frame puts 8 more in front of the data,

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-05-chunk-norris
rm -rf /tmp/mdf-day05 && cp -R $REPO/challenges/day-05/$ID /tmp/mdf-day05
mkdir -p /tmp/mdf-day05/x && cd /tmp/mdf-day05/x
```

**Expected:** length (4, big-endian) | type (4 ASCII letters) | data (length bytes) | CRC-32 (4, over type + data)
...
width (4) | height (4) | bit depth (1) | color type (1) | compression (1) | filter (1) | interlace (1)

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what png.ihdr_dimensions_pixels means. A PNG is an 8-byte signature (89 50 4E 47 0D 0A 1A 0A) followed by chunks. Every chunk has the same frame: The first chunk is IHDR, the image header. Its 13 data bytes are: Because the signature is 8 bytes and the chunk frame puts 8 more in front of the data,

```bash
shasum -a 256 ../artifact/metadata-day-05-evidence.zip
unzip -o -q ../artifact/metadata-day-05-evidence.zip -d base
```

**Expected:** length (4, big-endian) | type (4 ASCII letters) | data (length bytes) | CRC-32 (4, over type + data)
...
width (4) | height (4) | bit depth (1) | color type (1) | compression (1) | filter (1) | interlace (1)

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what png.ihdr_dimensions_pixels means. A PNG is an 8-byte signature (89 50 4E 47 0D 0A 1A 0A) followed by chunks. Every chunk has the same frame: The first chunk is IHDR, the image header. Its 13 data bytes are: Because the signature is 8 bytes and the chunk frame puts 8 more in front of the data,

```bash
xxd -s 8 -l 25 base/panel-001.png
# 00000008: 0000 000d 4948 4452 0000 010d 0000 0099  ....IHDR........
# 00000018: 0802 0000 00ba f0f8 be                   .........
```

**Expected:** length (4, big-endian) | type (4 ASCII letters) | data (length bytes) | CRC-32 (4, over type + data)
...
width (4) | height (4) | bit depth (1) | color type (1) | compression (1) | filter (1) | interlace (1)

### exploitation: 4. How the solver does it

Two files in solvers/metadata-forensics/, plain Python that imports nothing outside the standard library and the repo: properties_strict.py (1,410 lines) is the lane's solver as of Day 5 (tools/lanes.py). It is a strict registry of property names and decides how sure each answer is. It imports solvers/common/labels.py, the shared module behind labels.pick and the seed and ledger lookups. file_properties.py (479 lines) is the Day 1 to 4 solver. It is imported from the same directory and supplies

```bash
$REPO/.venv/bin/python - I", len(body)) + typ + body + struct.pack(">I", zlib.crc32(typ + body))
out = b[:0x21] + chunk(b"tEXt", b"Comment\x00stowaway") + b[0x21:]   # 0x21 is where IDAT starts in our base file
open("passenger-test.png", "wb").write(out)
EOF
$REPO/.venv/bin/python $REPO/solvers/metadata-forensics/properties_strict.py passenger-test.png | grep -E "^png\.(chunk|ihdr_dim)"
# png.chunk_count = 4
# png.chunk_types = IHDR,tEXt,IDAT,IEND
# png.ihdr_dimensions_pixels = 269x153
```

### analysis: 8. Reproduce offline

tools/run.py --offline writes answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. The copy goes to its own directory so that it does not remove the work from section 3. Each run should print its answers (269x153; 282x162; 295x171 and 308x180, all variant-specific), answered=1 (answered=2 for Mastery), format_problems=0, offline replay: no Game Master call was made and RUN result=offline remaining=- unsure=0 missing=0 infra=

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=metadata-forensics-day-05-chunk-norris
SOLVER=$REPO/solvers/metadata-forensics/properties_strict.py

rm -rf /tmp/mdf-day05-replay && cp -R $REPO/challenges/day-05/$ID /tmp/mdf-day05-replay

$PY $REPO/tools/run.py $ID            $SOLVER --offline /tmp/mdf-day05-replay
$PY $REPO/tools/run.py $ID/time_trial $SOLVER --offline /tmp/mdf-day05-replay/time_trial
$PY $REPO/tools/run.py $ID/mastery    $SOLVER --offline /tmp/mdf-day05-replay/mastery

for sub in . time_trial mastery; do
  cmp $REPO/challenges/day-05/$ID/$sub/answers.json /tmp/mdf-day05-replay/$sub/answers.dry-run.json \
    && echo "$sub: identical to the saved answers"
done
```

**Expected:** show "equals_key": true and "key": "key.

### analysis: 8. Reproduce offline (command 2)

tools/run.py --offline writes answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. The copy goes to its own directory so that it does not remove the work from section 3. Each run should print its answers (269x153; 282x162; 295x171 and 308x180, all variant-specific), answered=1 (answered=2 for Mastery), format_problems=0, offline replay: no Game Master call was made and RUN result=offline remaining=- unsure=0 missing=0 infra=

```bash
for sub in . time_trial mastery; do
  $PY $REPO/tools/preflight.py --replay /tmp/mdf-day05-replay/$sub --solver $SOLVER | grep -E '"(answered|equals_key|key)"'
done
```

**Expected:** show "equals_key": true and "key": "key.

### analysis: 8. Reproduce offline (command 3)

tools/run.py --offline writes answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. The copy goes to its own directory so that it does not remove the work from section 3. Each run should print its answers (269x153; 282x162; 295x171 and 308x180, all variant-specific), answered=1 (answered=2 for Mastery), format_problems=0, offline replay: no Game Master call was made and RUN result=offline remaining=- unsure=0 missing=0 infra=

```bash
$PY $SOLVER /tmp/mdf-day05-replay/time_trial/artifact/metadata-day-05-evidence.zip | grep ihdr_dimensions
# png.ihdr_dimensions_pixels = 282x162

$PY $SOLVER --coverage /tmp/mdf-day05-replay/mastery/attempt.json
# set1.d05-png-003-png-ihdr-dimensions-pixels: covered (png.ihdr_dimensions_pixels)
# set2.d05-png-004-png-ihdr-dimensions-pixels: covered (png.ihdr_dimensions_pixels)
```

**Expected:** show "equals_key": true and "key": "key.

## Lessons Learned

- The wait was longer than the work. The three modes took 6 seconds from
- Network round trips are the whole cost. Solve time rounds to zero. Start,
- The plain answer rested on a flag in the code, not on a judged key. The
- The prompt invites a hunt that is not asked for. "Locate the image with
- If the passenger is ever asked, the lane will stop rather than answer.
- The solver's command line opens one zip level. Pointed at the Mastery

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-05/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-05/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
