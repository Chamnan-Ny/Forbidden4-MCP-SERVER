# Day 28 — Script Analysis — " Out of Order" (terraform-cloud-timeline)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB6646A99EE4C160`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-28/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base): Terraform HCL describes cloud resources, expressions, and dependencies that change over time. Assemble the timeline from resources, prior scripts, and relationship evidence — without planning or applying anything — and find the change that happened out of order. Delivered: one evidence.zip (base attempt 8e8aee63-…, one delivery, sha256 2c039db4…). It holds 179 members, every one an AES-encrypted zip entry opened with the password infected. The members are the whole cumulative corpus of the lane (PowerShell, JScript, Batch, VBScript, Python, Node, Bash, and the running series of polyglot-* host and language specimens). The only members the Day 28 questions newly name are the four Terraform plans: Questions. The base attempt has 1,703 questions / answer_ids (questions[] is aligned one-for-one with answer_ids[] by position). tools/qdiff.py against Day 27: 1,659 shared, 0 chan

## Concept

The Day 28 Script Analysis family added one new specimen language to the cumulative evidence.zip bundle: four Terraform HCL (.tf) polyglots. Everything else in the bundle was a re-ask of an earlier day's script on a fresh variant, played untouched by the shipped opener. The lane finished all three modes on Layer 1 (the no-model opener) with no agent action and no live-fix file written. Times are from result.json (solved_by.at) and docs/retro/day-28/review.md. The Day 28 first-blood/scoreboard table was not yet saved in docs/retro/day-28/ when this was written (the player pastes it after the day); the "behind the day's first" column in review.md is relative to *our own* first solve of the day

## Objective

Reproduce the documented solution for Day 28 — Script Analysis — " Out of Order" (terraform-cloud-timeline) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)

## Tools

python, file

## Phases

### analysis: 1. The task

Prompt (base): Terraform HCL describes cloud resources, expressions, and dependencies that change over time. Assemble the timeline from resources, prior scripts, and relationship evidence — without planning or applying anything — and find the change that happened out of order. Delivered: one evidence.zip (base attempt 8e8aee63-…, one delivery, sha256 2c039db4…). It holds 179 members, every one an AES-encrypted zip entry opened with the password infected. The members are the whole cumulative corp

Documented artifact:
polyglot-terraform_hcl-benign-utility.tf
polyglot-terraform_hcl-downloader.tf
polyglot-terraform_hcl-launcher.tf
polyglot-terraform_hcl-staged-chain.tf

### exploitation: 2. The solve path by hand

Every .tf carries the lane's standard v=3 tagged descriptor, twice over. Open the archive and read one: You get three lines of HCL: Two copies of the same payload: a tagged comment # HUNTRESS_ANALYSIS_V1:- and a bare copy inside locals { huntress_descriptor_ = "" }. The names the encoding; decode the payload to get a pipe-delimited plan: The four specimens use four tags: HEX (benign), B64 (downloader), HB64 = hex-of-base64 (launcher), FRAG = fragmented hex (staged-chain). Once decoded, every ask

```bash
cd challenges/day-28/script-analysis-day-28-terraform-cloud-timeline
.venv/bin/python -I -c '
import pyzipper
with pyzipper.AESZipFile("artifact/evidence.zip") as z:
    z.setpassword(b"infected")
    print(z.read("polyglot-terraform_hcl-benign-utility.tf").decode())
'
```

**Expected:** return_configuration.

### exploitation: 2. The solve path by hand (command 2)

Every .tf carries the lane's standard v=3 tagged descriptor, twice over. Open the archive and read one: You get three lines of HCL: Two copies of the same payload: a tagged comment # HUNTRESS_ANALYSIS_V1:- and a bare copy inside locals { huntress_descriptor_ = "" }. The names the encoding; decode the payload to get a pipe-delimited plan: The four specimens use four tags: HEX (benign), B64 (downloader), HB64 = hex-of-base64 (launcher), FRAG = fragmented hex (staged-chain). Once decoded, every ask

Documented artifact:
# HUNTRESS_ANALYSIS_V1:HEX-763d337c6c616e6775...2e7374616765
terraform { required_version = ">= 1.0" }
locals { huntress_descriptor_17aefda8 = "763d337c6c616e6775...2e7374616765" }
output "inert_analysis_17aefda8" { value = local.huntress_descriptor_17aefda8 }

**Expected:** return_configuration.

### exploitation: 2. The solve path by hand (command 3)

Every .tf carries the lane's standard v=3 tagged descriptor, twice over. Open the archive and read one: You get three lines of HCL: Two copies of the same payload: a tagged comment # HUNTRESS_ANALYSIS_V1:- and a bare copy inside locals { huntress_descriptor_ = "" }. The names the encoding; decode the payload to get a pipe-delimited plan: The four specimens use four tags: HEX (benign), B64 (downloader), HB64 = hex-of-base64 (launcher), FRAG = fragmented hex (staged-chain). Once decoded, every ask

```bash
.venv/bin/python -I -c '
import re
txt=open("members/polyglot-terraform_hcl-benign-utility.tf").read()
tag,p=re.search(r"HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-([A-Za-z0-9+/=]+)",txt).groups()
print(tag); print(bytes.fromhex(p).decode())   # tag=HEX
'
```

**Expected:** return_configuration.

### analysis: 7. Reproduce offline

Work on a copy — never run a tool in place on a saved attempt, as tools/run.py (even offline) rewrites files inside the attempt folder. Use .venv/bin/python throughout. The base probe that settled benign-utility-file-path is visible with: (The replay now shows file-path and the two stated_v3 keys as plain, not unsure, because the ledger already holds the names the base probe and the family prior learned on release morning.)

```bash
cd ~/huntress-ctf
BASE=challenges/day-28/script-analysis-day-28-terraform-cloud-timeline

# 1. Decode the four Terraform descriptors straight from the AES zip (password: <REDACTED_SECRET>
.venv/bin/python -I -c '
import pyzipper, re, base64
names=["benign-utility","downloader","launcher","staged-chain"]
with pyzipper.AESZipFile("'"$BASE"'/artifact/evidence.zip") as z:
    z.setpassword(b"infected")
    for n in names:
        txt=z.read(f"polyglot-terraform_hcl-{n}.tf").decode()
        tag,p=re.search(r"HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-([A-Za-z0-9+/=]+)",txt).groups()
        dec={"HEX":lambda:bytes.fromhex(p),
             "B64":lambda:base64.b64decode(p),
             "HB64":lambda:base64.b64decode(bytes.fromhex(p))}
        print(n, tag, dec.get(tag, lambda:b"(FRAG: use descriptor.py)")().decode(errors="replace")[:80])
'

# 2. See the one-copy / "not whole" verdict per member
for n in benign-utility downloader launcher staged-chain; do
  .venv/bin/python solvers/script-analysis/descriptor.py "$BASE/members/polyglot-terraform_hcl-$n.tf"
done

# 3. Replay the whole base solver on a COPY and compare to key.json
rm -rf /tmp/d28sa && mkdir -p /tmp/d28sa
cp -R "$BASE" /tmp/d28sa/base
.venv/bin/python tools/preflight.py --replay /tmp/d28sa/base \
    --solver solvers/script-analysis/analyze.py
#   -> answered 1703 / questions 1703, equals_key True, 0 missing, 0 unsure, 0 diffs
```

**Expected:** shows file-path and the two stated_v3 keys as plain, not unsure, because the ledger already holds the names the base probe and the family prior learned on release morning.

### analysis: 7. Reproduce offline (command 2)

Work on a copy — never run a tool in place on a saved attempt, as tools/run.py (even offline) rewrites files inside the attempt folder. Use .venv/bin/python throughout. The base probe that settled benign-utility-file-path is visible with: (The replay now shows file-path and the two stated_v3 keys as plain, not unsure, because the ledger already holds the names the base probe and the family prior learned on release morning.)

```bash
.venv/bin/python -I -c '
import json
for l in open("'"$BASE"'/verdicts.jsonl"):
    r=json.loads(l)
    if r.get("kind")=="probe": print(r["result"], r["ids"])
'
# -> CORRECT ['polyglot-terraform_hcl-benign-utility-file-path']
```

**Expected:** shows file-path and the two stated_v3 keys as plain, not unsure, because the ledger already holds the names the base probe and the family prior learned on release morning.

## Lessons Learned

- There was no dead end this morning. drift.md showed changed=0, gaps.json bad=[], and
- The thing to check first next time is exactly the HCL locals { x = "…" } idiom: a one-line
- Look-ahead vs. reality: the Day 28 prediction expected the composite field words

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-28/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-28/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
