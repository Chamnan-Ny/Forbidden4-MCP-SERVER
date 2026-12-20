# Day 24 — Script Analysis — "Web of Lies" (script-analysis-day-24-jsp-webshell-source)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A720972151A18B0`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-24/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base): This JSP source is shaped like a webshell: it reads requests and stages server-side work. Recover the order of requests and stages, then separate the inert fixture behavior from the lines that would be real execution primitives in the wild. Delivered: one evidence.zip (our base variant: 144,836 bytes, SHA-256 6239594b109301fa09b96af0ff3665ae13f262447f08b0d5129178aacd3c712f) holding 161 script specimens across .sh .py .js .vbs .php .mjs .cmd .lua .pl .rb .gs .csx .groovy .jsp .bat .mof .ts .au3 .applescript .proj .ahk .yml .nsi .gd .ps1. The base attempt had 1,516 questions, one answer_id per question, aligned by position. Every specimen is an *inert analysis fixture*: it does nothing when run, it just encodes a "plan" that the questions ask you to recover. The questions are not free-text — each has an answer_format the judge checks. Grouped by shape (base variant): By ques

## Concept

The day's new material was a family of JSP web-shell source files. Script Analysis is a *cumulative* lane: one evidence.zip that re-asks every earlier day's specimens on a fresh variant and adds the day's new ones, so the Day 24 base asks 161 specimens across 25 file extensions with the five new .jsp files on top. (The delivery's members/ directory holds 162 files; the extra one, invoke-python-stage.ps1, is a decoy no question names.) All three modes closed CORRECT. Our times are the Game Master's own (result.json solved_by.at), relative to the 09:00:00 Eastern release. The scoreboard column and the "we were +…" gaps are from docs/retro/day-24/first-bloods.md: Team E took first blood on all

## Objective

Reproduce the documented solution for Day 24 — Script Analysis — "Web of Lies" (script-analysis-day-24-jsp-webshell-source) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand (the new `.jsp` component)
- 2. The solve path by hand (the new `.jsp` component) (command 2)
- 2. The solve path by hand (the new `.jsp` component) (command 3)
- 4. Time Trial and Mastery

## Tools

python, strings, file

## Phases

### exploitation: 2. The solve path by hand (the new `.jsp` component)

A .jsp specimen is a *version-3 descriptor host*: the same shape the lane has used since Day 8 for polyglot PHP/JS/VBS hosts. The plan lives twice in the file — once in a tagged comment, once in a bare string literal — and the answers are just the plan's own key=value fields. Here is host-jsp-webshell-jsp.jsp in full: Step 1 — find the tag and decode it. The marker HUNTRESS_ANALYSIS_V1:- names the encoding. For this host is B64: which prints the plan, one field per line (our variant): (The campa

Documented artifact:

**Fallback:** If the two copies disagreed, or a copy were cut/decorated, you would answer nothing rather than guess.

### exploitation: 2. The solve path by hand (the new `.jsp` component) (command 2)

A .jsp specimen is a *version-3 descriptor host*: the same shape the lane has used since Day 8 for polyglot PHP/JS/VBS hosts. The plan lives twice in the file — once in a tagged comment, once in a bare string literal — and the answers are just the plan's own key=value fields. Here is host-jsp-webshell-jsp.jsp in full: Step 1 — find the tag and decode it. The marker HUNTRESS_ANALYSIS_V1:- names the encoding. For this host is B64: which prints the plan, one field per line (our variant): (The campa

```bash
cd challenges/day-24/script-analysis-day-24-jsp-webshell-source/members
# pull the payload after "B64-" and base64-decode it
sed -n 's#.*B64-\([A-Za-z0-9+/=]*\).*#\1#p' host-jsp-webshell-jsp.jsp | base64 -d | tr '|' '\n'
```

**Fallback:** If the two copies disagreed, or a copy were cut/decorated, you would answer nothing rather than guess.

### exploitation: 2. The solve path by hand (the new `.jsp` component) (command 3)

A .jsp specimen is a *version-3 descriptor host*: the same shape the lane has used since Day 8 for polyglot PHP/JS/VBS hosts. The plan lives twice in the file — once in a tagged comment, once in a bare string literal — and the answers are just the plan's own key=value fields. Here is host-jsp-webshell-jsp.jsp in full: Step 1 — find the tag and decode it. The marker HUNTRESS_ANALYSIS_V1:- names the encoding. For this host is B64: which prints the plan, one field per line (our variant): (The campa

Documented artifact:
v=3
language=jsp
role=staged_chain
verdict=suspicious
attack=T1059
adapter=operation_graph
host_profile=jsp_webshell
obfuscation_profile=base64
stage_profile=two_stage_download_execute
next_language=jscript
stage_count=2
steps=acquire_remote,dispatch_process
campaign_id=JSP-0f2508fa
url=https://jsp-0f2508fafa.example.invalid/stage
file_path=/tmp/huntress-jsp/.0f2508fafaf4677d.stage

**Fallback:** If the two copies disagreed, or a copy were cut/decorated, you would answer nothing rather than guess.

### analysis: 4. Time Trial and Mastery

What changes between variants. The campaign ids, urls, file paths, base64 bytes and even the chosen encoding tag are re-randomized every variant; the field names and the label vocabulary are stable. Each variant is an independently randomized full board, and the base and the timed variants are not the same shape question-for-question — the base has 1,516 questions, this Time Trial variant 1,560, and the two differ in which fields each specimen is asked, not merely by a block of extra questions.

Documented artifact:
batch-de6e35-style  fan_out|goto_dispatch|delayed
batch-89897a-style  single|call_subroutine|for_indirect
batch-c22cb1-style  diamond|call_subroutine|for_indirect
batch-8559a1-style  fan_out|call_subroutine|delayed
batch-88beba-style  diamond|goto_dispatch|for_indirect
batch-bc9a45-style  same_language|direct|percent
batch-d22783-style  fan_out|call_subroutine|for_indirect
batch-41b336-style  same_language|call_subroutine|percent
batch-460b31-style  fallback_retry|direct|delayed

### analysis: 7. Reproduce offline

Work on a copy — tools/run.py/replay rewrite files inside an attempt folder, so never run them in place on the saved evidence. The saved artifact/evidence.zip is an encrypted zip (every member carries the encryption flag); the password is infected. The saved attempt folders already carry an extracted members/ directory of plaintext specimens (what step 1 and step 5 read), so no decryption is needed to replay; to extract the raw zip yourself use pyzipper (in .venv) with infected.

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
BASE=challenges/day-24/script-analysis-day-24-jsp-webshell-source
SOLVER=solvers/script-analysis/analyze.py
# a /tmp copy is outside the repo's day-NN// tree, so --solver is required there

# 1) Decode the JSP host descriptor by hand (no copy needed, read-only):
cd "$BASE/members"
sed -n 's#.*B64-\([A-Za-z0-9+/=]*\).*#\1#p' host-jsp-webshell-jsp.jsp | base64 -d | tr '|' '\n'
cd ~/huntress-ctf

# 2) Replay the whole base against its saved key (makes NO Game Master request):
cp -R "$BASE" /tmp/d24-sa-base
$PY tools/preflight.py --replay /tmp/d24-sa-base --solver "$SOLVER"
#   -> questions:1516 answered:1516 missing:0 unsure:0 equals_key:True  (~0.8 s)

# 3) Replay the Time Trial variant (shows the 9 batch-style composites answered plain by day_patch.py):
cp -R "$BASE/time_trial" /tmp/d24-sa-tt
$PY tools/preflight.py --replay /tmp/d24-sa-tt --solver "$SOLVER"

# 4) Replay the Mastery (8 sets x 1,560):
cp -R "$BASE/mastery" /tmp/d24-sa-mastery
$PY tools/preflight.py --replay /tmp/d24-sa-mastery --solver "$SOLVER"

# 5) Spot-check the expansion reader against the judged Time Trial values:
$PY - <<'PYEOF'
import sys; sys.path[:0]=["solvers/script-analysis","solvers/common"]
import day23_fold
mem="challenges/day-24/script-analysis-day-24-jsp-webshell-source/time_trial/members"
want={"de6e35":"delayed","89897a":"for_indirect","c22cb1":"for_indirect",
      "8559a1":"delayed","88beba":"for_indirect","bc9a45":"percent"}
import os
for stem,w in want.items():
    fn=os.path.join(mem,stem+".cmd")
    if not os.path.exists(fn): fn=os.path.join(mem,stem+".bat")
    got=day23_fold._batch_shape(open(fn,encoding="utf-8",errors="replace").read())
    print(f"{stem}: _batch_shape={got!r}  want={w!r}  {'OK' if got==w else 'MISMATCH'}")
PYEOF
```

## Lessons Learned

- The new component was *not* the gap. The .jsp host looked like the day's problem but the general path
- A candidate pick cannot open a clock gate. day23_fold.py was right to ship the expansion label unsure
- The fix is a live day_patch.py, not an edit to a shipped solver. solvers/script-analysis/day_patch.py
- No-deadline regular attempts are forgiving but slow. Because the Time Trial had no deadline, probing on
- What to check first next time: (a) run drift.md — here it confirmed 0 shared ids changed and the only

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-24/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-24/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
