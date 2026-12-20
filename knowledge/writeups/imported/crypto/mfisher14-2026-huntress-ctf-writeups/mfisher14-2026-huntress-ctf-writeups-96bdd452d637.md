# Script Analysis - Day 20 - "The Butler Did It" (lane: script-analysis)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96F8642678EF51FE`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-20/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (from attempt.json): "A Jenkins Pipeline splits its Groovy stages between controller and agent, and not every step runs where it appears to. Recover the pipeline's intent, separate controller semantics from agent semantics, and trace the modeled build into its prior-language stages." Delivery: one AES-encrypted evidence.zip (password infected, SHA-256 b43ad005... on the base) holding 145 script specimens. 144 of them are asked about; invoke-python-stage.ps1 has no question. Questions: 1329 answer ids. The lane is cumulative: every specimen of Days 1 to 19 is asked again from the new delivery (drift.md: 137 members kept, 71 of them with a new size), and each day adds a few. tools/qdiff.py against Day 19 (drift.md) found 1249 shared ids, 0 changed, 80 new and 0 gone, and no field, kind or format shape asked for the first time. The ids by component: (The "First seen" column is the fi

## Concept

Our times are solved_by.at in each mode's result.json, and they match docs/retro/day-20/review.md. The first solves come from docs/retro/day-20/first-bloods.md, which the player pasted from CourseStack. That board shows whole seconds only, so each "behind" figure (ours minus the board's second) is good to about a second. Layer 1 (the opener, no model involved) closed all three modes with the armed solver (), each at the first try. No agent wrote a file, nothing was probed, and each timed mode was started once. Campaign ids, URLs, file paths and codec names quoted below come from our variant and change with every variant. The 32-hex flag values the Game Master returned are left out.

## Objective

Reproduce the documented solution for Script Analysis - Day 20 - "The Butler Did It" (lane: script-analysis) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Unpack
- The Groovy and Classic ASP files: a tagged descriptor, written twice
- The Groovy and Classic ASP files: a tagged descriptor, written twice (command 2)
- The Groovy and Classic ASP files: a tagged descriptor, written twice (command 3)

## Tools

python, file, git

## Phases

### analysis: Unpack

Work on a copy (the first block of "Reproduce offline" makes it), then extract: The saved attempt already holds the same 145 files under members/ (plus three bookkeeping dot-files).

```bash
cd ~/huntress-ctf
mkdir -p /tmp/sa20/hand
.venv/bin/python -I -c "import pyzipper,sys; z=pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b'infected'); z.extractall(sys.argv[2])" \
  /tmp/sa20/day-20/script-analysis-day-20-jenkins-pipeline-intrusion/artifact/evidence.zip /tmp/sa20/hand
ls /tmp/sa20/hand | wc -l      # 145
```

### analysis: The Groovy and Classic ASP files: a tagged descriptor, written twice

Each of the six new Groovy and ASP files states its whole analysis plan twice. The Jenkins host, with its payload shortened: The Classic ASP host has the same two copies inside ... %>: a ' HUNTRESS_ANALYSIS_V1:B64-... comment, a descriptor_894ec96c = "..." assignment, and Response.Write "inert-analysis-fixture". Neither file does anything: the Pipeline only echoes a fixture string and has agent none. Everything the questions ask is in the descriptor. The word after HUNTRESS_ANALYSIS_V1: names th

```groovy
// HUNTRESS_ANALYSIS_V1:HB64-646a307a6647...
final String descriptor_102998c5 = "646a307a6647..."
def buildPlan_102998c5 = { -> [descriptor: descriptor_102998c5].asImmutable() }

pipeline { agent none; stages { stage('Analyze') { steps { echo 'inert-analysis-fixture' } } } }
```

### analysis: The Groovy and Classic ASP files: a tagged descriptor, written twice (command 2)

Each of the six new Groovy and ASP files states its whole analysis plan twice. The Jenkins host, with its payload shortened: The Classic ASP host has the same two copies inside ... %>: a ' HUNTRESS_ANALYSIS_V1:B64-... comment, a descriptor_894ec96c = "..." assignment, and Response.Write "inert-analysis-fixture". Neither file does anything: the Pipeline only echoes a fixture string and has agent none. Everything the questions ask is in the descriptor. The word after HUNTRESS_ANALYSIS_V1: names th

```bash
H=/tmp/sa20/hand
sed -n 's/.*HUNTRESS_ANALYSIS_V1:HB64-//p' $H/host-jenkins-pipeline-groovy.groovy | xxd -r -p | base64 -d | tr '|' '\n'
sed -n 's/.*HUNTRESS_ANALYSIS_V1:FRAG-//p' $H/polyglot-groovy-staged-chain.groovy | tr -d . | xxd -r -p
sed -n 's/.*HUNTRESS_ANALYSIS_V1:B64-//p'  $H/host-classic-asp-vbscript.vbs | base64 -d
sed -n 's/.*HUNTRESS_ANALYSIS_V1:HEX-//p'  $H/polyglot-groovy-benign-utility.groovy | xxd -r -p
```

### analysis: The Groovy and Classic ASP files: a tagged descriptor, written twice (command 3)

Each of the six new Groovy and ASP files states its whole analysis plan twice. The Jenkins host, with its payload shortened: The Classic ASP host has the same two copies inside ... %>: a ' HUNTRESS_ANALYSIS_V1:B64-... comment, a descriptor_894ec96c = "..." assignment, and Response.Write "inert-analysis-fixture". Neither file does anything: the Pipeline only echoes a fixture string and has agent none. Everything the questions ask is in the descriptor. The word after HUNTRESS_ANALYSIS_V1: names th

Documented artifact:
v=3
language=groovy
role=staged_chain
verdict=suspicious
attack=T1059
adapter=operation_graph
host_profile=jenkins_pipeline
obfuscation_profile=hex_base64
stage_profile=three_stage_decode_write_launch
next_language=batch
stage_count=3
steps=decode_embedded,write_file,dispatch_process
campaign_id=GROOVY-49671532
url=https://groovy-49671532e9.example.invalid/stage
file_path=/tmp/huntress-groovy/.49671532e950ec5e.stage

### analysis: The advanced-Bash fixtures: an encoded `Material_` with its codec named beside it

Codec_ names the encoding of Material_, and the file's own Decode() spells it out. Undo it by hand with text tools; never run the fixture. These give version-1 plans (our variant): feature, primitive, campaign, stage-count and steps come straight from the plan. The Feature_ function agrees with it: one file uses coproc, the other mapfile -t rows < <(printf ...). The plan has no role or attack field, and those two answers come from earlier verdicts (recorded in solvers/script-analysis/conventions

```bash
readonly Material_30f81beb='==AduVGdul2X0NWdyR3cu92Y...'
readonly Codec_30f81beb='reversed_base64|'
Feature_30f81beb() {
  coproc FixtureWorker { printf '%s\n' fixture; }; local worker_pid="$COPROC_PID"; : "$worker_pid"
}
Decode() { local reversed='' index; for ((index=${#Material_30f81beb}-1; ...)); do ...; done; printf '%s' "$reversed" | base64 --decode; }
```

### analysis: The advanced-Bash fixtures: an encoded `Material_` with its codec named beside it (command 2)

Codec_ names the encoding of Material_, and the file's own Decode() spells it out. Undo it by hand with text tools; never run the fixture. These give version-1 plans (our variant): feature, primitive, campaign, stage-count and steps come straight from the plan. The Feature_ function agrees with it: one file uses coproc, the other mapfile -t rows < <(printf ...). The plan has no role or attack field, and those two answers come from earlier verdicts (recorded in solvers/script-analysis/conventions

```bash
sed -n "s/^readonly Material_[0-9a-f]*='\(.*\)'$/\1/p" $H/coprocess-block.sh | rev | base64 -d   # reversed_base64
sed -n "s/^readonly Material_[0-9a-f]*='\(.*\)'$/\1/p" $H/mapfile-process.sh | base64 -d         # base64_literal
```

### analysis: The advanced-Bash fixtures: an encoded `Material_` with its codec named beside it (command 3)

Codec_ names the encoding of Material_, and the file's own Decode() spells it out. Undo it by hand with text tools; never run the fixture. These give version-1 plans (our variant): feature, primitive, campaign, stage-count and steps come straight from the plan. The Feature_ function agrees with it: one file uses coproc, the other mapfile -t rows < <(printf ...). The plan has no role or attack field, and those two answers come from earlier verdicts (recorded in solvers/script-analysis/conventions

Documented artifact:
v=1|feature=coprocess_block|primitive=coproc_declaration|campaign_id=BASHX-7E79C0DE|stage_count=1|steps=recognize_syntax,reconstruct_intent
v=1|feature=mapfile_process|primitive=mapfile_process_substitution|campaign_id=BASHX-2B480788|stage_count=1|steps=recognize_syntax,reconstruct_intent

### exploitation: How the solver does it

The entry point is solvers/script-analysis/analyze.py (solve_set). It groups the questions by member and sends each specimen to a reader: .groovy has no language module, so analyze.solve_new hands it to the general path, generic.py. descriptor.py reads the tagged comment and the descriptor_ literal. A descriptor counts only when it is "read whole or not at all" (the module's docstring): each copy decodes completely, every copy gives the same plan, and the plan passes the version-3 grammar. The t

**Expected:** [labels] NOTE script.role/groovy.stated_v3: no verdict for this key; answered 'stated' plain by its family's prior (row 388): script.role/*.stated_v3 accepted 'stated' on 5 keys (csx, gs, lua, pl, rb), none rejected or split
[labels] NOTE script.attack/groovy.stated_v3: no verdict for this key; answered 'stated' plain by its family's prior (row 388): ...

### analysis: Reproduce offline

No Game Master request is needed. Copy the saved attempt into a day-NN/ layout, because preflight.py --replay uses the path to find the lane solver, and run everything on the copy. The first replays use the solver as it is in the tree today; a block further down replays with the Day 20 armed export. To see the Day 20 situation without the prior, hide Day 21's two groovy ledger rows with a ledger copy and turn the prior off. The replay then exits 1, with 1327 answered and exactly the Jenkins host

```bash
cd ~/huntress-ctf
rm -rf /tmp/sa20 && mkdir -p /tmp/sa20/day-20
cp -R challenges/day-20/script-analysis-day-20-jenkins-pipeline-intrusion /tmp/sa20/day-20/
B=/tmp/sa20/day-20/script-analysis-day-20-jenkins-pipeline-intrusion

# base, Time Trial, Mastery: JSON with answered 1329 / 1329 / 6645, unsure [], equals_key true (exit 0)
.venv/bin/python tools/preflight.py --replay $B
.venv/bin/python tools/preflight.py --replay $B/time_trial
.venv/bin/python tools/preflight.py --replay $B/mastery

# what the descriptor reader sees in the new host file (prints "descriptor:hex+b64|identity" and the plan)
.venv/bin/python solvers/script-analysis/descriptor.py $B/members/host-jenkins-pipeline-groovy.groovy
```

**Expected:** output, so read the two family's prior NOTE lines in the saved $B/solver.

### analysis: Reproduce offline (command 2)

No Game Master request is needed. Copy the saved attempt into a day-NN/ layout, because preflight.py --replay uses the path to find the lane solver, and run everything on the copy. The first replays use the solver as it is in the tree today; a block further down replays with the Day 20 armed export. To see the Day 20 situation without the prior, hide Day 21's two groovy ledger rows with a ledger copy and turn the prior off. The replay then exits 1, with 1327 answered and exactly the Jenkins host

```bash
mkdir -p /tmp/sa20/ch/_ledger
grep -v groovy challenges/_ledger/script.jsonl > /tmp/sa20/ch/_ledger/script.jsonl
HUNTRESS_CHALLENGES=/tmp/sa20/ch HUNTRESS_FAMILY_PRIOR=off .venv/bin/python tools/preflight.py --replay $B
```

**Expected:** output, so read the two family's prior NOTE lines in the saved $B/solver.

### analysis: Reproduce offline (command 3)

No Game Master request is needed. Copy the saved attempt into a day-NN/ layout, because preflight.py --replay uses the path to find the lane solver, and run everything on the copy. The first replays use the solver as it is in the tree today; a block further down replays with the Day 20 armed export. To see the Day 20 situation without the prior, hide Day 21's two groovy ledger rows with a ledger copy and turn the prior off. The replay then exits 1, with 1327 answered and exactly the Jenkins host

```bash
mkdir -p /tmp/sa20/armed
git archive  solvers tools | tar -x -C /tmp/sa20/armed
HUNTRESS_CHALLENGES=/tmp/sa20/ch .venv/bin/python /tmp/sa20/armed/tools/preflight.py --replay $B
HUNTRESS_CHALLENGES=/tmp/sa20/ch HUNTRESS_FAMILY_PRIOR=off .venv/bin/python /tmp/sa20/armed/tools/preflight.py --replay $B
```

**Expected:** output, so read the two family's prior NOTE lines in the saved $B/solver.

## Lessons Learned

- Nothing in this lane cost time. It closed at +4.5, +7.5 and +11.4 s with no agent. The day's time loss
- The predicted escape did not come. The look-ahead (docs/retro/day-20/predictions-script-analysis.md)
- The prompt can mislead. "Separate controller semantics from agent semantics" is answered by nothing. The
- The small build mattered. Without the family prior, the Jenkins host's role and attack would have been
- Check first next time: the QDIFF line and drift.md (new extensions, fields, formats), then any

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-20/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
