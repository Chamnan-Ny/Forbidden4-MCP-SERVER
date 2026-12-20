# Lost in Translation (Day 8, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3CF54FB8EA8E47FC`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-08/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, the same for all three modes: The same indicators show up in every language the campaign speaks, each with its own quoting, escaping, and encoding accent. Normalize them to their exact form and find the one that doesn't match its siblings. No question asks for "the one that doesn't match" as an answer of its own. In every saved variant (the base, the Time Trial and the five Mastery sets) the descriptor in the comment and the descriptor in the string literal of each new specimen are the same text, so whatever mismatch the prompt hints at is not between those two copies, and no answer depended on finding it. What is delivered. The base and the Time Trial each deliver one evidence.zip (base SHA-256 82856ed6…9f8548fe, Time Trial 6fb4065f…34dd0e79; both variant-specific). The zip itself is not encrypted, but every member is AES-encrypted with the password infected. It holds 75 mem

## Concept

Seventy-four inert script specimens in nine file types, 615 questions. Day 8 added twelve specimens that carry their whole analysis plan in one tagged descriptor (HUNTRESS_ANALYSIS_V1:-): eight PHP files and four "host" files (a WSF with JScript, a WSF with mixed VBScript and JScript, an HTA with JScript, and a PHP webshell). It also added two more "advanced Bash syntax" fixtures in the Day 7 style. Every answer for the new specimens is a field of the decoded descriptor, written as the judge wants it. Nothing has to run and no name had to be learned from the judge. Notes on the table: The base time is the at stamp of the CORRECT row in the base verdicts.jsonl (1791464463.87, which is 09:01:0

## Objective

Reproduce the documented solution for Lost in Translation (Day 8, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, file

## Phases

### exploitation: 3. The solve path by hand

The older specimens are solved as on Days 1 to 7 (see the earlier write-ups in writeups/day-0N/script-analysis.md). This section covers the Day 8 additions. Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can: Step 2: find the descriptor. Each new specimen is a short, harmless file. Line 2 is a comment holding the descriptor, and a string literal named descriptor_ holds the same payload again. From polyglot-php-stager.php (the payload is short

```bash
mkdir -p /tmp/sa8 && cd /tmp/sa8
7zz x -pinfected -y /path/to/copy/artifact/evidence.zip
ls | wc -l        # 75
```

**Expected:** returns "executed" => false.

### exploitation: 3. The solve path by hand (command 2)

The older specimens are solved as on Days 1 to 7 (see the earlier write-ups in writeups/day-0N/script-analysis.md). This section covers the Day 8 additions. Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can: Step 2: find the descriptor. Each new specimen is a short, harmless file. Line 2 is a comment holding the descriptor, and a string literal named descriptor_ holds the same payload again. From polyglot-php-stager.php (the payload is short

```php
$descriptor_c5a27004];
unset($plan_c5a27004);
```

**Expected:** returns "executed" => false.

### exploitation: 3. The solve path by hand (command 3)

The older specimens are solved as on Days 1 to 7 (see the earlier write-ups in writeups/day-0N/script-analysis.md). This section covers the Day 8 additions. Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can: Step 2: find the descriptor. Each new specimen is a short, harmless file. Line 2 is a comment holding the descriptor, and a string literal named descriptor_ holds the same payload again. From polyglot-php-stager.php (the payload is short

```bash
grep -o 'HUNTRESS_ANALYSIS_V1:B64-[A-Za-z0-9+/=]*'  polyglot-php-stager.php     | cut -d- -f2- | base64 -d
grep -o 'HUNTRESS_ANALYSIS_V1:HEX-[0-9a-f]*'        polyglot-php-uploader.php   | cut -d- -f2- | xxd -r -p
grep -o 'HUNTRESS_ANALYSIS_V1:HB64-[0-9a-f]*'       polyglot-php-dropper.php    | cut -d- -f2- | xxd -r -p | base64 -d
grep -o 'HUNTRESS_ANALYSIS_V1:FRAG-[0-9a-f.]*'      polyglot-php-downloader.php | cut -d- -f2- | tr -d . | xxd -r -p | tr '|' '\n'
```

**Expected:** returns "executed" => false.

### analysis: 8. Reproduce offline

Never run a tool in place on a saved attempt. Copy it first. The commands below keep the repo's day-08// layout in the copy (a flat copy of one attempt folder replayed the same when tested). preflight.py --replay makes no Game Master request and wrote nothing into the copy when these commands were tested. Each prints a JSON summary. When this was tested, all three showed "missing": [], "unsure": [], "equals_key": true and "diffs": {}, with answered 615, 615 and 3075, in 0.25 to 0.26 s, 0.26 s an

```bash
REPO=~/huntress-ctf
PY=$REPO/.venv/bin/python
W=$(mktemp -d)/day-08
mkdir -p "$W"
cp -R "$REPO/challenges/day-08/script-analysis-day-08-cross-language-iocs" "$W/"
A="$W/script-analysis-day-08-cross-language-iocs"

# The base, the Time Trial and the Mastery, each compared with its key.json
$PY $REPO/tools/preflight.py --replay "$A"            --solver $REPO/solvers/script-analysis/analyze.py
$PY $REPO/tools/preflight.py --replay "$A/time_trial" --solver $REPO/solvers/script-analysis/analyze.py
$PY $REPO/tools/preflight.py --replay "$A/mastery"    --solver $REPO/solvers/script-analysis/analyze.py
```

**Expected:** showed "missing": [], "unsure": [], "equals_key": true and "diffs": {}, with answered 615, 615 and 3075, in 0.

### analysis: 8. Reproduce offline (command 2)

Never run a tool in place on a saved attempt. Copy it first. The commands below keep the repo's day-08// layout in the copy (a flat copy of one attempt folder replayed the same when tested). preflight.py --replay makes no Game Master request and wrote nothing into the copy when these commands were tested. Each prints a JSON summary. When this was tested, all three showed "missing": [], "unsure": [], "equals_key": true and "diffs": {}, with answered 615, 615 and 3075, in 0.25 to 0.26 s, 0.26 s an

```bash
mkdir -p "$W/members" && cd "$W/members"
7zz x -pinfected -y "$A/artifact/evidence.zip" >/dev/null
$PY -I $REPO/solvers/script-analysis/shapes_php.py polyglot-php-*.php host-*-*-*.*
```

**Expected:** showed "missing": [], "unsure": [], "equals_key": true and "diffs": {}, with answered 615, 615 and 3075, in 0.

## Lessons Learned

- The new format beat both shipped plan readers. plan_codec.py and
- Extension is not container. The WSF and HTA host files had .js and
- The armed gate cannot see a live fix. Layer 1's gate runs the armed
- Most of the lane's delay was not the solver. The base was CORRECT at
- A flagged risk that did not show. At 09:01:34 the complex racer raised
- Known edges of shapes_php.py (from the racer's fuzz, none seen live):
- What to check first next time: (1) the triage lines for NO PLAN

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-08/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-08/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
