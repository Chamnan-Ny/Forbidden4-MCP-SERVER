# Shell We Begin (Day 6, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F19FCFA6F1C18FEC`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-06/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, verbatim from attempt.json (the same in all three modes): Six Bash behavior graphs, none of which will ever run. Read them like a native: map the adapters, count the stages, tag the ATT&CK techniques, and pull the exact indicators hiding in the final bytes. Delivered. One evidence.zip (base SHA-256 41694eb7…3387, specific to our variant). It is an AES-encrypted zip with password infected and holds 51 members: the three PowerShell samples of Day 1, plus one more PowerShell file, invoke-python-stage.ps1, that no question names; nine JScript, nine Batch (.bat/.cmd) and nine VBScript specimens (Days 2 to 4); fourteen recovered Python files (Day 5); the six new Bash files: Questions. There are 399 in all: 15 PowerShell, 72 JScript, 72 Batch, 72 VBScript, 126 Python and 42 Bash. The 357 from earlier days repeat Day 5's questions on fresh variants, and the shipped modules answered a

## Concept

Fifty-one inert script specimens in six languages, 399 questions. Day 6 added six Bash specimens (42 questions) to the PowerShell, JScript, Batch, VBScript and Python sets of Days 1 to 5. Each Bash file stores one encoded plan in a single Material_ variable and names its own codec in a Codec_ variable beside it. Five of a specimen's seven answers are copied from that plan (the step list with > in place of its commas). The other two (role and technique) are the judge's names for the plan's step list. Nothing has to run to read it. Notes on the table: The opener saw the list at 09:00:00 (challenges/day-06/_open/status.jsonl, the listed row). The two timed solve times are the at stamps of the C

## Objective

Reproduce the documented solution for Shell We Begin (Day 6, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: get the Bash files out without running anything
- Step 2: read the specimen's shape
- Step 3: decode the plan from the codec label
- Step 3: decode the plan from the codec label (command 2)

## Tools

python, strings, file

## Phases

### analysis: Step 1: get the Bash files out without running anything

The members are AES-encrypted, so the standard unzip cannot read them. Either of these works (tested on a copy of the base delivery):

```bash
7zz x -pinfected -o/tmp/sa6-7z evidence.zip '*.sh'
# or, with the repo's venv:
.venv/bin/python -I -c "
import pyzipper, sys
z = pyzipper.AESZipFile(sys.argv[1]); z.setpassword(b'infected')
for n in z.namelist():
    if n.endswith('.sh'): open(n, 'wb').write(z.read(n))
" evidence.zip
```

### analysis: Step 2: read the specimen's shape

All six files are built from one template (header Huntress Script Triage -- inert static-analysis fixture (bash_linux)): 1. readonly Material_='...' holds the encoded plan. 2. readonly Codec_='||' names how it was encoded. The key is hex: 3a, or a comma list for a repeating key. 3. Load_ turns the material into a byte array. It uses base64 --decode | od -An -v -tu1, a split on the separator with $((16#..)) for the hex forms, or read -r -a over spaces or commas. 4. Decode_ undoes the transform, f

Documented artifact:
readonly Material_13e92c51='WFhbCFgLXg4K...ZWN''bSldbWQdeU2V...SE''9dU1xU...ZZ''VRIT05f...0w='

**Expected:** return 71; fi, case 1 in 1) Decode ;; esac, for decode_pass in 1; do Decode; done, a while ((n < 1)) loop that runs once, or a call through a variable that holds the function name).

### exploitation: Step 3: decode the plan from the codec label

The label tells you everything, so this needs no key search. These are the representations and transforms seen across the base and the three timed sets: Representations: base64_literal, base64_chunks, percent_hex (%8e%55…), hex_colon (76:3d:…), hex_dash (76-3d-…), hex_compact, decimal_space, decimal_comma, and reversed_decimal (a comma list written last byte first). Transforms: identity, reverse_bytes, single_byte_xor, reverse_then_xor (XOR every byte, then reverse the order), repeating_key_xor

```python
import base64, re, sys

def representation(rep, text):
    if rep.startswith("base64"):                 return list(base64.b64decode(text))
    if rep == "percent_hex":                     return [int(x, 16) for x in text.split("%") if x]
    if rep in ("hex_colon", "hex_dash"):         return [int(x, 16) for x in re.split(r"[:-]", text)]
    if rep == "hex_compact":                     return list(bytes.fromhex(text))
    if rep in ("decimal_space", "decimal_comma"):return [int(x) for x in re.split(r"[ ,]+", text.strip())]
    if rep == "reversed_decimal":                return [int(x) for x in text.split(",")][::-1]
    raise SystemExit(f"unknown representation {rep}")

def transform(name, key, data):
    keys = [int(k, 16) for k in key.split(",")] if key else []
    if name == "identity":          return data
    if name == "reverse_bytes":     return data[::-1]
    if name == "single_byte_xor":   return [b ^ keys[0] for b in data]
    if name == "reverse_then_xor":  return [b ^ keys[0] for b in data][::-1]
    if name == "repeating_key_xor": return [b ^ keys[i % len(keys)] for i, b in enumerate(data)]
    if name == "add_modulo_256":    return [(b - keys[0]) % 256 for b in data]
    raise SystemExit(f"unknown transform {name}")

for path in sys.argv[1:]:
    src = open(path, encoding="utf-8").read()
    word = re.search(r"Material_\w+=((?:'[^']*')+)", src).group(1)   # touching pieces = one word
    material = "".join(re.findall(r"'([^']*)'", word))
    rep, name, key = re.search(r"Codec_\w+='([^']*)'", src).group(1).split("|")
    print(path, bytes(transform(name, key, representation(rep, material))).decode())
```

### exploitation: Step 3: decode the plan from the codec label (command 2)

The label tells you everything, so this needs no key search. These are the representations and transforms seen across the base and the three timed sets: Representations: base64_literal, base64_chunks, percent_hex (%8e%55…), hex_colon (76:3d:…), hex_dash (76-3d-…), hex_compact, decimal_space, decimal_comma, and reversed_decimal (a comma list written last byte first). Transforms: identity, reverse_bytes, single_byte_xor, reverse_then_xor (XOR every byte, then reverse the order), repeating_key_xor

Documented artifact:
host-context.sh    v=1|steps=decode_configuration,return_configuration|adapter=readonly_configuration|stage_count=1|campaign_id=campaign-304d1b2abb|host_id=host-304d1b2abb
memory-stage.sh    v=1|steps=acquire_remote,dispatch_pipe|adapter=wget_stdout_pipe|stage_count=1|campaign_id=campaign-8fe359fb1d|url=https://8fe359fb1d.example.invalid/cff17820.sh|user_agent=HuntressLab/8fe359fb1d
embedded-write.sh  v=1|steps=decode_embedded,write_file|adapter=printf_decode_redirect|stage_count=1|campaign_id=campaign-eaa78515f3|file_path=/tmp/huntress-cache/.stage-eaa78515f3
remote-write.sh    v=1|steps=acquire_remote,write_file|adapter=wget_output|stage_count=1|campaign_id=campaign-521b2f4735|url=…/69c19c13.sh|user_agent=…|file_path=/tmp/huntress-cache/.stage-521b2f4735
local-dispatch.sh  v=1|steps=locate_local,dispatch_process|adapter=sh_script|stage_count=1|campaign_id=campaign-23de755f9c|file_path=/tmp/huntress-cache/.stage-23de755f9c
staged-chain.sh    v=1|steps=profile_hos

### analysis: 8. Reproduce offline

Work only on a copy. tools/run.py, even with --offline, rewrites files in the attempt folder. preflight.py --replay needs the copy to sit under a day-NN/ path, or it needs --solver. Expected: equals_key: true with missing: [], unsure: [] and repeats_rejected: [] for all three. The base compares against verdicts.jsonl ("392 accepted of 399 ids", since it has no key.json), so its seven unjudged values (the > steps and host_id) are not checked there; it also confirms none of them repeats a rejected

```bash
cd ~/huntress-ctf
rm -rf /tmp/sa6-replay && mkdir -p /tmp/sa6-replay/day-06
cp -R challenges/day-06/script-analysis-day-06-bash-behavior-graphs /tmp/sa6-replay/day-06/
A=/tmp/sa6-replay/day-06/script-analysis-day-06-bash-behavior-graphs

# Replay the solver against the judged answers (no request is made)
.venv/bin/python tools/preflight.py --replay $A            --solver solvers/script-analysis/analyze.py
.venv/bin/python tools/preflight.py --replay $A/time_trial --solver solvers/script-analysis/analyze.py
.venv/bin/python tools/preflight.py --replay $A/mastery    --solver solvers/script-analysis/analyze.py
```

### analysis: 8. Reproduce offline (command 2)

Work only on a copy. tools/run.py, even with --offline, rewrites files in the attempt folder. preflight.py --replay needs the copy to sit under a day-NN/ path, or it needs --solver. Expected: equals_key: true with missing: [], unsure: [] and repeats_rejected: [] for all three. The base compares against verdicts.jsonl ("392 accepted of 399 ids", since it has no key.json), so its seven unjudged values (the > steps and host_id) are not checked there; it also confirms none of them repeats a rejected

```bash
.venv/bin/python tools/preflight.py --replay $A/time_trial \
  --solver /solvers/script-analysis/analyze.py
```

### analysis: 8. Reproduce offline (command 3)

Work only on a copy. tools/run.py, even with --offline, rewrites files in the attempt folder. preflight.py --replay needs the copy to sit under a day-NN/ path, or it needs --solver. Expected: equals_key: true with missing: [], unsure: [] and repeats_rejected: [] for all three. The base compares against verdicts.jsonl ("392 accepted of 399 ids", since it has no key.json), so its seven unjudged values (the > steps and host_id) are not checked there; it also confirms none of them repeats a rejected

```bash
.venv/bin/python solvers/script-analysis/plan_codec.py $A/members/host-context.sh
# .../host-context.sh: base64 | reverse+xor_3a
#   plan: v=1|steps=decode_configuration,return_configuration|adapter=readonly_configuration|stage_count=1|campaign_id=campaign-304d1b2abb|
#   label: base64_chunks|reverse_then_xor|3a
# (the plan ends after campaign_id: host_id is cut off)
.venv/bin/python -c "
import sys, pathlib; sys.path.insert(0, 'solvers/script-analysis')
import lang_sh
print(lang_sh._whole_plan(pathlib.Path('$A/members/host-context.sh').read_text()).get('host_id'))"
# host-304d1b2abb   (variant-specific)
```

## Lessons Learned

- The 393 confident answers went out as one batch and were rejected (09:00:02.9).
- Bisection by component, field and halves then banked 387 and named six bad
- The five unsure role and attack keys were held back for the second pass.
- The _dev name collision. The lane owner and the complex racer were
- The teammate's close. The base went CORRECT without our key, so the gate
- Where the 25 minutes went. Between 09:00:47 (392 banked) and 09:26:33
- Read each new question's answer_format.syntax before trusting a plan
- When a new language arrives, check how it concatenates literals (Bash: quoted

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-06/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-06/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
