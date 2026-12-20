# Day 19, Script Analysis: Sharp Practice (managed-assembly-bridge)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC779695CCC3163A`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-19/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (attempt.json, name 📜 Sharp Practice): A Roslyn C# script and an inline ASPX host act as a bridge that carries managed code back into the script corpus. Recover their layered configuration, resolve each static handoff, and work out where the bridge actually leads. Delivery. One artifact, evidence.zip, SHA-256 e1d310a9c5b739906fb0a4ad347b5cdcfc5ae1721689f0667aad7eedbace0471 (variant-specific). It is an AES-encrypted zip of 137 entries, every one encrypted, with the lane's usual password infected. Questions name 136 of the entries. The 137th is invoke-python-stage.ps1, the handoff helper that has come with every delivery since Day 5 and that no question names. The challenge folder has an extracted copy under members/. Questions. There are 1249, counted from the base attempt.json. Every one is normalised with trim. The Time Trial ladder groups the questions by component (the groups=

## Concept

Script Analysis is a cumulative lane. Each day's evidence.zip re-asks every earlier specimen on a fresh variant and adds one new family. Day 19 added C# script (.csx): five specimens with 11 questions each, 55 new ids out of 1249. Four of them are ordinary polyglot-csharp_script-.csx files. Layer 1, the opener that runs with no model, read those four with the armed solver. The fifth, host-aspx-inline-csharp-csharp-script.csx, is an ASPX page. It holds the whole C# script inside one escaped C# string literal, and the armed reader refused it. A lane agent wrote a live-fix file (shapes_csx.py), and two probes settled the base. The Time Trial and the Mastery each closed at their first start. The

## Objective

Reproduce the documented solution for Day 19, Script Analysis: Sharp Practice (managed-assembly-bridge) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. The shape of the new specimens
- Step 1: open the archive
- Step 2: find the descriptor and decode it by its tag
- Step 2: find the descriptor and decode it by its tag (command 2)

## Tools

python, strings, file, git

## Phases

### analysis: 2. The shape of the new specimens

All five .csx files carry a version-3 tagged descriptor, the format the polyglot families have used since Day 8. The same plan is written twice: 1. a tagged comment, // HUNTRESS_ANALYSIS_V1:-, where names the encoding; 2. a C# string, string descriptor_ = "";, holding the same payload. Between them stand #nullable enable and using System.Collections.Generic;, and a last line wraps the string in a dictionary (IReadOnlyDictionary BuildPlan_() => new Dictionary { ["descriptor"] = descriptor_ };). N

Documented artifact:

private static readonly string EmbeddedCsx_4e8084fd = "// HUNTRESS_ANALYSIS_V1:HEX-763d33...\n#nullable enable\nusing System.Collections.Generic;\nstring descriptor_4e8084fd = \"763d33...\";\nIReadOnlyDictionary BuildPlan_4e8084fd() => ...;\n";
protected string InertRequest_4e8084fd(string action) { return "modeled:" + action; }

**Expected:** shown with our variant's payloads): The host specimen is different.

### analysis: Step 1: open the archive

The zip is AES-encrypted, so macOS unzip cannot read it. pyzipper in the repository's virtualenv can. Extract into a fresh, empty directory, because these are untrusted files:

```bash
cd ~/huntress-ctf
S=$(mktemp -d /tmp/sa19.XXXX)
.venv/bin/python -I - "$S/x" <<'EOF'
import sys, pyzipper
z = pyzipper.AESZipFile("challenges/day-19/script-analysis-day-19-managed-assembly-bridge/artifact/evidence.zip")
z.setpassword(b"infected")
z.extractall(sys.argv[1])
print(len(z.namelist()), "entries")
EOF
ls "$S/x" | grep csx
```

### exploitation: Step 2: find the descriptor and decode it by its tag

Look for HUNTRESS_ANALYSIS_V. The word after the colon is the tag, and the text after the first - is the payload. Each tag decodes with standard tools (on macOS, base64 -D; on Linux, base64 -d): On the host file, the character class [0-9a-f]* stops at the backslash of the escaped \n. By hand, that is all the unescaping the comment copy needs. Every command prints one |-separated plan. Here is the host's (variant-specific):

```bash
cd "$S/x"
# HEX (downloader, and the host)
grep -o 'HUNTRESS_ANALYSIS_V1:HEX-[0-9a-f]*' host-aspx-inline-csharp-csharp-script.csx | cut -d- -f2 | xxd -r -p
# FRAG: drop the dots first
grep -o 'HUNTRESS_ANALYSIS_V1:FRAG-[0-9a-f.]*' polyglot-csharp_script-benign-utility.csx | cut -d- -f2 | tr -d . | xxd -r -p
# B64
grep -o 'HUNTRESS_ANALYSIS_V1:B64-[A-Za-z0-9+/=]*' polyglot-csharp_script-launcher.csx | cut -d- -f2 | base64 -D
# HB64: hex first, then base64
grep -o 'HUNTRESS_ANALYSIS_V1:HB64-[0-9a-f]*' polyglot-csharp_script-staged-chain.csx | cut -d- -f2 | xxd -r -p | base64 -D
```

### exploitation: Step 2: find the descriptor and decode it by its tag (command 2)

Look for HUNTRESS_ANALYSIS_V. The word after the colon is the tag, and the text after the first - is the payload. Each tag decodes with standard tools (on macOS, base64 -D; on Linux, base64 -d): On the host file, the character class [0-9a-f]* stops at the backslash of the escaped \n. By hand, that is all the unescaping the comment copy needs. Every command prints one |-separated plan. Here is the host's (variant-specific):

Documented artifact:
v=3|language=csharp_script|role=staged_chain|verdict=suspicious|attack=T1059|adapter=operation_graph|
host_profile=aspx_inline_csharp|obfuscation_profile=plain_hex|stage_profile=single_descriptor|
next_language=jscript|stage_count=2|steps=decode_configuration,return_configuration|
campaign_id=CSHARP_SCRIPT-7f5c5dc7|url=https://csharp_script-7f5c5dc76d.example.invalid/stage|
file_path=/tmp/huntress-csharp_script/.7f5c5dc76d8d8501.stage

### analysis: Step 3: check the second copy

A plan is trusted only when both copies agree. For the host, the descriptor literal sits behind \": It gives the same 15 fields. On every .csx specimen of all seven deliveries (base, Time Trial and five Mastery sets), the comment payload and the literal payload were byte-for-byte equal.

```bash
grep -o 'descriptor_[0-9a-f]* = \\"[0-9a-f]*' host-aspx-inline-csharp-csharp-script.csx | sed 's/.*"//' | xxd -r -p | tr '|' '\n'
```

### analysis: 8. Reproduce offline

These commands make no Game Master request, and they never run a tool inside the saved attempt: each works on a copy in a fresh temporary directory. Run them from the repository root. Replay the base, the Time Trial and the Mastery with today's solver, and compare with key.json: Expected: RUN result=offline remaining=- unsure=0 missing=0 infra=false and 1249 ids in key.json, 1249 equal, differ: []. For the timed modes, copy "$C/time_trial" or "$C/mastery" to "$S/", pass the id script-analysis-da

```bash
cd ~/huntress-ctf
S=$(mktemp -d /tmp/sa19.XXXX)
C=challenges/day-19/script-analysis-day-19-managed-assembly-bridge
cp -R "$C" "$S/base"
.venv/bin/python tools/run.py script-analysis-day-19-managed-assembly-bridge solvers/script-analysis/analyze.py \
  --offline "$S/base" --no-save > "$S/base.out" 2> "$S/base.err"
grep -E '^(timing|RUN)' "$S/base.out"
.venv/bin/python -I - "$S/base.out" "$C/key.json" <<'EOF'
import json, re, sys
got = dict(re.findall(r"^  (\S+) = (.*)$", open(sys.argv[1]).read(), re.M))
key = json.load(open(sys.argv[2]))["answers"]
diff = [q for q, v in key.items() if got.get(q) != str(v)]
print(f"{len(key)} ids in key.json, {len(key) - len(diff)} equal, differ: {diff[:5]}")
EOF
```

**Expected:** show 5858e1b:solvers/script-analysis/shapes_csx.

### analysis: 8. Reproduce offline (command 2)

These commands make no Game Master request, and they never run a tool inside the saved attempt: each works on a copy in a fresh temporary directory. Run them from the repository root. Replay the base, the Time Trial and the Mastery with today's solver, and compare with key.json: Expected: RUN result=offline remaining=- unsure=0 missing=0 infra=false and 1249 ids in key.json, 1249 equal, differ: []. For the timed modes, copy "$C/time_trial" or "$C/mastery" to "$S/", pass the id script-analysis-da

```text
mkdir "$S/x" "$S/armed"
.venv/bin/python -I - "$S/x"  solvers/script-analysis | tar -x -C "$S/armed"
for tree in "$S/armed/solvers/script-analysis" solvers/script-analysis; do
  .venv/bin/python -I - "$tree" "$S/x/host-aspx-inline-csharp-csharp-script.csx" <<'EOF'
import sys; sys.path.insert(0, sys.argv[1])
import descriptor
r = descriptor.reading_ex(open(sys.argv[2]).read(), "csx")
print(r.get("why") or r.get("plan"))
EOF
done
rm -rf "$S"
```

**Expected:** show 5858e1b:solvers/script-analysis/shapes_csx.

## Lessons Learned

- 09:00:29: the cause alert (challenges/_logs/ALERTS.log), CAUSE one aspx specimen holds its csx descriptor
- 09:00:38.6: verify.py took its lock on the base (.verify.lock, since).
- 09:00:39: solver.stderr.txt last written, already holding shapes_csx's plan line.
- 09:01:01.004: the bank batch left this machine; 09:01:01.903 the nine plain answers banked.
- 09:01:03.1 and 09:01:04.7: the two probes.
- A85 or ROT47 payloads, whose " or \ the C# literal escapes, so the two copies differ;
- a literal with no tagged comment, for tags with no tag word to name the layer (A85, B36, ROT13, ROT18,
- a SPLIT marker with pieces joined by + or string.Join("", new[] {..}), under A85, B85, Z85, ROT47,

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-19/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-19/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
