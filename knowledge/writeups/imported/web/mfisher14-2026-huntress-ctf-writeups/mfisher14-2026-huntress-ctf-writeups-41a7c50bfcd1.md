# Day 29 - Script Analysis: "Make It Make Sense" (makefile-variant-diff)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7194CADB832D944F`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-29/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

The lane delivers a single evidence.zip (under artifact/) that accumulates every specimen the lane has ever used. Day 29's listing holds 183 members; 179 are carried over from Day 28 (74 of them re-sized by the fresh variant) and four are new: Each .mk is a tiny, syntactically valid Makefile (a .PHONY target whose recipe is the no-op @:) that carries a Huntress analysis descriptor in two places: a tagged comment and a Make variable assignment. The "variant diff" framing is that the four files share one template and differ only in the modeled role, so the questions ask you to classify each one and recover the fields of its descriptor. The 44 new ids are polyglot-makefile--. Grouped by field (from drift.md): Note the asymmetry: the benign specimen is asked for file-path but not url; the other three are asked for url but not file-path. That matches the descriptors - the benign plan's url is

## Concept

Lane: script-analysis. Day 29's new component is four GNU Makefile (.mk) polyglot specimens carrying a tagged analysis descriptor. The lane is cumulative: the day re-asks every earlier script on a fresh variant and adds 44 new question ids for the four .mk files on top of the 1,703 ids shared with Day 28. Everything was banked by the shipped armed solver through its general (descriptor) path; no live-fix file was written and no agent action was needed. Solve times are the Game Master's own (result.json solved_by.at, converted to Eastern). The opener's first successful listing poll returned the day's challenges at 09:09:53 (day.json listed_at); it had relaunched and found nothing on its earli

## Objective

Reproduce the documented solution for Day 29 - Script Analysis: "Make It Make Sense" (makefile-variant-diff) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The task
- Find the descriptor
- Decode the payload
- Decode the payload (command 2)

## Tools

python, file

## Phases

### analysis: 1. The task

The lane delivers a single evidence.zip (under artifact/) that accumulates every specimen the lane has ever used. Day 29's listing holds 183 members; 179 are carried over from Day 28 (74 of them re-sized by the fresh variant) and four are new: Each .mk is a tiny, syntactically valid Makefile (a .PHONY target whose recipe is the no-op @:) that carries a Huntress analysis descriptor in two places: a tagged comment and a Make variable assignment. The "variant diff" framing is that the four files sh

Documented artifact:
polyglot-makefile-benign-utility.mk
polyglot-makefile-downloader.mk
polyglot-makefile-launcher.mk
polyglot-makefile-staged-chain.mk

### analysis: Find the descriptor

Every .mk is a text polyglot. Open one and the two descriptor copies are obvious: The first line is a Make comment of the form HUNTRESS_ANALYSIS_V1:-; the second is a Make variable (NAME := value) holding the same payload. The payload is the same in both, which is what lets the solver treat the plan as proven "whole" rather than as a single, possibly-truncated copy.

Documented artifact:
# HUNTRESS_ANALYSIS_V1:B64-dj0zfGxhbmd1YWdlPW1ha2VmaWxlfHJvbGU9YmVuaWduX3V0aWxpdHl8...
HUNTRESS_DESCRIPTOR_ed9a3c7a := dj0zfGxhbmd1YWdlPW1ha2VmaWxlfHJvbGU9YmVuaWduX3V0aWxpdHl8...
.PHONY: analyze-ed9a3c7a
analyze-ed9a3c7a:
	@:

### exploitation: Decode the payload

The word names the encoding. The four Day 29 specimens deliberately use four different tags so the variant-diff exercises the decoder: Decoding the benign payload by hand (values below are variant-specific): gives a version-3 pipe-delimited plan (benign-utility, variant-specific): The other three decode the same way after stripping their tag's layer. The launcher's FRAG payload is hex with . between fragments: which yields (launcher, variant-specific): The downloader (HB64) decodes to role=downl

```bash
python3 -c '
import base64
p="dj0zfGxhbmd1YWdlPW1ha2VmaWxlfHJvbGU9YmVuaWduX3V0aWxpdHl8..."  # the B64- payload
print(base64.b64decode(p).decode())'
```

**Expected:** return_configuration, next_language=vbscript, stage_count=2.

### exploitation: Decode the payload (command 2)

The word names the encoding. The four Day 29 specimens deliberately use four different tags so the variant-diff exercises the decoder: Decoding the benign payload by hand (values below are variant-specific): gives a version-3 pipe-delimited plan (benign-utility, variant-specific): The other three decode the same way after stripping their tag's layer. The launcher's FRAG payload is hex with . between fragments: which yields (launcher, variant-specific): The downloader (HB64) decodes to role=downl

Documented artifact:
v=3|language=makefile|role=benign_utility|verdict=benign|attack=none|adapter=local_parser|
host_profile=standalone|obfuscation_profile=base64|stage_profile=two_stage_download_execute|
next_language=powershell|stage_count=2|steps=acquire_remote,dispatch_process|
campaign_id=MAKEFILE-7a4f48ec|url=https://makefile-7a4f48ecdc.example.invalid/stage|
file_path=/tmp/huntress-makefile/.7a4f48ecdc033672.stage

**Expected:** return_configuration, next_language=vbscript, stage_count=2.

### exploitation: Decode the payload (command 3)

The word names the encoding. The four Day 29 specimens deliberately use four different tags so the variant-diff exercises the decoder: Decoding the benign payload by hand (values below are variant-specific): gives a version-3 pipe-delimited plan (benign-utility, variant-specific): The other three decode the same way after stripping their tag's layer. The launcher's FRAG payload is hex with . between fragments: which yields (launcher, variant-specific): The downloader (HB64) decodes to role=downl

```bash
python3 -c '
pay="763d337c6c616e6775616765.3d6d616b6566696c657c726f. ..."  # the FRAG- payload
print(bytes.fromhex(pay.replace(".","")).decode())'
```

**Expected:** return_configuration, next_language=vbscript, stage_count=2.

### exploitation: 3. How the solver does it

The lane dispatcher is solvers/script-analysis/analyze.py. It routes a specimen to a language module by file extension (.ps1->powershell.py, .js->jscript.py, .bat->batch.py, .vbs->vbscript.py, .sh->lang_sh.py, ...). There is no .mk module, so each Makefile goes to the general path: generic.py, which recovers the plan from the file's literals, and descriptor.py, which reads the tagged HUNTRESS_ANALYSIS_V1 comment and the HUNTRESS_DESCRIPTOR_* literal. descriptor.py does the whole-or-nothing read:

```bash
.venv/bin/python -I solvers/script-analysis/descriptor.py \
  challenges/day-29/script-analysis-day-29-makefile-variant-diff/members/polyglot-makefile-launcher.mk
# -> descriptor:hex|identity
#    plan: v=3|language=makefile|role=launcher|...
```

### analysis: 7. Reproduce offline

All of this replays from the saved attempt with no Game Master request. Work on a copy so nothing in the saved attempt folder is touched (tools/run.py and in-place replays can rewrite files inside an attempt dir). Decode a descriptor by hand (benign-utility, B64): Confirm the solver's own read of one specimen: Replay the whole base attempt offline on a copy and check it equals the key (makes no request): The Time Trial and Mastery saved attempts replay the same way (point --replay at .../time_tr

```bash
cd ~/huntress-ctf
.venv/bin/python -I - <<'PY'
import base64, re, pathlib
d = pathlib.Path("challenges/day-29/script-analysis-day-29-makefile-variant-diff/members")
for f in ["polyglot-makefile-benign-utility.mk", "polyglot-makefile-downloader.mk",
          "polyglot-makefile-launcher.mk", "polyglot-makefile-staged-chain.mk"]:
    t = d.joinpath(f).read_text()
    tag, pay = re.search(r"HUNTRESS_ANALYSIS_V1:([A-Z0-9]+)-([A-Za-z0-9+/=.]+)", t).groups()
    if tag == "B64":   dec = base64.b64decode(pay).decode()
    elif tag == "HEX": dec = bytes.fromhex(pay).decode()
    elif tag == "HB64":dec = base64.b64decode(bytes.fromhex(pay)).decode()
    elif tag == "FRAG":dec = bytes.fromhex(pay.replace(".", "")).decode()
    print(f, "TAG="+tag); print(dec); print()
PY
```

### analysis: 7. Reproduce offline (command 2)

All of this replays from the saved attempt with no Game Master request. Work on a copy so nothing in the saved attempt folder is touched (tools/run.py and in-place replays can rewrite files inside an attempt dir). Decode a descriptor by hand (benign-utility, B64): Confirm the solver's own read of one specimen: Replay the whole base attempt offline on a copy and check it equals the key (makes no request): The Time Trial and Mastery saved attempts replay the same way (point --replay at .../time_tr

```bash
.venv/bin/python -I solvers/script-analysis/descriptor.py \
  challenges/day-29/script-analysis-day-29-makefile-variant-diff/members/polyglot-makefile-staged-chain.mk
```

### analysis: 7. Reproduce offline (command 3)

All of this replays from the saved attempt with no Game Master request. Work on a copy so nothing in the saved attempt folder is touched (tools/run.py and in-place replays can rewrite files inside an attempt dir). Decode a descriptor by hand (benign-utility, B64): Confirm the solver's own read of one specimen: Replay the whole base attempt offline on a copy and check it equals the key (makes no request): The Time Trial and Mastery saved attempts replay the same way (point --replay at .../time_tr

```bash
rm -rf /tmp/d29sa && mkdir -p /tmp/d29sa
cp -R challenges/day-29/script-analysis-day-29-makefile-variant-diff /tmp/d29sa/base
.venv/bin/python -I tools/preflight.py --replay /tmp/d29sa/base \
  --solver solvers/script-analysis/analyze.py
# -> answered 1747 / 1747, equals_key True, diffs 0, missing 0, unsure 0, ~0.5 s
```

## Lessons Learned

- The .mk extension is new, but the descriptor format is not. The shipped descriptor.py
- The only thing a never-judged extension normally costs is one base probe per stated_v3

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-29/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-29/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
