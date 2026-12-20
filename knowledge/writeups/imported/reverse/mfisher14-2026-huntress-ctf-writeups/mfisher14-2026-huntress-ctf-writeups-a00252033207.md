# Day 20 Binary: " Resourceful" (resources and overlays), Binary Reverse Engineering lane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80084BE98A5B4F12`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-20/binary.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/binary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (attempt.json): "Binaries have attics: resources, overlays, bytes past the end of the sections. Rummage through this one's hidden storage and map every boundary." Delivery. One AES-encrypted evidence.zip (password infected, base zip SHA-256 cfc4f3e2...4ab7da5) with 23 members. The lane is cumulative, with one sample per day from d01 to d20: the ELF, .NET, Go, Rust, JAR and WASM builds that earlier days introduced (native PE .exe builds of d02, d04 and d10 appear only in some Mastery sets, section 5). drift.md lists one new member, d20--variant-000.elf (1,201,351 bytes on disk). file reports "ELF 64-bit LSB executable, x86-64 ... not stripped". The solver's triage (solver.stderr.txt) found GHC (Haskell) runtime strings in it (GHC RTS, ghczmprim_GHC, hs_main). Questions. There are 240 ids, 12 for each of the components d01 to d20. All 240 are in attempt.json, and each has an answer_

## Concept

Prompt (attempt.json): "Binaries have attics: resources, overlays, bytes past the end of the sections. Rummage through this one's hidden storage and map every boundary." Delivery. One AES-encrypted evidence.zip (password infected, base zip SHA-256 cfc4f3e2...4ab7da5) with 23 members. The lane is cumulative, with one sample per day from d01 to d20: the ELF, .NET, Go, Rust, JAR and WASM builds that earlier days introduced (native PE .exe builds of d02, d04 and d10 appear only in some Mastery sets, section 5). drift.md lists one new member, d20--variant-000.elf (1,201,351 bytes on disk). file reports "ELF 64-bit LSB executable, x86-64 ... not stripped". The solver's triage (solver.stderr.txt) found GHC (Haskell) runtime strings in it (GHC RTS, ghczmprim_GHC, hs_main). Questions. There are 240 ids, 12 for each of the components d01 to d20. All 240 are in attempt.json, and each has an answer_

## Objective

Reproduce the documented solution for Day 20 Binary: " Resourceful" (resources and overlays), Binary Reverse Engineering lane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 4. How the solver does it

## Tools

python, objdump, strings, file

## Phases

### exploitation: 3. The solve path by hand

The values shown below come from our base variant (v000) and are variant-specific. 1. Extract the d20 member. The zip uses AES, which the stock unzip cannot read. pyzipper is installed in the repo's venv: The header's e_machine (the u16 at byte 18) is 62 (EM_X86_64). format is the enum value elf. For architecture and machine the solver answered x86-64, the spelling the judge accepted on Day 4 (solvers/binary/conventions.json, keys binary.format/elf and binary.machine/x86-64); the Day 20 format t

```bash
mkdir -p /tmp/d20 && cd /tmp/d20
cp ~/huntress-ctf/challenges/day-20/binary-reverse-engineering-day-20-resources-and-overlays/artifact/evidence.zip .
~/huntress-ctf/.venv/bin/python -I -c "
import pyzipper; z = pyzipper.AESZipFile('evidence.zip'); z.setpassword(b'infected')
z.extract('d20--variant-000.elf', 'x')"
shasum -a 256 x/d20--variant-000.elf        # -> d20_artifact_sha256_1 (ddd691e5...; variant-specific)
objdump -f x/d20--variant-000.elf           # "file format elf64-x86-64", "architecture: x86_64"
```

**Expected:** shown below come from our base variant (v000) and are variant-specific.

### exploitation: 3. The solve path by hand (command 2)

The values shown below come from our base variant (v000) and are variant-specific. 1. Extract the d20 member. The zip uses AES, which the stock unzip cannot read. pyzipper is installed in the repo's venv: The header's e_machine (the u16 at byte 18) is 62 (EM_X86_64). format is the enum value elf. For architecture and machine the solver answered x86-64, the spelling the judge accepted on Day 4 (solvers/binary/conventions.json, keys binary.format/elf and binary.machine/x86-64); the Day 20 format t

```bash
LC_ALL=C grep -obUa RS20 x/d20--variant-000.elf | cut -d: -f1   # 1200888 (one hit)
LC_ALL=C grep -obUa HCFG x/d20--variant-000.elf | cut -d: -f1   # 1200936 = 1200888 + 48
xxd -s 1200888 -l 64 x/d20--variant-000.elf
```

**Expected:** shown below come from our base variant (v000) and are variant-specific.

### exploitation: 3. The solve path by hand (command 3)

The values shown below come from our base variant (v000) and are variant-specific. 1. Extract the d20 member. The zip uses AES, which the stock unzip cannot read. pyzipper is installed in the repo's venv: The header's e_machine (the u16 at byte 18) is 62 (EM_X86_64). format is the enum value elf. For architecture and machine the solver answered x86-64, the spelling the judge accepted on Day 4 (solvers/binary/conventions.json, keys binary.format/elf and binary.machine/x86-64); the Day 20 format t

Documented artifact:
001252f8: 5253 3230 0100 0000 7c01 0000 2300 0000  RS20....|...#...
00125308: 9020 9a4c e5be a9d6 4a04 3758 2958 7a4d  . .L....J.7X)XzM
00125318: b7c7 5f42 d212 48ac 3dc7 dfc3 8ba8 1bab  .._B..H.=.......
00125328: 4843 4647 0151 7001 cedd 0d57 2a73 3230  HCFG.Qp....W*s20

**Expected:** shown below come from our base variant (v000) and are variant-specific.

### exploitation: 4. How the solver does it

The lane's entry point is solvers/binary/evidence.py (solve_set). It groups the questions by prefix and hands each group to the day module dNN.py. There is no d20.py, so the whole d20 group went to generic.py (the triage says "[evidence] d20: there is no d20.py; generic answers its 12 question(s)"), the reader that knows no sample type: it reads headers, hashes and the HCFG container. Whatever generic leaves as None is offered next to fields_.py, if that file exists (generic does this itself; fo

**Expected:** [generic] d20: no answer for d20_analysis_hcfg_resource_size: field 'analysis_hcfg_resource_size' is not one generic.py knows (fields_d20.py can answer it)
[generic] d20: no answer for d20_analysis_overlay_offset: the member has no trailing packed overlay whose stored SHA-256 verifies

### analysis: 8. Reproduce offline

Never replay in place, because the tools write into the attempt folder. Copy the attempt (base, time_trial/ and mastery/) to /tmp and replay the copy. No Game Master request is made: Expected output (run 2026-10-21 on the current tree; the last number is the solve time in seconds and varies): 240 240 [] [] True 1.017, 240 240 [] [] True 0.965 and 1200 1200 [] [] True 4.548, each exiting 0 with repeats_rejected empty. The solver's own stderr is not printed; it is in the JSON's solver_stderr field

```bash
B=~/huntress-ctf/challenges/day-20/binary-reverse-engineering-day-20-resources-and-overlays
R=/tmp/d20-binary-replay
rm -rf /tmp/d20-binary-replay && mkdir -p $R && rsync -a --exclude members --exclude .verify.lock $B/ $R/base/
cd ~/huntress-ctf
for d in $R/base $R/base/time_trial $R/base/mastery; do
  .venv/bin/python tools/preflight.py --replay $d --solver solvers/binary/evidence.py 2>/dev/null |
    .venv/bin/python -c "import json,sys; r=json.load(sys.stdin); print(r['questions'], r['answered'], r['missing'], r['unsure'], r['equals_key'], r['seconds'])"
done
```

**Expected:** output (run 2026-10-21 on the current tree; the last number is the solve time in seconds and varies): 240 240 [] [] True 1.

### analysis: 8. Reproduce offline (command 2)

Never replay in place, because the tools write into the attempt folder. Copy the attempt (base, time_trial/ and mastery/) to /tmp and replay the copy. No Game Master request is made: Expected output (run 2026-10-21 on the current tree; the last number is the solve time in seconds and varies): 240 240 [] [] True 1.017, 240 240 [] [] True 0.965 and 1200 1200 [] [] True 4.548, each exiting 0 with repeats_rejected empty. The solver's own stderr is not printed; it is in the JSON's solver_stderr field

```bash
.venv/bin/python tools/preflight.py --replay /tmp/d20-binary-replay/base \
  --solver /solvers/binary/evidence.py 2>/dev/null |
  .venv/bin/python -c "import json,sys; r=json.load(sys.stdin); print(r['answered'], r['missing'])"
# 238 ['d20_analysis_hcfg_resource_size', 'd20_analysis_overlay_offset']
```

**Expected:** output (run 2026-10-21 on the current tree; the last number is the solve time in seconds and varies): 240 240 [] [] True 1.

### analysis: 8. Reproduce offline (command 3)

Never replay in place, because the tools write into the attempt folder. Copy the attempt (base, time_trial/ and mastery/) to /tmp and replay the copy. No Game Master request is made: Expected output (run 2026-10-21 on the current tree; the last number is the solve time in seconds and varies): 240 240 [] [] True 1.017, 240 240 [] [] True 0.965 and 1200 1200 [] [] True 4.548, each exiting 0 with repeats_rejected empty. The solver's own stderr is not printed; it is in the JSON's solver_stderr field

```bash
.venv/bin/python -I solvers/binary/fields_d20.py /tmp/d20/x/d20--variant-000.elf
# raw 1200888 1 380 35 0 False False
# overlay {'offset': 1200888, 'size': 380, 'note': 35, 'version': 1}
.venv/bin/python -c "
import sys; sys.path.insert(0, 'solvers/binary'); import generic
ov, why = generic.resource_overlay(open('/tmp/d20/x/d20--variant-000.elf', 'rb').read())
print({k: ov[k] for k in ('offset', 'size', 'scratch', 'magic')}, why)"
# [generic] RESOURCE OVERLAY RS20 at 1200888 (resource 380 bytes, scratch 35): end bound, ... (Day 21 build)
# {'offset': 1200888, 'size': 380, 'scratch': 35, 'magic': b'RS20'} None
```

**Expected:** output (run 2026-10-21 on the current tree; the last number is the solve time in seconds and varies): 240 240 [] [] True 1.

## Lessons Learned

- What it cost: the base stayed open from the STOP at 09:00:12.766 to CORRECT at 09:01:37.249, and the retro counts about 84.5 s lost on each of the three marks (docs/retro/day-20/retro.md, item 5).
- The timeline from day-20/retro.md, ALERTS.log and the lane log: Lessons: 1.
- The question text gave the layout, and we searched for it anyway.
- Every d20 config question said "bytes 16..+47 are the scratch SHA-256".
- The owner still spent about 47 s between scratch_rs.py and scratch_sha.py working out which span the digest covers (row 398, built for Day 21 in f3d360a).
- The owner brief told agents to read the question text of BAD ids only.

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-20/binary.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-20/binary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
