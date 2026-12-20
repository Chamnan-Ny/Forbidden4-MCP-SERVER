# Day 25 — Script Analysis — "Ashes to Assets" (script-analysis-day-25-phoenix-stage-chain)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80B1E00F00BE7254`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-25/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (from attempt.json): Configuration starts out in Elixir source and has changed shape by the time an inert Phoenix-hosted stage picks it up. Follow every transformation, reconcile each one with earlier campaign artifacts, and find the setting that didn't survive the rebirth. What is delivered. A single artifact, evidence.zip (sha256 16a0930e…7020dc), an AES zip opened with the password infected. It is the lane's cumulative* archive: Day 25 kept 162 members from earlier days and added 5 new ones. The listing on disk shows 167 members are encrypted-listed; the solver reads what opens with infected and the passwords in challenges/_passwords.json. Each member is one "specimen": a short script in some language (bash, python, js, php, vbs, lua, perl, ruby, groovy, jsp, cmd/bat, ps1, and now Elixir), written as an inert *analyst reconstruction fixture* — it does not run anything, it carri

## Concept

The Script Analysis lane for Day 25. One cumulative evidence.zip of script specimens; every question asks you to recover facts about one specimen and submit them under the author's vocabulary. Times and the "behind the day's first" deltas are from docs/retro/day-25/review.md (written by tools/day_review.py from local files only); the CORRECT timestamps are the Game Master's own (result.json → solved_by.at, converted to Eastern). The scoreboard-first column is our time minus the recorded delta, so it is approximate. The 32-hex flag values the judge returned are deliberately omitted throughout. The lane finished all three modes, but the Mastery was blocked for ~5½ minutes by a cumulative field

## Objective

Reproduce the documented solution for Day 25 — Script Analysis — "Ashes to Assets" (script-analysis-day-25-phoenix-stage-chain) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2a. Open the archive and pick a specimen
- 2b. Decode the tagged descriptor → plan
- 2b. Decode the tagged descriptor → plan (command 2)
- 2e. The one subtle member — Windows batch "style"

## Tools

python, file

## Phases

### analysis: 2a. Open the archive and pick a specimen

(The opener already extracts the readable members to members/, so cat members/ works too.)

```bash
cd challenges/day-25/script-analysis-day-25-phoenix-stage-chain
~/huntress-ctf/.venv/bin/python -I -c '
import pyzipper
z = pyzipper.AESZipFile("artifact/evidence.zip"); z.setpassword(b"infected")
print("\n".join(n for n in z.namelist() if n.endswith(".exs")))'
```

### exploitation: 2b. Decode the tagged descriptor → plan

Take the new host specimen. Its first lines are a two-copy descriptor: a tagged comment HUNTRESS_ANALYSIS_V1:HB64- and a bare descriptor_ = "" holding the same payload, then _plan_ = %{descriptor: descriptor_}. The tag prefix names the encoding. HEX- is plain hex; HB64- is hex-of-base64. Decode host-elixir-phoenix-elixir.exs: → (variant-specific plan) The staged-chain polyglot uses a plain HEX- tag and decodes (variant-specific) to v=3|language=elixir|role=staged_chain|…|obfuscation_profile=plai

```bash
~/huntress-ctf/.venv/bin/python -I -c '
import base64
hexpayload = open("members/host-elixir-phoenix-elixir.exs").read().split("HB64-")[1].split()[0]
print(base64.b64decode(bytes.fromhex(hexpayload)).decode())'
```

**Expected:** return_configuration|campaign_id=ELIXIR-e8dfa51c|….

### exploitation: 2b. Decode the tagged descriptor → plan (command 2)

Take the new host specimen. Its first lines are a two-copy descriptor: a tagged comment HUNTRESS_ANALYSIS_V1:HB64- and a bare descriptor_ = "" holding the same payload, then _plan_ = %{descriptor: descriptor_}. The tag prefix names the encoding. HEX- is plain hex; HB64- is hex-of-base64. Decode host-elixir-phoenix-elixir.exs: → (variant-specific plan) The staged-chain polyglot uses a plain HEX- tag and decodes (variant-specific) to v=3|language=elixir|role=staged_chain|…|obfuscation_profile=plai

Documented artifact:
v=3|language=elixir|role=staged_chain|verdict=suspicious|attack=T1059|
adapter=operation_graph|host_profile=elixir_phoenix|obfuscation_profile=hex_base64|
stage_profile=three_stage_decode_write_launch|next_language=jscript|stage_count=3|
steps=decode_embedded,write_file,dispatch_process|campaign_id=ELIXIR-9d74742f|
url=https://elixir-9d74742f8e.example.invalid/stage|
file_path=/tmp/huntress-elixir/.9d74742f8e788afb.stage

**Expected:** return_configuration|campaign_id=ELIXIR-e8dfa51c|….

### analysis: 2e. The one subtle member — Windows batch "style"

A handful of specimens are Windows batch (*.bat / *.cmd). In the base these are asked as three separate ids — batch-*-graph (an exact_text topology), batch-*-control (enum) and batch-*-expansion (enum), nine of each. In the timed variants they collapse into one composite id batch-*-style = . The *expansion* label is the thing the prompt is hinting at ("the setting that didn't survive the rebirth"): classify only the statement that reassembles the plan variable. Example from memory-stage.bat: cal

Documented artifact:
call set "recovered_configuration=%%fragment0%%%%fragment1%%%%fragment2%%%%fragment3%%"

### analysis: 8. Reproduce offline

Work on a copy — tools/preflight.py --replay/run.py rewrite files inside the attempt folder, and run.py would also talk to the Game Master. All of the below are offline and token-free. The base verify replayed its 1571 answers in 0.62 s and the Time-Trial variant in ~1.9 s; the Mastery is nine copies of the same shape.

```bash
cd ~/huntress-ctf

# (a) Decode a descriptor from the delivered bytes (new Elixir host specimen).
.venv/bin/python -I -c '
import base64
p = "challenges/day-25/script-analysis-day-25-phoenix-stage-chain/members/host-elixir-phoenix-elixir.exs"
h = open(p).read().split("HB64-")[1].split()[0]
print(base64.b64decode(bytes.fromhex(h)).decode())'

# (b) Read the batch expansion form the way the fix does.
.venv/bin/python -I -c '
import sys; sys.path.insert(0, "solvers/script-analysis")
import batch
t = open("challenges/day-25/script-analysis-day-25-phoenix-stage-chain/members/memory-stage.bat").read()
print("expansion form:", batch.statement_form(t))'   # -> call_double

# (c) Replay the saved Time-Trial variant with the live fix, on a /tmp copy.
D=/tmp/day25-sa-tt
rm -rf "$D"; mkdir -p "$D"
cp -R challenges/day-25/script-analysis-day-25-phoenix-stage-chain/time_trial/. "$D"/
.venv/bin/python tools/preflight.py --replay "$D" \
    --solver solvers/script-analysis/analyze.py
# expect: "equals_key": true, "answered": 1625, "unsure": [], "missing": []
```

## Lessons Learned

- The new component was not the gap. The .exs extension was brand new to the lane, and the
- The real long-pole was a cumulative field, same as Day 24. The batch "style" composite cost
- This should not recur. The permanent fix is to fold batch.statement_form into
- The 1625 CONTRACT …: not an answer id of the base attempt lines at Time-Trial start are

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-25/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-25/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
