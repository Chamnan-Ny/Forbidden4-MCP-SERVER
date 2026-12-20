# Node by Node (Day 7, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40CC2ACF440C69C2`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-07/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt, the same for all three modes: Eight Node.js operation graphs that will never execute. Spot the indirect expansions and token fragmentation, then sort each graph into its role — benign, staging, dropping, downloading, uploading, launching, scheduled, or multi-stage — from the final bytes alone. What is delivered. The base and the Time Trial deliver one evidence.zip (base SHA-256 5e2cadf1…40c61038, variant-specific; the sha256 field of attempt.json). The zip itself is plain, but every member is AES-encrypted (method 99) with the password infected. It holds 61 members: the 60 specimens the questions name, plus invoke-python-stage.ps1, which no question asks about. The Mastery delivers one plain zip (script-analysis-day-07-node-operation-graphs-mastery.zip) that holds evidence-01.zip and evidence-02.zip. Each inner zip has the same layout as the base evidence.zip, again with memb

## Concept

Sixty inert script specimens in seven languages, 469 questions. Day 7 added eight Node.js ES modules (.mjs, 56 questions) and two "advanced Bash syntax" fixtures (.sh, 14 questions) to the PowerShell, JScript, Batch, VBScript, Python and Bash sets of Days 1 to 6. Every new file stores one encoded plan in a Material_ literal and names its own codec in a Codec_ literal beside it. Most answers are fields of that plan. The role and the ATT&CK technique are the judge's names for the plan's step list. Nothing has to run. Notes on the table: The times come from the at stamps of the CORRECT rows in the three verdicts.jsonl files (09:01:52.1, 09:03:04.4 and 09:04:17.9), cut to the second. The opener

## Objective

Reproduce the documented solution for Node by Node (Day 7, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: get the files out without running anything
- Step 2: read the specimen's shape
- Step 3: decode the plan from the label
- Step 3: decode the plan from the label (command 2)

## Tools

python, strings, file

## Phases

### analysis: Step 1: get the files out without running anything

On a Mastery delivery, unpack the outer zip without a password first, then each evidence-0N.zip with -pinfected.

```bash
7zz x -aoa -pinfected -o/tmp/sa7-7z evidence.zip '*.mjs' indirect-expansion.sh token-fragmentation.sh
```

### analysis: Step 2: read the specimen's shape

Every Node file has the same template. Here is node-remote-write.mjs from the base, shortened: What to look for: Material_ is the encoded plan. In every saved delivery it is one quoted string literal. The string holds plain encoded text (base64, hex, %HH runs, comma-separated decimals), a JSON array (quoted hex bytes, "[\"4d\",\"06\",…]", in the base node-schedule-descriptor.mjs; plain numbers, "[132,157,154,…]", for decimal_array and json_numbers), or a run of \\xHH or \\uHHHH escapes. Codec_ i

```js
const moduleShape = Object.freeze({ format: "esm" });
export {};
const Material_2ba88a3a = "736a6d2e6534…3d73706574737c313d76";
const Codec_2ba88a3a = "hex_buffer|reverse_bytes|";
function load_2ba88a3a()   { return [...Buffer.from(Material_2ba88a3a, "hex")]; }
function decode_2ba88a3a(item1) { return [...item1].reverse(); }
async function plan_2ba88a3a() { … return Object.freeze({ operation: "download",
    transport: "http_to_stream", destination: fields.file_path, url: fields.url }); }
if (process.env.HUNTRESS_INSPECT_ONLY === "1") console.log(await inspect_2ba88a3a());
```

**Expected:** returns is not a safe source.

### exploitation: Step 3: decode the plan from the label

The representations seen on the new files across the seven saved deliveries (the base, two Time Trial variants, two Mastery variants with two sets each): Node files: base64_literal, base64_chunks (in all seven saved deliveries one plain base64 string, read with Buffer.from(…, "base64") exactly like base64_literal), hex_buffer, hex_array, escaped_octets, unicode_escapes, percent_hex, decimal_array, json_numbers, and reversed_decimal (decimal list in reverse order). Advanced Bash files: base64_lit

```python
# decode_plan.py FILE: print the plan hidden in a Day 7 Material_/Codec_ specimen (reads text, runs nothing)
import base64, re, sys
src = open(sys.argv[1], encoding="utf-8").read()
mat = re.search(r"Material_\w+\s*=\s*['\"](.*)['\"];?\s*$", src, re.M).group(1)
label = re.search(r"Codec_\w+\s*=\s*['\"](.*?)['\"]", src).group(1)
rep, tr, key = (label.split("|") + ["", ""])[:3]
if rep == "xor_hex":                     # two-part form: hex text xor one key byte
    rep, tr, key = "hex_buffer", "single_byte_xor", tr
s = mat.replace('\\"', '"')
if rep.startswith("base64"):      b = base64.b64decode("".join(re.findall(r"[A-Za-z0-9+/=]", s)))
elif rep == "reversed_base64":    b = base64.b64decode(s[::-1])
elif rep in ("hex_buffer", "hex_compact"): b = bytes.fromhex(s)
elif rep == "hex_array":          b = bytes(int(x, 16) for x in re.findall(r"\b[0-9a-fA-F]{2}\b", s))
elif rep == "escaped_octets":     b = bytes(int(x, 16) for x in re.findall(r"\\x([0-9a-fA-F]{2})", s))
elif rep == "percent_hex":        b = bytes(int(x, 16) for x in s.split("%") if x)
elif rep == "unicode_escapes":    b = bytes(int(x, 16) for x in re.findall(r"\\u([0-9a-fA-F]{4})", s))
elif rep == "reversed_decimal":   b = bytes(int(x) for x in re.findall(r"\d+", s))[::-1]
else:                             b = bytes(int(x) for x in re.findall(r"\d+", s))   # decimal_array, json_numbers, decimal_csv
k = [int(x, 16) for x in key.split(",") if x]
if tr == "reverse_bytes":         b = b[::-1]
elif tr == "single_byte_xor":     b = bytes(x ^ k[0] for x in b)
elif tr == "reverse_then_xor":    b = bytes(x ^ k[0] for x in b)[::-1]
elif tr == "repeating_key_xor":   b = bytes(x ^ k[i % len(k)] for i, x in enumerate(b))
elif tr == "add_modulo_256":      b = bytes((x - k[0]) % 256 for x in b)
elif tr == "subtract_modulo_256": b = bytes((x + k[0]) % 256 for x in b)
elif tr == "rolling_xor":         b = bytes(x ^ p for x, p in zip(b, [k[0]] + list(b[:-1])))
print(label, "->", b.decode("ascii"))
```

**Expected:** output byte is the stored byte xor the previous stored byte, with the seed standing in for the byte before the first.

### exploitation: Step 3: decode the plan from the label (command 2)

The representations seen on the new files across the seven saved deliveries (the base, two Time Trial variants, two Mastery variants with two sets each): Node files: base64_literal, base64_chunks (in all seven saved deliveries one plain base64 string, read with Buffer.from(…, "base64") exactly like base64_literal), hex_buffer, hex_array, escaped_octets, unicode_escapes, percent_hex, decimal_array, json_numbers, and reversed_decimal (decimal list in reverse order). Advanced Bash files: base64_lit

```bash
for f in /tmp/sa7-7z/*; do python3 -I /tmp/sa7-decode-plan.py "$f"; done
```

**Expected:** output byte is the stored byte xor the previous stored byte, with the seed standing in for the byte before the first.

### exploitation: Step 3: decode the plan from the label (command 3)

The representations seen on the new files across the seven saved deliveries (the base, two Time Trial variants, two Mastery variants with two sets each): Node files: base64_literal, base64_chunks (in all seven saved deliveries one plain base64 string, read with Buffer.from(…, "base64") exactly like base64_literal), hex_buffer, hex_array, escaped_octets, unicode_escapes, percent_hex, decimal_array, json_numbers, and reversed_decimal (decimal list in reverse order). Advanced Bash files: base64_lit

Documented artifact:
hex_array|single_byte_xor|3b -> v=1|steps=build_schedule,register_descriptor|adapter=systemd_descriptor|stage_count=1|campaign_id=NODE-F4B47021|schedule_path=/etc/cron.d/node-f4b470
escaped_octets|rolling_xor|dd -> v=1|steps=profile_host,acquire_remote,write_file,change_mode,dispatch_process|adapter=fetch_platform_fallback|stage_count=5|campaign_id=NODE-4C260462|url=https://node-4c26046275a3.example.invalid/api|user_agent=NodeAudit/4c26|file_path=/tmp/huntress-node/.stage-4c26046275a3.mjs|arch_probe=process.arch|service_name=node-4c2604.service
base64_literal| -> v=1|feature=indirect_expansion|primitive=parameter_indirection|campaign_id=BASHX-F434AEA9|stage_count=1|steps=recognize_syntax,reconstruct_intent

**Expected:** output byte is the stored byte xor the previous stored byte, with the seed standing in for the byte before the first.

### analysis: 8. Reproduce offline

Work only on a copy. tools/run.py, even with --offline, rewrites files in the attempt folder. preflight.py --replay wants the copy under a day-NN/ path, or a --solver. Expected: equals_key: true, missing: [], unsure: [] and repeats_rejected: [] for all five. The three solved ones compare against key.json [A] (469, 469 and 938 answers). The two failed variants compare against verdicts.jsonl ("462 accepted of 469 ids" and "931 accepted of 938 ids"), so their seven unjudged Bash answers are checked

```bash
cd ~/huntress-ctf
rm -rf /tmp/sa7-replay && mkdir -p /tmp/sa7-replay/day-07
cp -R challenges/day-07/script-analysis-day-07-node-operation-graphs /tmp/sa7-replay/day-07/
A=/tmp/sa7-replay/day-07/script-analysis-day-07-node-operation-graphs

# Replay the solver against the judged answers (no request is made)
.venv/bin/python tools/preflight.py --replay $A            --solver solvers/script-analysis/analyze.py
.venv/bin/python tools/preflight.py --replay $A/time_trial --solver solvers/script-analysis/analyze.py
.venv/bin/python tools/preflight.py --replay $A/mastery    --solver solvers/script-analysis/analyze.py

# The two variants that failed live (compared with their verdicts.jsonl)
.venv/bin/python tools/preflight.py --replay $A/time_trial/history/ --solver solvers/script-analysis/analyze.py
.venv/bin/python tools/preflight.py --replay $A/mastery/history/ --solver solvers/script-analysis/analyze.py
```

### analysis: 8. Reproduce offline (command 2)

Work only on a copy. tools/run.py, even with --offline, rewrites files in the attempt folder. preflight.py --replay wants the copy under a day-NN/ path, or a --solver. Expected: equals_key: true, missing: [], unsure: [] and repeats_rejected: [] for all five. The three solved ones compare against key.json [A] (469, 469 and 938 answers). The two failed variants compare against verdicts.jsonl ("462 accepted of 469 ids" and "931 accepted of 938 ids"), so their seven unjudged Bash answers are checked

```bash
.venv/bin/python tools/preflight.py --replay $A/time_trial/history/ \
  --solver /solvers/script-analysis/analyze.py
```

### analysis: 8. Reproduce offline (command 3)

Work only on a copy. tools/run.py, even with --offline, rewrites files in the attempt folder. preflight.py --replay wants the copy under a day-NN/ path, or a --solver. Expected: equals_key: true, missing: [], unsure: [] and repeats_rejected: [] for all five. The three solved ones compare against key.json [A] (469, 469 and 938 answers). The two failed variants compare against verdicts.jsonl ("462 accepted of 469 ids" and "931 accepted of 938 ids"), so their seven unjudged Bash answers are checked

```bash
7zz x -aoa -pinfected -o/tmp/sa7-7z $A/artifact/evidence.zip '*.mjs' indirect-expansion.sh token-fragmentation.sh
.venv/bin/python solvers/script-analysis/plan_codec.py /tmp/sa7-7z/node-staged-chain.mjs
#   plan: v=1|steps=profile_host,…|arch_probe=process.arch|      (service_name cut off)
.venv/bin/python solvers/script-analysis/plan_codec.py /tmp/sa7-7z/node-schedule-descriptor.mjs
#   NO PLAN RECOVERED
.venv/bin/python solvers/script-analysis/label_plan.py /tmp/sa7-7z/node-staged-chain.mjs /tmp/sa7-7z/indirect-expansion.sh
#   {... 'service_name': 'node-4c2604.service'}  and  {'v': '1', 'feature': 'indirect_expansion', ...}   (variant-specific)
```

## Lessons Learned

- A crib that assumed the plan starts with steps. The Day 5 and 6 plan
- Bytes inside a JSON string inside a JS string. The base
- Piece grading cut a whole literal. One \\x.. literal assigned to
- Decoding by the label alone was brittle. The first version decoded
- Time Trial start 1 failed on xor_hex|cd, a label with a different shape.
- Mastery start 1 failed on reversed_base64|, which was in neither table.
- The owner's notes.md says that in the same work, before the Mastery,
- The gate could not see the Mastery's new label. Both Time Trial variants

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-07/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-07/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
