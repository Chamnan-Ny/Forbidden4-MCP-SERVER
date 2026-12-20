# CTF Forensics - Linux and Application Forensics - Python In-Memory Source Recovery via pyrasite (Insomni'hack 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62114B694E061B84`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#python-in-memory-source-recovery-via-pyrasite-insomnihack-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When a Python process has its source file deleted but is still running, attach to it with pyrasite-shell and decompile code objects from memory.

## Concept

Apply the documented Python In-Memory Source Recovery via pyrasite (Insomni'hack 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Python In-Memory Source Recovery via pyrasite (Insomni'hack 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- When a Python process has its source file deleted but is still running, attach to it with pyrasite-shell and decompile code objects from memory.
- Python In-Memory Source Recovery via pyrasite (Insomni'hack 2017)

## Tools

python, file, uncompyle6

## Phases

### analysis: Recognize Python In-Memory Source Recovery via pyrasite (Insomni'hack 2017)

When a Python process has its source file deleted but is still running, attach to it with pyrasite-shell and decompile code objects from memory.

### exploitation: Python In-Memory Source Recovery via pyrasite (Insomni'hack 2017)

Apply the documented python in-memory source recovery via pyrasite (insomni'hack 2017) technique with challenge-specific parameters and inspect the result.

```bash
# 1. Find the running Python process
pgrep -f "python"

# 2. Attach with pyrasite (requires ptrace permissions)
pyrasite-shell 

# 3. Inside the pyrasite shell, enumerate and decompile functions:
# uncompyle6.main exposes decompile()/decompile_file()/main() (no `uncompyle` entry point);
# Py3 functions carry __code__, and uncompyle6 only supports <= 3.8 bytecode.
import sys, uncompyle6
# List all global variables and functions
for name, obj in list(globals().items()):
    if hasattr(obj, '__code__'):
        print(f"\n=== {name} ===")
        uncompyle6.main.decompile(obj.__code__, sys.version_info[:3], sys.stdout)

# 4. Also check for variables containing secrets
print(globals())  # May contain flags, keys, etc.
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#python-in-memory-source-recovery-via-pyrasite-insomnihack-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
