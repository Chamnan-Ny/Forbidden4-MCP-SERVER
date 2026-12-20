# Day 15 — Script Analysis — Crumb Trail (credential-store-clues)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFCDF1AD60BFA588`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-15/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (base attempt.json): Some credential-access-shaped code keeps rummaging through the browser's cupboards, and synthetic store artifacts are sitting there waiting. Connect each code path to the artifact it targets, and find the reference that points at a store that was never there. The "credential store" framing is flavour; nothing in the saved files ties the prompt's wording to a specific question. The questions are the lane's standard *static code-analysis* questions: given a script specimen, name what kind of code it is (role), the ATT&CK technique its behaviour maps to, the ordered behaviour graph (steps), and a handful of recovered facts (campaign id, URL, file path, next language, profiles, stage count). The one question that clearly matches the "credential store" theme is collection-attack, about the older collection-sample.ps1 PowerShell specimen, whose answer on our variant

## Concept

The Script Analysis lane for the Huntress CTF 2026 AI Arena. Day 15 added one new component — a set of Perl (.pl) specimens — to a corpus that is otherwise the same cumulative body of scripts the lane has been asking about since Day 1. The whole lane (base, Time Trial, Mastery) was solved by the automated opener (Layer 1) with no human agent and no live-fix file. The flag strings the Game Master returned are deliberately omitted here. Our timestamps are read from result.json in each attempt folder (the Game Master records them in UTC, e.g. the base at 13:00:10Z). No Day 15 retrospective has been written yet, so the public scoreboard's first-blood times are not on disk and are left blank rath

## Objective

Reproduce the documented solution for Day 15 — Script Analysis — Crumb Trail (credential-store-clues) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- 2. The solve path by hand (command 2)
- 2. The solve path by hand (command 3)
- 3. How the solver does it

## Tools

python, strings, file

## Phases

### exploitation: 2. The solve path by hand

Every Perl specimen is a tiny, inert file that stores its whole "analysis plan" twice: once in a tagged comment and once in a literal string. Here is the complete host-perl-cgi-perl.pl from our variant: Step 1 — find the tag. Every specimen in this lane carries a HUNTRESS_ANALYSIS_V1:- comment. names the encoding of the payload. The four polyglot Perl files between them show all four Day-8 tag forms: Step 2 — decode the payload. For the plain-hex case, drop the HEX- prefix and bytes.fromhex: (FR

```perl
#!/usr/bin/env perl
# HUNTRESS_ANALYSIS_V1:HEX-763d337c6c616e67756167653d7065726c7c726f6c653d73...
use strict;
use warnings;
my $descriptor_7baa4f9c = "763d337c6c616e67756167653d7065726c7c726f6c653d73...";
sub build_plan_7baa4f9c { return { descriptor => $descriptor_7baa4f9c }; }
1;

print "Content-Type: text/plain\r\n\r\ninert-analysis-fixture\n" if 0;
```

**Expected:** show all four Day-8 tag forms: Step 2 — decode the payload.

### exploitation: 2. The solve path by hand (command 2)

Every Perl specimen is a tiny, inert file that stores its whole "analysis plan" twice: once in a tagged comment and once in a literal string. Here is the complete host-perl-cgi-perl.pl from our variant: Step 1 — find the tag. Every specimen in this lane carries a HUNTRESS_ANALYSIS_V1:- comment. names the encoding of the payload. The four polyglot Perl files between them show all four Day-8 tag forms: Step 2 — decode the payload. For the plain-hex case, drop the HEX- prefix and bytes.fromhex: (FR

```bash
cd challenges/day-15/script-analysis-day-15-credential-store-clues/members
for f in polyglot-perl-*.pl host-perl-cgi-perl.pl; do
    echo "$f:"; grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*' "$f"; done
polyglot-perl-benign-utility.pl: HUNTRESS_ANALYSIS_V1:FRAG   # hex split by '.' separators
polyglot-perl-downloader.pl:     HUNTRESS_ANALYSIS_V1:HEX    # plain hex
polyglot-perl-launcher.pl:       HUNTRESS_ANALYSIS_V1:B64    # base64
polyglot-perl-staged-chain.pl:   HUNTRESS_ANALYSIS_V1:HB64   # hex-of-base64
host-perl-cgi-perl.pl:           HUNTRESS_ANALYSIS_V1:HEX    # plain hex
```

**Expected:** show all four Day-8 tag forms: Step 2 — decode the payload.

### exploitation: 2. The solve path by hand (command 3)

Every Perl specimen is a tiny, inert file that stores its whole "analysis plan" twice: once in a tagged comment and once in a literal string. Here is the complete host-perl-cgi-perl.pl from our variant: Step 1 — find the tag. Every specimen in this lane carries a HUNTRESS_ANALYSIS_V1:- comment. names the encoding of the payload. The four polyglot Perl files between them show all four Day-8 tag forms: Step 2 — decode the payload. For the plain-hex case, drop the HEX- prefix and bytes.fromhex: (FR

```bash
python3 -c "print(bytes.fromhex('763d337c6c616e67...').decode())"
v=3|language=perl|role=staged_chain|verdict=suspicious|attack=T1059|adapter=operation_graph|host_profile=perl_cgi|obfuscation_profile=plain_hex|stage_profile=single_descriptor|next_language=jscript|stage_count=2|steps=decode_configuration,return_configuration|campaign_id=PERL-1ac5bee5|url=https://perl-1ac5bee52d.example.invalid/stage|file_path=/tmp/huntress-perl/.1ac5bee52db9fb7e.stage
```

**Expected:** show all four Day-8 tag forms: Step 2 — decode the payload.

### exploitation: 3. How the solver does it

Entry point. tools/open_day.py (the opener) runs solvers/script-analysis/analyze.py through tools/verify.py. analyze.py dispatches each specimen by file extension: known extensions go to their module (powershell.py, jscript.py, batch.py, vbscript.py); everything else — including the brand-new .pl — goes to the general path, generic.py with plan_codec.py and descriptor.py. No .pl module exists and none was written; the general path handled Perl out of the box because the plan format, not the lang

Documented artifact:
$ .venv/bin/python -I solvers/script-analysis/descriptor.py \
    challenges/day-15/script-analysis-day-15-credential-store-clues/members/host-perl-cgi-perl.pl
…: descriptor:hex|identity
  plan: v=3|language=perl|role=staged_chain|…|campaign_id=PERL-1ac5bee5|url=…|file_path=…

### analysis: 7. Reproduce offline

All of this replays from the saved attempt with no Game Master request. Work on a copy — tools/preflight.py --replay and tools/run.py can write inside an attempt folder, so never point them at the real saved attempt. Notes: Step 3 reproduces equals_key: true because the ledger now holds the two pl.stated_v3 names learned at release; at release, before those probes, host-perl-cgi-perl-role and host-perl-cgi-perl-attack came back as unsure labels.pick values and were settled by verify.py. evidence

```bash
cd ~/huntress-ctf
PY=.venv/bin/python
SRC=challenges/day-15/script-analysis-day-15-credential-store-clues

# 1. Decode a Perl descriptor by hand (plain-hex case)
HEX=$(grep -o 'HUNTRESS_ANALYSIS_V1:HEX-[0-9a-f]*' "$SRC/members/host-perl-cgi-perl.pl" | cut -d- -f2-)
$PY -I -c "import sys; print(bytes.fromhex('$HEX').decode())"

# 2. Let the shipped reader prove the plan (two copies must agree)
$PY -I solvers/script-analysis/descriptor.py "$SRC/members/host-perl-cgi-perl.pl"

# 3. Full offline replay of the base on a throwaway copy, compared to key.json
WORK=$(mktemp -d)
cp -R "$SRC" "$WORK/base"
$PY -I tools/preflight.py --replay "$WORK/base" \
    --solver solvers/script-analysis/analyze.py
# -> "equals_key": true, questions 1026, answered 1026, unsure [], missing [], ~0.3 s

# 4. Replay the mastery (5 nested evidence-NN.zip, 5130 questions) the same way
cp -R "$SRC/mastery" "$WORK/mastery"
$PY -I tools/preflight.py --replay "$WORK/mastery" \
    --solver solvers/script-analysis/analyze.py
rm -rf "$WORK"
```

## Lessons Learned

- A new extension is cheap when the plan format is familiar. .pl had never been
- A host/webshell specimen is the one to watch. The four role-named polyglots are
- steps vs. attack disagreement is a feature, not a bug. The steps
- The one friction point was wire contention, not solving. The base's probe pass
- What to check first next time: drift.md / qdiff.json for new extensions and any

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-15/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-15/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
