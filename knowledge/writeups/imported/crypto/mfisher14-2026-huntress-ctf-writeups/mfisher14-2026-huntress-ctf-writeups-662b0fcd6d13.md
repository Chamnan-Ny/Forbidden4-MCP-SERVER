# Day 27: FROM Whence It Came (Script Analysis)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-076F00EEA0FD80B9`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-27/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (from attempt.json, the same in all three modes): *"A Dockerfile and several earlier specimens share strings, but sharing strings doesn't mean sharing parents. Attribute each specimen using build-stage, semantic, and static-handoff evidence, and expose the resemblance that's only skin-deep."* Delivery. The base was one evidence.zip (SHA-256 58ac2b361a86d5404d074c52cb37d82c349b254080a4e734726f0d86480a529e, variant-specific). It holds 175 members, all AES-encrypted with the password infected. This is the lane's cumulative corpus: 171 members kept from Day 26, of which 75 changed size, plus the four new .dockerfile files (drift.md). tools/qdiff.py found 0 changed ids, 44 new ids, 0 gone ids and no answer format the lane had not seen on Days 1 to 26. The questions. There are 1,659 ids on the base, each named -. By component: Answer kinds across the base: exact_text 1,006, enum 219, pa

## Concept

Day 27's Script Analysis challenge (2026-10-27). The new material was four Dockerfile polyglots (polyglot-dockerfile-{benign-utility,downloader,launcher,staged-chain}.dockerfile). They added 44 new question ids to the 1,615 the lane already shared with Day 26. .dockerfile was an extension this lane had never been delivered before. Each specimen still carries the lane's usual HUNTRESS_ANALYSIS_V1 version-3 descriptor, so the armed solver () answered all three modes with no live fix and no agent action (notes.md). The no-model opener played the lane to DONE by 09:00:18. Our times are the Game Master's solved_by.at in each mode's result.json. The first solves come from docs/retro/day-27/first-b

## Objective

Reproduce the documented solution for Day 27: FROM Whence It Came (Script Analysis) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The solve path by hand
- Step 2: read the tag and decode
- Step 2: read the tag and decode (command 2)
- 7. Reproduce offline

## Tools

python, strings, file, docker

## Phases

### exploitation: 2. The solve path by hand

Each Dockerfile is four lines long: The comment and the ARG value hold the same payload, byte for byte, in all 52 Dockerfiles on disk (base, Time Trial and the 11 Mastery sets). The names the encoding. The payload decodes to a |-separated key=value plan, and that plan holds every answer. The plan's v, language and verdict keys are not asked, and neither is the benign utility's url.

Documented artifact:
# HUNTRESS_ANALYSIS_V1:-
FROM scratch AS analysis_
ARG HUNTRESS_DESCRIPTOR=""
LABEL huntress.analysis.descriptor=$HUNTRESS_DESCRIPTOR

### exploitation: Step 2: read the tag and decode

On the base, each of the four specimens used a different tag, and every timed variant used the same tag for the same specimen: For the launcher this prints the following, one key per line. The hex in campaign_id, url and file_path is variant-specific: The other three decode the same way. Our base values, which hold in every variant except for the hex: All four have host_profile=standalone.

```bash
~/huntress-ctf/.venv/bin/python -I - ') if k == 'steps' else v}")
PY
```

### exploitation: Step 2: read the tag and decode (command 2)

On the base, each of the four specimens used a different tag, and every timed variant used the same tag for the same specimen: For the launcher this prints the following, one key per line. The hex in campaign_id, url and file_path is variant-specific: The other three decode the same way. Our base values, which hold in every variant except for the hex: All four have host_profile=standalone.

Documented artifact:
polyglot-dockerfile-launcher.dockerfile B64
   v = 3
   language = dockerfile
   role = launcher
   verdict = suspicious
   attack = T1059
   adapter = process_builder
   host_profile = standalone
   obfuscation_profile = base64
   stage_profile = two_stage_download_execute
   next_language = batch
   stage_count = 2
   steps = acquire_remote>dispatch_process
   campaign_id = DOCKERFILE-2792f284
   url = https://dockerfile-2792f28427.example.invalid/stage
   file_path = /tmp/huntress-dockerfile/.2792f28427908aa8.stage

### analysis: 7. Reproduce offline

Work on a copy. tools/run.py and the ladders write inside an attempt folder, and tools/preflight.py replay needs --solver when the folder is not under challenges/day-NN/. The main checkout's solvers/ and tools/ match the armed 661a83d (the two commits since then only touch docs). Expected output (the seconds differ from run to run; two runs gave 0.566 and 0.573, 0.586 and 0.576, 6.0 and 5.92): 1659 True 0 0.57, 1659 True 0 0.58, 18249 True 0 5.9. To print the plan the reader finds in each Docker

```bash
cd ~/huntress-ctf
rm -rf /tmp/d27-script-replay
cp -R challenges/day-27/script-analysis-day-27-docker-build-attribution /tmp/d27-script-replay

# Replay each mode against its key.json; prints questions, equals_key, number unsure, seconds.
for d in /tmp/d27-script-replay /tmp/d27-script-replay/time_trial /tmp/d27-script-replay/mastery; do
  .venv/bin/python tools/preflight.py --replay "$d" --solver solvers/script-analysis/analyze.py 2>/dev/null |
    .venv/bin/python -c 'import json,sys; r=json.load(sys.stdin); print(r["questions"], r["equals_key"], len(r["unsure"]), r["seconds"])'
done
```

**Expected:** output (the seconds differ from run to run; two runs gave 0.

### analysis: 7. Reproduce offline (command 2)

Work on a copy. tools/run.py and the ladders write inside an attempt folder, and tools/preflight.py replay needs --solver when the folder is not under challenges/day-NN/. The main checkout's solvers/ and tools/ match the armed 661a83d (the two commits since then only touch docs). Expected output (the seconds differ from run to run; two runs gave 0.566 and 0.573, 0.586 and 0.576, 6.0 and 5.92): 1659 True 0 0.57, 1659 True 0 0.58, 18249 True 0 5.9. To print the plan the reader finds in each Docker

```bash
.venv/bin/python -I solvers/script-analysis/descriptor.py /tmp/d27-script-replay/members/polyglot-dockerfile-*.dockerfile
```

**Expected:** output (the seconds differ from run to run; two runs gave 0.

### analysis: 7. Reproduce offline (command 3)

Work on a copy. tools/run.py and the ladders write inside an attempt folder, and tools/preflight.py replay needs --solver when the folder is not under challenges/day-NN/. The main checkout's solvers/ and tools/ match the armed 661a83d (the two commits since then only touch docs). Expected output (the seconds differ from run to run; two runs gave 0.566 and 0.573, 0.586 and 0.576, 6.0 and 5.92): 1659 True 0 0.57, 1659 True 0 0.58, 18249 True 0 5.9. To print the plan the reader finds in each Docker

```bash
~/huntress-ctf/.venv/bin/python -I - ") if qid.endswith("-steps") else got
            ok, bad = (ok + 1, bad) if got == want else (ok, bad + 1)
print(f"{ok} of {ok + bad} dockerfile ids match key.json")   # 44 of 44
PY
```

**Expected:** output (the seconds differ from run to run; two runs gave 0.

## Lessons Learned

- There were no dead ends. The solver had no gap to fill, nobody wrote a day_patch.py, and no agent took
- Where the seconds went. _open/polls.jsonl shows the first list poll that returned rows was sent 0.007 s
- verify.py exited at +6.90 s, the Time Trial gate ran, and the ladder started at +7.06 s.
- The Mastery gate and ladder followed once the Time Trial ladder exited at +11.33 s.
- A new extension is not a new problem while the descriptor stays. What to check first next time:
- In drift.md, look for exts_new together with zero changed ids and zero new formats.
- Run descriptor.py on the new members. If it prints a whole plan, not NOT WHOLE, the generic
- Look at the [generic] ... plan read by its tagged descriptor lines in solver.stderr.txt.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-27/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-27/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
