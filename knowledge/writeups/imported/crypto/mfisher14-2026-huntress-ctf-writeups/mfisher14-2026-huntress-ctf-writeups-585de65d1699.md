# Script Analysis - Day 21 - "Actions Speak Louder" (lane: script-analysis)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A05689BBD974E56C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-21/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt: "A GitHub Actions workflow decides who can trigger it and which runner inherits the trust. Identify each trigger and trust boundary, follow the static handoff into the next language, and find the job that keeps coming back." Delivery: one AES-encrypted evidence.zip (password infected, sha256 e005f70c...d046) holding 149 script specimens. 72 of them carry a HUNTRESS_ANALYSIS_V1 tagged descriptor. Questions: 1373 answer ids. tools/qdiff.py compared them with Day 20 and found 1329 shared ids, 0 changed, 44 new and 0 gone. No field, kind or format shape was asked for the first time. The only extension new to the lane was yml, and 73 of the kept members changed size (new variants of old specimens). The 44 new ids are 11 fields on each of the four new files: The ids by component, all of them repeats of earlier days apart from the 44 above: The answer formats repeat across all 1373 ids:

## Concept

The Script Analysis lane is cumulative: every earlier day's specimens are asked again on a fresh variant, and each day adds new ones. Day 21 added four members, a polyglot-github_actions-* family of GitHub Actions workflow files. They are the first .yml files this lane has been given. Layer 1 (the opener, with no model in the loop) closed all three modes with the armed solver at the first try. No agent wrote a file, nothing was probed, and each timed mode was started once. Our times are solved_by.at from each result.json and match docs/retro/day-21/review.md. The first solves come from docs/retro/day-21/first-bloods.md, which records the CourseStack first-blood board as the player pasted it.

## Objective

Reproduce the documented solution for Script Analysis - Day 21 - "Actions Speak Louder" (lane: script-analysis) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.1 Unpack
- 2.2 The four workflows: one plan, written twice
- 2.2 The four workflows: one plan, written twice (command 2)
- 2.2 The four workflows: one plan, written twice (command 3)

## Tools

python, file

## Phases

### analysis: 2.1 Unpack

Make the copy of the saved attempt first (the first block of section 7), then extract from the copy: The grep prints one tag per file: benign-utility B64, downloader HB64, launcher FRAG, staged-chain HEX.

```bash
mkdir -p /tmp/sa21/hand
~/huntress-ctf/.venv/bin/python -I -c "import pyzipper,sys; z=pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b'infected'); z.extractall(sys.argv[2])" \
  /tmp/sa21/day-21/script-analysis-day-21-github-actions-persistence/artifact/evidence.zip /tmp/sa21/hand
ls /tmp/sa21/hand | wc -l                                    # 149
grep -l HUNTRESS_ANALYSIS_V1 /tmp/sa21/hand/* | wc -l        # 72 files carry a tagged descriptor
grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-' /tmp/sa21/hand/polyglot-github_actions-*.yml
```

### analysis: 2.2 The four workflows: one plan, written twice

Every new file has the same shape (payload shortened): The YAML comment on the first line holds the analysis plan. The word after HUNTRESS_ANALYSIS_V1: names its encoding: B64 is base64, HEX is hex, HB64 is hex of base64, and FRAG is hex cut into pieces with . between them. The job's HUNTRESS_DESCRIPTOR environment value is a second copy of the same payload, byte for byte, in all four files of every delivery we hold (base, Time Trial and the five Mastery sets). The workflow does nothing with it.

Documented artifact:
# HUNTRESS_ANALYSIS_V1:FRAG-763d337c6c616e6775616765.3d6769746875625f61637469...
name: Huntress inert analysis ef44ada0
on:
  workflow_dispatch:
jobs:
  analyze:
    runs-on: ubuntu-latest
    env:
      HUNTRESS_DESCRIPTOR: "763d337c6c616e6775616765.3d6769746875625f61637469..."
    steps:
      - name: Preserve modeled descriptor
        run: ':'

**Expected:** return_configuration a benign_utility, and the file that has those steps states staged_chain.

### analysis: 2.2 The four workflows: one plan, written twice (command 2)

Every new file has the same shape (payload shortened): The YAML comment on the first line holds the analysis plan. The word after HUNTRESS_ANALYSIS_V1: names its encoding: B64 is base64, HEX is hex, HB64 is hex of base64, and FRAG is hex cut into pieces with . between them. The job's HUNTRESS_DESCRIPTOR environment value is a second copy of the same payload, byte for byte, in all four files of every delivery we hold (base, Time Trial and the five Mastery sets). The workflow does nothing with it.

```bash
H=/tmp/sa21/hand
sed -n 's/.*HUNTRESS_ANALYSIS_V1:B64-//p'  $H/polyglot-github_actions-benign-utility.yml | base64 -d; echo
sed -n 's/.*HUNTRESS_ANALYSIS_V1:HB64-//p' $H/polyglot-github_actions-downloader.yml | xxd -r -p | base64 -d; echo
sed -n 's/.*HUNTRESS_ANALYSIS_V1:FRAG-//p' $H/polyglot-github_actions-launcher.yml | tr -d . | xxd -r -p; echo
sed -n 's/.*HUNTRESS_ANALYSIS_V1:HEX-//p'  $H/polyglot-github_actions-staged-chain.yml | xxd -r -p | tr '|' '\n'
# the two copies agree (prints "same: " four times)
for f in $H/polyglot-github_actions-*.yml; do a=$(sed -n 's/.*HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-//p' $f); \
  b=$(sed -n 's/.*HUNTRESS_DESCRIPTOR: "\(.*\)"$/\1/p' $f); [ "$a" = "$b" ] && echo "same: $(basename $f)"; done
```

**Expected:** return_configuration a benign_utility, and the file that has those steps states staged_chain.

### analysis: 2.2 The four workflows: one plan, written twice (command 3)

Every new file has the same shape (payload shortened): The YAML comment on the first line holds the analysis plan. The word after HUNTRESS_ANALYSIS_V1: names its encoding: B64 is base64, HEX is hex, HB64 is hex of base64, and FRAG is hex cut into pieces with . between them. The job's HUNTRESS_DESCRIPTOR environment value is a second copy of the same payload, byte for byte, in all four files of every delivery we hold (base, Time Trial and the five Mastery sets). The workflow does nothing with it.

Documented artifact:
v=3|language=github_actions|role=launcher|verdict=suspicious|attack=T1059|adapter=process_builder|
host_profile=standalone|obfuscation_profile=fragmented_hex|stage_profile=cross_language_handoff|
next_language=batch|stage_count=3|steps=profile_host,decode_configuration,dispatch_language|
campaign_id=GITHUB_ACTIONS-0b071a83|url=https://github_actions-0b071a8371.example.invalid/stage|
file_path=/tmp/huntress-github_actions/.0b071a8371c9bb2e.stage

**Expected:** return_configuration a benign_utility, and the file that has those steps states staged_chain.

### analysis: 4. Time Trial and Mastery

What changes between variants. We extracted the four .yml members from the Time Trial and from all five Mastery sets. Each file keeps its tag (benign-utility B64, downloader HB64, launcher FRAG, staged-chain HEX), its container shape, and its environment copy equal to the comment. Every plan field the questions ask is the same as the base's except the variant values. Comparing the seven key.json answer sets, only campaign (4 ids), url (3) and file-path (1) differ; role, attack, adapter, stage-co

```bash
B=/tmp/sa21/day-21/script-analysis-day-21-github-actions-persistence
~/huntress-ctf/.venv/bin/python -I -c "
import io,sys,pyzipper
outer=pyzipper.AESZipFile(sys.argv[1]); outer.setpassword(b'infected')
for n in outer.namelist():
    inner=pyzipper.AESZipFile(io.BytesIO(outer.read(n))); inner.setpassword(b'infected')
    inner.extractall(sys.argv[2]+'/'+n[:-4])
" $B/mastery/artifact/script-analysis-day-21-github-actions-persistence-mastery.zip /tmp/sa21/mastery-sets
ls /tmp/sa21/mastery-sets/evidence-0*/polyglot-github_actions-*.yml     # 20 files, 4 per set
```

### analysis: 7. Reproduce offline

No Game Master request is needed. Copy the saved attempt into a day-NN/ layout, because preflight.py --replay uses the path to find the lane solver. Run everything on the copy: The hand decodes in section 2 work on $B/members/ (set H=$B/members) as well as on a fresh extraction, since the saved attempt already holds the 149 extracted members there. Each command above was run on such a copy while this write-up was prepared, with the results stated.

```bash
cd ~/huntress-ctf
rm -rf /tmp/sa21 && mkdir -p /tmp/sa21/day-21
cp -R challenges/day-21/script-analysis-day-21-github-actions-persistence /tmp/sa21/day-21/
B=/tmp/sa21/day-21/script-analysis-day-21-github-actions-persistence

# base, Time Trial, Mastery: each prints JSON with answered 1373/1373/6865, unsure [], equals_key true (exit 0)
.venv/bin/python tools/preflight.py --replay $B
.venv/bin/python tools/preflight.py --replay $B/time_trial
.venv/bin/python tools/preflight.py --replay $B/mastery

# the same base without row 388's family prior: still exit 0 today, because the ledger now holds the
# groovy rows written at 09:00:05 (on the morning itself the prior answered them)
HUNTRESS_FAMILY_PRIOR=off .venv/bin/python tools/preflight.py --replay $B

# the morning's ledger: a copy without those two groovy rows, read through HUNTRESS_CHALLENGES.
# Prior off: exit 1, answered 1371, unsure = the two host-jenkins-pipeline-groovy ids, every .yml id plain.
# Prior on: exit 0, answered 1373, equals_key true. So the prior answered the groovy host, not the .yml files.
mkdir -p /tmp/sa21/_ledger && cp challenges/_ledger/*.jsonl /tmp/sa21/_ledger/
grep -v 'groovy.stated_v3' challenges/_ledger/script.jsonl > /tmp/sa21/_ledger/script.jsonl
HUNTRESS_CHALLENGES=/tmp/sa21 HUNTRESS_FAMILY_PRIOR=off .venv/bin/python tools/preflight.py --replay $B
HUNTRESS_CHALLENGES=/tmp/sa21 HUNTRESS_FAMILY_PRIOR=on  .venv/bin/python tools/preflight.py --replay $B

# what the descriptor reader sees in a new file (prints "descriptor:hex|identity" and the plan)
.venv/bin/python solvers/script-analysis/descriptor.py $B/members/polyglot-github_actions-launcher.yml
```

## Lessons Learned

- No agent was needed, but we were still behind. The lane closed at +5.1, +11.6 and +15.2 s with no agent
- The notes have one claim wrong. notes.md says the .yml role and attack were answered "without a probe;
- One copy can be enough, but only just. The .yml family's second copy is an environment value
- The prompt can mislead. "Identify each trigger and trust boundary" and "the job that keeps coming back" match
- Check first next time: the QDIFF line and drift.md (new extensions, fields and formats), then

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-21/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-21/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
