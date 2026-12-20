---
id: h7ctf-2026-quals-deep-freeze
name: H7CTF 2026 Quals — Deep Freeze
description: # Deep Freeze **Category:** Forensics · **Difficulty:** Hard · **Points:** 500 **Flag:** `<REDACTED_FLAG>` ## Challenge Description > At 03:14 the ransomware reached St. Cascade General, and by the time responders made the > nurses' station it was still chewing through patient files. They froze the workstation where > it stood and only then cut the power. > > Catch a thief mid-reach and they are still holding what they grabbed. Author: abu ## Overview / TL;DR We're handed a RAM snapshot of a machine that got pulled mid-attack, while the ransomware process was still alive. Because the process w
category: forensics
triggers: [deep freeze, challenge description, overview tl dr, initial analysis, the vulnerability core concept, exploitation, key takeaways, h7ctf, quals, deep]
tools: [Volatility]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-tech-deep-freeze-f7be575d
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# H7CTF 2026 Quals — Deep Freeze

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-deep-freeze-f7be575d.json` (`TECH-189D7F245B0315D9`)
**Source validation:** `imported`

## When to use

- Deep Freeze
- Challenge Description
- Overview / TL;DR
- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation
- Key Takeaways

## Steps

### 1. Challenge Description

> At 03:14 the ransomware reached St. Cascade General, and by the time responders made the > nurses' station it was still chewing through patient files. They froze the workstation where > it stood and only then cut the power. > > Catch a thief mid-reach and they are still holding what they grabbed. Author: abu

**Expected:** Produce the intermediate result or answer described here.

### 2. Overview / TL;DR

We're handed a RAM snapshot of a machine that got pulled mid-attack, while the ransomware process was still alive. Because the process was still running (not just present on disk), its command line, environment variables, and the file it was actively working on were all still sitting in physical memory. A plain `grep` for the flag format across the raw memory image found it — no decryption, no symbol resolution, no Volatility plugin wizardry required.

**Expected:** Produce the intermediate result or answer described here.

### 3. Initial Analysis

The handout was `memory.lime.zst` — a Zstandard-compressed LiME (Linux Memory Extractor) capture, about 1.34 GiB compressed and roughly 16 GiB decompressed. (That file is **not** included in this repo — it's far too large to publish, and the point of this writeup is the technique, not the blob.) First, check what we're dealing with before committing disk space to it: Then decompress (do this somewhere with 16+ GiB free — a compute box, not a laptop): The start of the decompressed file carries the LiME signature (`EMiL` in byte order), confirming it's a genuine memory capture and not a red herring. Running Volatility's banner scanner identified the box as Ubuntu Linux on a `7.0.0-1011-gcp` kernel: Full process/VAD analysis on a Linux image needs matching kernel symbols (a profile built for that exact kernel version), which is a time sink. Before going down that road, it's worth trying the cheapest possible check first.

```python
/usr/bin/zstd -lv memory.lime.zst

/usr/bin/zstd -d memory.lime.zst -o memory.lime
file memory.lime

vol -f memory.lime banners.Banners
```

**Expected:** Produce the intermediate result or answer described here.

### 4. The Vulnerability / Core Concept

This isn't a "vulnerability" in the exploit sense — it's a forensics truism: **a memory capture freezes whatever a process is holding onto at that instant.** If a program was caught mid-execution, its command-line arguments, environment variables, and any file contents or secrets it had loaded are all recoverable by scanning the raw bytes of the capture, string by string, exactly as if you were running `strings` or `grep` on any other file. Here, the ransomware's flag/token value had been passed into the live process. Since RAM pages don't get securely wiped just because someone cut the power (and definitely not before a forensic snapshot is taken), that secret was still sitting in plaintext in at least three separate places in the image. The challenge is really testing whether you reach for the 10-minute kernel-symbol rabbit hole first, or try the 10-second `grep` first.

**Expected:** Produce the intermediate result or answer described here.

### 5. Exploitation

Skip the Volatility profile chase and search the raw image directly for the flag format. `grep -a` tells grep to treat the binary file as text, `-o` prints only the matching text, and `-b` prints the byte offset of each match: This returned many hits. A hit on just the opening `<REDACTED_FLAG>'t proof by itself — it could be a stale test string, a partial copy, or a decoy. The right move is to pull the surrounding context for each offset and see what kind of structure it's embedded in: Three independent contexts all pointed at the same value: 1. **Patient-record PDF text** near offset `3401805187`: `Recovery token=<REDACTED_SECRET> surrounded by ordinary PDF content. 2. **A shell command line** near offset `3610247913` launching `ransomware_footprint.py` with `FLAG='<REDACTED_FLAG>'` set on invocation. 3. **The process's own environment block** near offset `5029904035`, with `FLAG=<REDACTED_FLAG>` sitting next to familiar variables like `SHELL`, `PWD`, and `HOME`. There's also a decoy:

```python
LC_ALL=C grep -aob '<REDACTED_FLAG>' memory.lime | head

python3 - <<'PY'
with open('memory.lime', 'rb') as f:
    for offset in (3401805187, 3610247913, 5029904035):
        f.seek(offset - 40)
        print(offset, repr(f.read(160)))
PY
```

**Expected:** Produce the intermediate result or answer described here.

### 6. Key Takeaways

- When you have a memory capture, try the dumbest, cheapest thing first: `grep -aob` the raw image for the flag format before building a full Volatility profile. It costs seconds and often just works when the target process was caught alive. - Don't trust a single string match — pull context around each hit. A string that merely *looks* like a flag could be a fallback default, a comment, or test data (as it was here). - Cross-referencing multiple independent memory artifacts (file content, command line, environment variables) that all agree on the same value is a good way to confirm you've found the real answer versus a decoy. - `zstd -lv` before decompressing tells you how much disk space you actually need — useful when a capture might be double-digit GiB once expanded.

**Expected:** Produce the intermediate result or answer described here.

## Placeholders to review

`LC_ALL`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
