# Portable Deception (Day 6, Metadata Forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD68227F5E037F4C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-06/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

All times are Eastern (UTC-4) on 2026-10-06. The opener saw Day 6 in the challenge list at 09:00:00 (challenges/day-06/_open/status.jsonl, row listed, 09:00:00.517 by this Mac's clock). The Game Master's name string for all three is Portable Deception with a magnifying-glass emoji in front. "Ours solved" is the at time of the CORRECT row in each attempt's verdicts.jsonl, taken on this machine's clock when the judge's answer arrived. The opener's stream agrees to the second: BASE_CORRECT at 09:00:03, TT_CORRECT at 09:00:22, DONE at 09:00:24. All three results are CORRECT as returned. The saved responses carry no points and no pending field, so the points column is the event's stated value per mode, not something read from a saved file; confirm it in CourseStack. No first-solve time is on disk. There is no Day 6 folder under challenges/_retro/ (the newest one, opener-build, was written on

## Concept

All times are Eastern (UTC-4) on 2026-10-06. The opener saw Day 6 in the challenge list at 09:00:00 (challenges/day-06/_open/status.jsonl, row listed, 09:00:00.517 by this Mac's clock). The Game Master's name string for all three is Portable Deception with a magnifying-glass emoji in front. "Ours solved" is the at time of the CORRECT row in each attempt's verdicts.jsonl, taken on this machine's clock when the judge's answer arrived. The opener's stream agrees to the second: BASE_CORRECT at 09:00:03, TT_CORRECT at 09:00:22, DONE at 09:00:24. All three results are CORRECT as returned. The saved responses carry no points and no pending field, so the points column is the event's stated value per mode, not something read from a saved file; confirm it in CourseStack. No first-solve time is on disk. There is no Day 6 folder under challenges/_retro/ (the newest one, opener-build, was written on

## Objective

Reproduce the documented solution for Portable Deception (Day 6, Metadata Forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, file, exiftool

## Phases

### exploitation: 3. The solve path by hand

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what pdf.header_version means. The background in this step comes from the PDF specification, not from any file in the repo; only the bytes quoted in step 3 are from the delivery. A PDF file opens with a comment line that names the version of the PDF specification the file claims to follow: %PDF- fo

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-06-portable-deception
rm -rf /tmp/mdf-day06 && cp -R $REPO/challenges/day-06/$ID /tmp/mdf-day06
mkdir -p /tmp/mdf-day06/x && cd /tmp/mdf-day06/x
```

**Expected:** showed it.

### exploitation: 3. The solve path by hand (command 2)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what pdf.header_version means. The background in this step comes from the PDF specification, not from any file in the repo; only the bytes quoted in step 3 are from the delivery. A PDF file opens with a comment line that names the version of the PDF specification the file claims to follow: %PDF- fo

```bash
shasum -a 256 ../artifact/metadata-day-06-evidence.zip
unzip -o -q ../artifact/metadata-day-06-evidence.zip -d base
```

**Expected:** showed it.

### exploitation: 3. The solve path by hand (command 3)

Work on a copy, never in the saved attempt: Step 1. Check the delivery and unpack it. The SHA-256 must match the one in attempt.json (the table in section 2). No password is needed. Step 2. Understand what pdf.header_version means. The background in this step comes from the PDF specification, not from any file in the repo; only the bytes quoted in step 3 are from the delivery. A PDF file opens with a comment line that names the version of the PDF specification the file claims to follow: %PDF- fo

```bash
xxd -l 16 base/document-001.pdf
# 00000000: 2550 4446 2d31 2e34 0a25 e2e3 cfd3 0a31  %PDF-1.4.%.....1
head -n 1 base/document-001.pdf
# %PDF-1.4
```

**Expected:** showed it.

### analysis: 8. Reproduce offline

Every command below works on a copy under /tmp and makes no Game Master request. tools/preflight.py --replay needs the copy to sit under a day-NN// path so it can find the lane's solver (otherwise it stops with "is not under day-NN//: name the solver with --solver PATH"). To see the answer as it was before the judge accepted raw, ask the solver directly with the learned name hidden. HUNTRESS_CHALLENGES pointed at an empty folder hides the runtime ledger, and the mask (honoured only with HUNTRESS

```bash
REPO=~/huntress-ctf
ID=metadata-forensics-day-06-portable-deception
rm -rf /tmp/mdf-replay && mkdir -p /tmp/mdf-replay/day-06
cp -R $REPO/challenges/day-06/$ID /tmp/mdf-replay/day-06/
cd /tmp/mdf-replay

# Replay each mode against its key.json: "answered" 1, 1 and 2, "unsure" [], "equals_key" true, exit 0.
for m in "" /time_trial /mastery; do
  $REPO/.venv/bin/python $REPO/tools/preflight.py --replay /tmp/mdf-replay/day-06/$ID$m
done

# Does the solver cover the questions? "covered (pdf.header_version)" per id.
$REPO/.venv/bin/python $REPO/solvers/metadata-forensics/properties_strict.py --coverage day-06/$ID/mastery/attempt.json

# Every registered fact of the base delivery; look for "pdf.version = 1.4" under "## document-001.pdf".
$REPO/.venv/bin/python $REPO/solvers/metadata-forensics/properties_strict.py day-06/$ID/artifact/metadata-day-06-evidence.zip
```

**Expected:** output is the same unsure string the opener saved in the base's unsure.

### analysis: 8. Reproduce offline (command 2)

Every command below works on a copy under /tmp and makes no Game Master request. tools/preflight.py --replay needs the copy to sit under a day-NN// path so it can find the lane's solver (otherwise it stops with "is not under day-NN//: name the solver with --solver PATH"). To see the answer as it was before the judge accepted raw, ask the solver directly with the learned name hidden. HUNTRESS_CHALLENGES pointed at an empty folder hides the runtime ledger, and the mask (honoured only with HUNTRESS

```bash
mkdir -p /tmp/mdf-empty
cat > /tmp/mdf-replay/ask.py  {i.filename}": z.read(i) for i in z.infolist()}}
q = dict(att["questions"][0], qid=att["answer_ids"][0], answer_id=att["answer_ids"][0])
q["member"] = q["artifact"].split("-> ")[-1]
print(ps.solve_set([q], files, {"set": 1, "delivery_name": dname, "delivery": blob, "attempt": att}))
EOF
A=day-06/$ID
$REPO/.venv/bin/python -I ask.py $REPO/solvers/metadata-forensics/properties_strict.py \
  $A/attempt.json $A/artifact/metadata-day-06-evidence.zip
# {'d06-pdf-001-pdf-header-version': '1.4'}
HUNTRESS_CHALLENGES=/tmp/mdf-empty HUNTRESS_TESTING=1 HUNTRESS_LEDGER_MASK=metadata.format/pdf.header_version \
  $REPO/.venv/bin/python -I ask.py $REPO/solvers/metadata-forensics/properties_strict.py \
  $A/attempt.json $A/artifact/metadata-day-06-evidence.zip
# {'d06-pdf-001-pdf-header-version': '??{"k":"metadata.format/pdf.header_version","o":[["raw","1.4"]]}'}
```

**Expected:** output is the same unsure string the opener saved in the base's unsure.

## Lessons Learned

- The unjudged format cost one extra pass on the base, about 2 seconds. The first run.py pass could not
- The 17-second wait between the base and the Time Trial was the opener's clock order, not this lane. The
- The prompt promised impostors and second versions that never came. If a later variant delivers them,
- A question about the effective or catalog version is not registered (pdf.catalog_version,
- Look at /Version and the %%EOF count before answering any version question by hand. On our files

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-06/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
