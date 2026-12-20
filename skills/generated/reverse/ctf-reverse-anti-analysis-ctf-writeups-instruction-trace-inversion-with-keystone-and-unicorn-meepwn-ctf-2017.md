---
id: ctf-reverse-anti-analysis-ctf-writeups-instruction-trace-inversion-with-keystone-and-unicorn-meepwn-ctf-2017
name: CTF Reverse - Anti-Analysis CTF Writeups - Instruction Trace Inversion with Keystone and Unicorn (MeePwn CTF 2017)
description: UPX-packed binary applies a sequence of arithmetic-only transforms (sub, add, xor, rol, ror) to the flag. No memory side-effects — purely register arithmetic. IDAPython traces non-jump instructions, the sequence is then inverted to recover the flag.
category: reverse
triggers: [instruction trace inversion with keystone and unicorn meepwn, obfuscation, reverse_engineering, ctf, reverse, anti-analysis, writeups, instruction, trace, inversion]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-reverse-anti-analysis-ctf-writeups-instruction-trace-in
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Reverse - Anti-Analysis CTF Writeups - Instruction Trace Inversion with Keystone and Unicorn (MeePwn CTF 2017)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-reverse-anti-analysis-ctf-writeups-instruction-trace-inversion-with-keystone-and-unic-a96dd54.json` (`TECH-1FC55AF20EDAD75C`)
**Source validation:** `imported`

## When to use

- Instruction Trace Inversion with Keystone and Unicorn (MeePwn CTF 2017)
- obfuscation
- reverse_engineering

## Steps

### 1. Recognize Instruction Trace Inversion with Keystone and Unicorn (MeePwn CTF 2017)

UPX-packed binary applies a sequence of arithmetic-only transforms (sub, add, xor, rol, ror) to the flag. No memory side-effects — purely register arithmetic. IDAPython traces non-jump instructions, the sequence is then inverted to recover the flag.

### 2. Instruction Trace Inversion with Keystone and Unicorn (MeePwn CTF 2017)

Apply the documented instruction trace inversion with keystone and unicorn (meepwn ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# IDAPython: collect non-jump instructions in the obfuscated routine
import idaapi, idc

def trace_transforms(start_ea, end_ea):
    instructions = []
    ea = start_ea
    while ea < end_ea:
        mnem = idc.print_insn_mnem(ea)
        if mnem not in ('jmp', 'je', 'jne', 'call', 'ret'):
            instructions.append((ea, mnem, idc.print_operands(ea)))
        ea = idc.next_head(ea)
    return instructions

transforms = trace_transforms(0x401000, 0x401200)

# Invert: reverse order, swap add/sub and rol/ror
inverse_map = {'add': 'sub', 'sub': 'add', 'rol': 'ror', 'ror': 'rol', 'xor': 'xor'}
inverted = [(mnem, op) for (_, mnem, op) in reversed(transforms)]
inverted = [(inverse_map.get(m, m), op) for m, op in inverted]
```

### 3. Instruction Trace Inversion with Keystone and Unicorn (MeePwn CTF 2017) (implementation 2)

Apply the documented instruction trace inversion with keystone and unicorn (meepwn ctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Assemble inverted instructions with Keystone, emulate with Unicorn
from keystone import *
from unicorn import *
from unicorn.x86_const import *

ks = Ks(KS_ARCH_X86, KS_MODE_64)
uc = Uc(UC_ARCH_X86, UC_MODE_64)

asm_src = '\n'.join(f'{mnem} {op}' for mnem, op in inverted)
encoding, _ = ks.asm(asm_src)

CODE_BASE = 0x400000
uc.mem_map(CODE_BASE, 0x10000)
uc.mem_write(CODE_BASE, bytes(encoding))

# Set initial register state to the observed output value
uc.reg_write(UC_X86_REG_RAX, known_output)
uc.emu_start(CODE_BASE, CODE_BASE + len(encoding))
flag_bytes = uc.reg_read(UC_X86_REG_RAX).to_bytes(8, 'little')
```

## Placeholders to review

`KS_ARCH_X86`, `KS_MODE_64`, `UC_ARCH_X86`, `UC_MODE_64`, `CODE_BASE`, `UC_X86_REG_RAX`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
