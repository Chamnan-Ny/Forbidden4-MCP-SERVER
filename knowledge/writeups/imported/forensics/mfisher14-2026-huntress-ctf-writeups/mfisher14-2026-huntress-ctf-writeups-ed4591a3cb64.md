# Picture This (Day 4, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCF24ED74D259C9B`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-04/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-04. The day was released at 09:00:00. The retrospective (challenges/_retro/) has no per-challenge first-solve time for this lane. Its design panel gives only a day-wide range of first-place times, 09:01:13 to 09:03:58, without saying which challenges they belong to. The base time is a bound, not a submit time. It is the retrospective's figure ("base by 09:12:48"), which is the moment the base answers.json was first written. The submission the judge accepted is not on disk (section 7). The two timed times are when the CORRECT result.json files were written.

## Concept

All times are Eastern (UTC-4) on 2026-10-04. The day was released at 09:00:00. The retrospective (challenges/_retro/) has no per-challenge first-solve time for this lane. Its design panel gives only a day-wide range of first-place times, 09:01:13 to 09:03:58, without saying which challenges they belong to. The base time is a bound, not a submit time. It is the retrospective's figure ("base by 09:12:48"), which is the moment the base answers.json was first written. The submission the judge accepted is not on disk (section 7). The two timed times are when the CORRECT result.json files were written.

## Objective

Reproduce the documented solution for Picture This (Day 4, Metadata Forensics) and recover the flag.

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

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what jpeg.sof_dimensions_pixels means. A JPEG is a sequence of segments. Each starts with FF and a marker byte, and most carry a two-byte big-endian length that counts itself but not the marker. The Start Of Frame segment (SOF, markers FFC0 to FFCF except FFC4, FFC8 and FFCC) is where the encoder r

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-04-picture-this
rm -rf /tmp/mdf-day04 && cp -R $REPO/challenges/day-04/$ID /tmp/mdf-day04
mkdir -p /tmp/mdf-day04/x && cd /tmp/mdf-day04/x
```

**Expected:** FF Cn | length (2) | precision (1) | height (2) | width (2) | components (1) | ...

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what jpeg.sof_dimensions_pixels means. A JPEG is a sequence of segments. Each starts with FF and a marker byte, and most carry a two-byte big-endian length that counts itself but not the marker. The Start Of Frame segment (SOF, markers FFC0 to FFCF except FFC4, FFC8 and FFCC) is where the encoder r

```bash
shasum -a 256 ../artifact/metadata-day-04-evidence.zip
unzip -o -q ../artifact/metadata-day-04-evidence.zip -d base
```

**Expected:** FF Cn | length (2) | precision (1) | height (2) | width (2) | components (1) | ...

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what jpeg.sof_dimensions_pixels means. A JPEG is a sequence of segments. Each starts with FF and a marker byte, and most carry a two-byte big-endian length that counts itself but not the marker. The Start Of Frame segment (SOF, markers FFC0 to FFCF except FFC4, FFC8 and FFCC) is where the encoder r

```bash
cat > /tmp/mdf-day04/walk.py H", b[i + 2:i + 4])[0]
    print(f"<REDACTED_FLAG>  <REDACTED_FLAG>  len={length}")
    if 0xC0 BHHB", b[i + 4:i + 10])
        print(f"        SOF: precision={precision} height={height} width={width} components={comps}")
        print(f"        answer: {width}x{height}")
    if marker == 0xDA:
        break
    i += 2 + length
EOF
$REPO/.venv/bin/python /tmp/mdf-day04/walk.py base/camera-001.jpg
```

**Expected:** FF Cn | length (2) | precision (1) | height (2) | width (2) | components (1) | ...

### exploitation: 4. How the solver does it

One file: solvers/metadata-forensics/file_properties.py (479 lines, plain Python, standard library only). It is the lane's cumulative solver and also answers the Day 1 to 3 properties (file name, size, MD5/SHA-1/SHA-256, magic.prefix_hex_N, text.utf8_bom_present). The runner (tools/run.py) unpacks the delivery and calls solve_set(questions, files, ctx) once per set. For each question the solver does three things. 1. Which property? question_property() tries the answer id first, because that is w

```bash
$REPO/.venv/bin/python - HH", 120, 160) + b"\x03\x01\x22\x00\x02\x11\x01\x03\x11\x01"
body = b"Exif\x00\x00\xff\xd8" + fake_sof + b"\xff\xd9"          # a stand-in for an embedded thumbnail
out = b[:2] + b"\xff\xe1" + struct.pack(">H", len(body) + 2) + body + b[2:]
open("thumb-test.jpg", "wb").write(out)
i = out.find(b"\xff\xc0")
h, w = struct.unpack(">HH", out[i + 5:i + 9])
print("blind search for FF C0:", f"{w}x{h}")
EOF
$REPO/.venv/bin/python $REPO/solvers/metadata-forensics/file_properties.py thumb-test.jpg jpeg.sof_dimensions_pixels
```

**Expected:** returns the first SOF as (width, height); _wh() formats it as WxH.

### analysis: 8. Reproduce offline

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. The copy goes to its own directory so that it does not remove the work from section 3. Each run should print its answers, answered=1 (answered=2 for Mastery), format_problems=0 and offline replay: no Game Master call was made, and the loop should print three identical lines. load_offline also checks each delivery against the S

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
ID=metadata-forensics-day-04-picture-this
SOLVER=$REPO/solvers/metadata-forensics/file_properties.py

rm -rf /tmp/mdf-day04-replay && cp -R $REPO/challenges/day-04/$ID /tmp/mdf-day04-replay

$PY $REPO/tools/run.py $ID            $SOLVER --offline /tmp/mdf-day04-replay
$PY $REPO/tools/run.py $ID/time_trial $SOLVER --offline /tmp/mdf-day04-replay/time_trial
$PY $REPO/tools/run.py $ID/mastery    $SOLVER --offline /tmp/mdf-day04-replay/mastery

for sub in . time_trial mastery; do
  cmp $REPO/challenges/day-04/$ID/$sub/answers.json /tmp/mdf-day04-replay/$sub/answers.json \
    && echo "$sub: identical to the saved answers"
done
```

### analysis: 8. Reproduce offline (command 2)

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. The copy goes to its own directory so that it does not remove the work from section 3. Each run should print its answers, answered=1 (answered=2 for Mastery), format_problems=0 and offline replay: no Game Master call was made, and the loop should print three identical lines. load_offline also checks each delivery against the S

```bash
$PY - <<'EOF'
import json
REPO = "~/huntress-ctf"
ID = "metadata-forensics-day-04-picture-this"
for sub in ("time_trial", "mastery"):
    key = json.load(open(f"{REPO}/challenges/day-04/{ID}/{sub}/key.json"))["answers"]
    got = json.load(open(f"/tmp/mdf-day04-replay/{sub}/answers.json"))
    print(sub, "equals key.json" if got == key else "DIFFERS from key.json")
EOF
```

### analysis: 8. Reproduce offline (command 3)

tools/run.py --offline writes answers.json and answers.dry-run.json into the folder it replays, so run it on a copy. No Game Master call is made and the token is not read. The copy goes to its own directory so that it does not remove the work from section 3. Each run should print its answers, answered=1 (answered=2 for Mastery), format_problems=0 and offline replay: no Game Master call was made, and the loop should print three identical lines. load_offline also checks each delivery against the S

```bash
$PY $SOLVER /tmp/mdf-day04-replay/time_trial/artifact/metadata-day-04-evidence.zip jpeg.sof_dimensions_pixels
# ## camera-002.jpg
# jpeg.sof_dimensions_pixels = 274x157
```

## Lessons Learned

- Eight minutes before anything started. The base started_at is
- The solver was written inside the day. The solvers/metadata-forensics/
- The base's accepting submission is not on disk. notes.md says the base
- Three minutes of regression testing inside the day. The lane pulled the
- The prompt invites a hunt that is not asked for. Read the question and
- The solver's command line does not open nested zips. Pointed at the
- The solver can answer the wrong property quietly. The retrospective

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-04/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-04/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
