# Day 26 — Mixed Signals (Script Analysis)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BD980E4C8E3F595`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-26/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt. *"An Erlang escript passes messages between processes, and some of its indicators look suspiciously familiar. Trace the message flow, and separate the true cross-language indicators from deterministic collision decoys planted to look like old friends."* Delivery. One evidence.zip (base artifact SHA-256 f2c857779744caf0a2f99191e3bce6795ee8e839241a121e468fac48d7c8dce5). It is the lane's cumulative corpus: 171 script specimens across every language the lane has seen (bash, PowerShell, Python, JScript/VBScript, PHP, Ruby, Perl, Lua, Groovy, AppleScript, AutoHotkey, AutoIt, Elixir, TypeScript, GitHub Actions YAML, MSBuild XML, WMI MOF, NSIS, and more), with four new .escript members added this day. Most archive members are AES-encrypted; the lane's tools list them and decrypt with the password infected as needed. The base asks 1,615 questions. The questions. Each specimen is asked a f

## Concept

The day's Script Analysis challenge. The new material was a family of Erlang escript polyglots (polyglot-erlang-{benign-utility,downloader,launcher,staged-chain}.escript) — 44 new question ids on top of the lane's cumulative 1,571. escript is an extension this lane had never been delivered before, but each specimen carries the same self-describing HUNTRESS_ANALYSIS_V1 descriptor the lane has read since Day 5, so the shipped generic reader handled the whole thing. No live-fix file was written and no agent touched the lane; the no-model opener played all three modes to completion. (First blood for the family is from the scoreboard the player pasted, recorded in docs/retro/day-26/analysis-and-p

## Objective

Reproduce the documented solution for Day 26 — Mixed Signals (Script Analysis) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — pull the descriptor and read its tag
- Step 2 — decode the payload
- Step 2 — decode the payload (command 2)
- Step 2 — decode the payload (command 3)

## Tools

python, file

## Phases

### analysis: Step 1 — pull the descriptor and read its tag

The four tags seen on the base and what they mean: Note the obfuscation answer is not something you *compute* from the tag — it is a literal field inside the decoded plan, so once you decode once you simply read it off.

```bash
sed -n '1p' members/polyglot-erlang-benign-utility.escript
% HUNTRESS_ANALYSIS_V1:HB64-646a307a66477868...（long hex）
```

### exploitation: Step 2 — decode the payload

The FRAG downloader is the same idea with a different unwrap — the payload is hex written in dot-separated chunks (763d337c6c616e6775616765.3d65726c616e677c726f6c65.…, the chunk boundaries falling wherever, not on field boundaries); strip the dots and hex-decode: The HEX launcher (plain_hex, attack=T1059, next_language=batch) and the B64 staged-chain (base64, attack=T1059, steps=acquire_remote,dispatch_process, next_language=vbscript) decode identically with bytes.fromhex(data) and base64.b64dec

```python
# benign-utility: HB64 = hex then base64
import base64
line = open("members/polyglot-erlang-benign-utility.escript").readline()
payload = line.split(":", 1)[1].strip()
scheme, data = payload.split("-", 1)          # scheme == "HB64"
plan = base64.b64decode(bytes.fromhex(data)).decode()
print(plan)
```

### exploitation: Step 2 — decode the payload (command 2)

The FRAG downloader is the same idea with a different unwrap — the payload is hex written in dot-separated chunks (763d337c6c616e6775616765.3d65726c616e677c726f6c65.…, the chunk boundaries falling wherever, not on field boundaries); strip the dots and hex-decode: The HEX launcher (plain_hex, attack=T1059, next_language=batch) and the B64 staged-chain (base64, attack=T1059, steps=acquire_remote,dispatch_process, next_language=vbscript) decode identically with bytes.fromhex(data) and base64.b64dec

Documented artifact:
v=3|language=erlang|role=benign_utility|verdict=benign|attack=none|adapter=local_parser|
host_profile=standalone|obfuscation_profile=hex_base64|
stage_profile=three_stage_decode_write_launch|next_language=powershell|stage_count=3|
steps=decode_embedded,write_file,dispatch_process|campaign_id=ERLANG-89cfcb90|
url=https://erlang-89cfcb9034.example.invalid/stage|
file_path=/tmp/huntress-erlang/.89cfcb90346d1031.stage

### exploitation: Step 2 — decode the payload (command 3)

The FRAG downloader is the same idea with a different unwrap — the payload is hex written in dot-separated chunks (763d337c6c616e6775616765.3d65726c616e677c726f6c65.…, the chunk boundaries falling wherever, not on field boundaries); strip the dots and hex-decode: The HEX launcher (plain_hex, attack=T1059, next_language=batch) and the B64 staged-chain (base64, attack=T1059, steps=acquire_remote,dispatch_process, next_language=vbscript) decode identically with bytes.fromhex(data) and base64.b64dec

```python
scheme, data = payload.split("-", 1)          # scheme == "FRAG"
plan = bytes.fromhex(data.replace(".", "")).decode()
```

### analysis: 7. Reproduce offline

Work on a copy of the saved attempt so the in-place solver can't rewrite it (the lane's run.py/timed_ladder.py write inside the attempt folder). Use the repo venv. Decode the four base specimens by hand (read-only, no copy needed): (For all four specimens the CLI prints … NOT WHOLE (one copy, and plan_codec does not read one whole plan from the file (the last field of the plan ('file_path') is left out …)) — that is the §2 Step 4 caution, not an error: the plan's last field (file_path) is always

```bash
cd ~/huntress-ctf
for f in benign-utility downloader launcher staged-chain; do
  echo "== $f =="
  .venv/bin/python -I solvers/script-analysis/descriptor.py \
    challenges/day-26/script-analysis-day-26-beam-message-flow/members/polyglot-erlang-$f.escript
done
```

### analysis: 7. Reproduce offline (command 2)

Work on a copy of the saved attempt so the in-place solver can't rewrite it (the lane's run.py/timed_ladder.py write inside the attempt folder). Use the repo venv. Decode the four base specimens by hand (read-only, no copy needed): (For all four specimens the CLI prints … NOT WHOLE (one copy, and plan_codec does not read one whole plan from the file (the last field of the plan ('file_path') is left out …)) — that is the §2 Step 4 caution, not an error: the plan's last field (file_path) is always

```bash
cd ~/huntress-ctf
cp -R challenges/day-26/script-analysis-day-26-beam-message-flow /tmp/d26-script-replay
.venv/bin/python -I - <<'PY'
import json
root = "/tmp/d26-script-replay"
key = json.load(open(f"{root}/key.json"))["answers"]
erl = {k: v for k, v in key.items() if "erlang" in k}
print(f"{len(erl)} escript answer ids banked, e.g.:")
for k in sorted(erl)[:6]:
    print(" ", k, "=", erl[k])
PY
```

### analysis: 7. Reproduce offline (command 3)

Work on a copy of the saved attempt so the in-place solver can't rewrite it (the lane's run.py/timed_ladder.py write inside the attempt folder). Use the repo venv. Decode the four base specimens by hand (read-only, no copy needed): (For all four specimens the CLI prints … NOT WHOLE (one copy, and plan_codec does not read one whole plan from the file (the last field of the plan ('file_path') is left out …)) — that is the §2 Step 4 caution, not an error: the plan's last field (file_path) is always

```bash
.venv/bin/python -I - ", plan["role"], plan["attack"],
          plan["obfuscation_profile"], "steps:" + plan["steps"].replace(",", ">"))
PY
```

## Lessons Learned

- There were no dead ends on this lane. The base submitted as two requests: one batch of 1,614
- A new extension is not a new problem when the descriptor is unchanged. escript had never
- The ReadTimeout on the Mastery batch looked like a failure and was not. A 16,770-id batch
- "Collision decoys" are a reading trap, not a cryptographic one. The prompt's warning about
- Context, not a lesson for this lane: the main leaderboard is a pure time race (every finisher

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-26/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-26/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
