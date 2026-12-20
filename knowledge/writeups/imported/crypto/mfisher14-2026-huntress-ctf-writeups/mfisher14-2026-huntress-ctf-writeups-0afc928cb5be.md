# Bind Over Matter (Day 10, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1EB0C3DB645D2373`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-10/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt is the same for all three modes: A MOF file declares classes, namespaces, filters, and consumers, but only some bindings actually tie them together. Reconstruct the persistence intent, separate the operational relationships from the decoys, and name the subscription that would really survive a reboot. The prompt does not match the files. None of the four MOF specimens, in any of the four saved variants, declares a filter, a consumer or a binding: grep -l -i -E 'EventFilter|EventConsumer|FilterToConsumer' over every member finds nothing. No question asks for a subscription name. The MOF questions are the eleven plan-field questions that Days 8 and 9 asked of every descriptor specimen, and each one is answered from that specimen's own plan (section 3). What is delivered. The base and the Time Trial each deliver one evidence.zip. The base copy is 85,552 bytes, SHA-256 c21e43b3…f7

## Concept

Eighty-eight inert script specimens in eleven file types, 753 questions. Day 10 added four WMI MOF files (.mof) that carry their whole analysis plan in a tagged descriptor, the form Day 8 introduced. It also added two more "advanced Bash syntax" fixtures: a here-string and a heredoc. The shipped solver read all of it with no new file. Nothing was probed, nothing was rejected, and each mode was closed with one submission. Layer 1, the no-model opener, closed all three modes within 10 seconds of the release. Notes on the table: Our times are the Game Master's stamps in each result.json (solved_by.at: 13:00:02.187Z, 13:00:05.902Z, 13:00:09.885Z). The one row in each verdicts.jsonl was written o

## Objective

Reproduce the documented solution for Bind Over Matter (Day 10, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, strings, file, git

## Phases

### exploitation: 3. The solve path by hand

The 695 older ids are solved as on Days 1 to 9 (see writeups/day-0N/script-analysis.md). This section covers the Day 10 additions. Unless a value is marked as constant, it is from our base variant and is variant-specific. Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can (7zz is Homebrew's 7-Zip, at /opt/homebrew/bin/7zz on this Mac). Work on a copy: The base attempt folder also holds the same 89 files already unpacked, under members/. Step

```bash
mkdir /tmp/sa10-x && cd /tmp/sa10-x
7zz x -pinfected -y /path/to/copy/artifact/evidence.zip
ls | wc -l        # 89
```

**Expected:** for f in *.mof; do
  c=$(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[^ ]*' $f | cut -d- -f2-)
  l=$(grep -o 'Descriptor = "[^"]*"' $f | cut -d'"' -f2)
  [ "$c" = "$l" ] && echo "$f same" || echo "$f DIFF"
done

### exploitation: 3. The solve path by hand (command 2)

The 695 older ids are solved as on Days 1 to 9 (see writeups/day-0N/script-analysis.md). This section covers the Day 10 additions. Unless a value is marked as constant, it is from our base variant and is variant-specific. Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can (7zz is Homebrew's 7-Zip, at /opt/homebrew/bin/7zz on this Mac). Work on a copy: The base attempt folder also holds the same 89 files already unpacked, under members/. Step

```text
// HUNTRESS_ANALYSIS_V1:HEX-763d337c6c616e67756167653d776d695f6d6f667c...
#pragma namespace("\\\\.\\root\\subscription")
class HuntressAnalysis_fb0d6f98 { string Descriptor; };
instance of HuntressAnalysis_fb0d6f98 { Descriptor = "763d337c6c616e67756167653d776d695f6d..."; };
```

**Expected:** for f in *.mof; do
  c=$(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[^ ]*' $f | cut -d- -f2-)
  l=$(grep -o 'Descriptor = "[^"]*"' $f | cut -d'"' -f2)
  [ "$c" = "$l" ] && echo "$f same" || echo "$f DIFF"
done

### exploitation: 3. The solve path by hand (command 3)

The 695 older ids are solved as on Days 1 to 9 (see writeups/day-0N/script-analysis.md). This section covers the Day 10 additions. Unless a value is marked as constant, it is from our base variant and is variant-specific. Step 1: open the delivery. The members are AES-encrypted, so the stock unzip cannot read them. 7-Zip can (7zz is Homebrew's 7-Zip, at /opt/homebrew/bin/7zz on this Mac). Work on a copy: The base attempt folder also holds the same 89 files already unpacked, under members/. Step

```bash
grep -o 'HUNTRESS_ANALYSIS_V[0-9]*:[A-Z0-9]*-' *.mof          # the tag of each file

grep -o 'HUNTRESS_ANALYSIS_V1:B64-[A-Za-z0-9+/=]*' polyglot-wmi_mof-staged-chain.mof   | cut -d- -f2- | base64 -d
grep -o 'HUNTRESS_ANALYSIS_V1:HEX-[0-9a-f]*'       polyglot-wmi_mof-launcher.mof       | cut -d- -f2- | xxd -r -p
grep -o 'HUNTRESS_ANALYSIS_V1:HB64-[0-9a-f]*'      polyglot-wmi_mof-benign-utility.mof | cut -d- -f2- | xxd -r -p | base64 -d
grep -o 'HUNTRESS_ANALYSIS_V1:FRAG-[0-9a-f.]*'     polyglot-wmi_mof-downloader.mof     | cut -d- -f2- | tr -d . | xxd -r -p | tr '|' '\n'
```

**Expected:** for f in *.mof; do
  c=$(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[^ ]*' $f | cut -d- -f2-)
  l=$(grep -o 'Descriptor = "[^"]*"' $f | cut -d'"' -f2)
  [ "$c" = "$l" ] && echo "$f same" || echo "$f DIFF"
done

### analysis: 8. Reproduce offline

Make no Game Master request, and never run a tool inside the saved attempt folder: tools/run.py rewrites files there even with --offline. Copy the three attempts first, keeping the day and challenge folder names. The commands below are the ones used for this write-up, with only the scratch path changed. Each replay prints JSON with missing: [], unsure: [], diffs: {} and equals_key: true. To see the descriptor reader on the MOF files alone, extract a copy and run descriptor.py on it: It prints on

```bash
REPO=~/huntress-ctf
SRC=$REPO/challenges/day-10/script-analysis-day-10-wmi-persistence-reconstruction
W=/tmp/sa10/day-10/script-analysis-day-10-wmi-persistence-reconstruction
mkdir -p $W/time_trial $W/mastery
cp -R $SRC/attempt.json $SRC/artifact $SRC/key.json $W/
cp -R $SRC/time_trial/{attempt.json,artifact,key.json} $W/time_trial/
cp -R $SRC/mastery/{attempt.json,artifact,key.json} $W/mastery/

cd $REPO
.venv/bin/python tools/preflight.py --replay $W              # 753 answered, equals_key true
.venv/bin/python tools/preflight.py --replay $W/time_trial   # 753 answered, equals_key true
.venv/bin/python tools/preflight.py --replay $W/mastery      # 1506 answered, equals_key true
```

### analysis: 8. Reproduce offline (command 2)

Make no Game Master request, and never run a tool inside the saved attempt folder: tools/run.py rewrites files there even with --offline. Copy the three attempts first, keeping the day and challenge folder names. The commands below are the ones used for this write-up, with only the scratch path changed. Each replay prints JSON with missing: [], unsure: [], diffs: {} and equals_key: true. To see the descriptor reader on the MOF files alone, extract a copy and run descriptor.py on it: It prints on

```bash
mkdir -p /tmp/sa10/x && cd /tmp/sa10/x
7zz x -pinfected -y $W/artifact/evidence.zip >/dev/null
$REPO/.venv/bin/python $REPO/solvers/script-analysis/descriptor.py polyglot-wmi_mof-*.mof
```

### analysis: 8. Reproduce offline (command 3)

Make no Game Master request, and never run a tool inside the saved attempt folder: tools/run.py rewrites files there even with --offline. Copy the three attempts first, keeping the day and challenge folder names. The commands below are the ones used for this write-up, with only the scratch path changed. Each replay prints JSON with missing: [], unsure: [], diffs: {} and equals_key: true. To see the descriptor reader on the MOF files alone, extract a copy and run descriptor.py on it: It prints on

```bash
mkdir -p /tmp/sa10/m && cd /tmp/sa10/m
7zz x -y $W/mastery/artifact/*.zip >/dev/null        # evidence-01.zip, evidence-02.zip
for n in 01 02; do mkdir -p s$n && (cd s$n && 7zz x -pinfected -y ../evidence-$n.zip >/dev/null); done
$REPO/.venv/bin/python $REPO/solvers/script-analysis/descriptor.py s01/polyglot-wmi_mof-*.mof s02/polyglot-wmi_mof-*.mof
```

## Lessons Learned

- Nothing cost time on the solve. The armed solver answered all 753 ids
- The prompt describes a different challenge from the one the questions
- The descriptor reader saw one copy, not two. descriptor.LITERAL wants a
- The name rule paid off. .mof was a new extension. Without
- The heredoc reader declines by design. lang_sh.py refuses any file that
- Two notes in the owner's file need correcting. First, notes.md calls
- The Mastery budget projection was conservative. The gate projected the
- The wire cost two refused requests. The Time Trial's start sent three

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-10/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-10/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
