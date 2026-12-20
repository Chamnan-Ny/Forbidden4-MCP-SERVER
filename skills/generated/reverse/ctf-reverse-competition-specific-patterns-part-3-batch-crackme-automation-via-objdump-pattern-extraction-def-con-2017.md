---
id: ctf-reverse-competition-specific-patterns-part-3-batch-crackme-automation-via-objdump-pattern-extraction-def-con-2017
name: CTF Reverse - Competition-Specific Patterns (Part 3) - Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)
description: Solve hundreds of identical-structure crackmes by scripting objdump to extract comparison values and arithmetic operations, computing keys without execution.
category: reverse
triggers: [batch crackme automation via objdump pattern extraction def , decompilation, reverse_engineering, ctf, reverse, competition-specific, patterns, part, batch, crackme]
tools: [python, objdump]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-reverse-competition-specific-pattern-batch-crackme-auto
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Reverse - Competition-Specific Patterns (Part 3) - Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-reverse-competition-specific-pattern-batch-crackme-automation-via-objdump-pattern-extra-619e576.json` (`TECH-3EFA5FF065B8E9F0`)
**Source validation:** `imported`

## When to use

- Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)
- decompilation
- reverse_engineering

## Steps

### 1. Recognize Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)

Solve hundreds of identical-structure crackmes by scripting objdump to extract comparison values and arithmetic operations, computing keys without execution.

### 2. Batch Crackme Automation via objdump Pattern Extraction (DEF CON 2017)

Apply the documented batch crackme automation via objdump pattern extraction (def con 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Simple variant: extract CMP immediates directly
objdump -M intel -d $binary | grep -P "cmp\s+rdi" | \
    grep -oP "0x\w{1,2}" | xxd -r -p

# Complex variant: parse add/sub/cmp chains and reverse-compute
# Each binary: series of add/sub rdi,N then cmp rdi,target
# Reverse: start from target, undo operations in reverse order
python3 <<'EOF'
import subprocess, re, glob
for binary in sorted(glob.glob("crackmes/*")):
    asm = subprocess.check_output(["objdump", "-M", "intel", "-d", binary]).decode()
    ops = re.findall(r'(add|sub)\s+rdi,(0x\w+)', asm)
    target = int(re.search(r'cmp\s+rdi,(0x\w+)', asm).group(1), 16)
    # Reverse operations
    for op, val in reversed(ops):
        val = int(val, 16)
        target = (target - val) if op == 'add' else (target + val)
    print(chr(target & 0xff), end='')
EOF
```

## Placeholders to review

`CMP`, `EOF`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
