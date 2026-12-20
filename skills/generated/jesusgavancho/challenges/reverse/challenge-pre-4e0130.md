---
id: challenge-pre-4e0130
name: pre
description: x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features; it is the state in which modern operating systems execute. Most operating systems on the x86/x64 p
category: reverse
triggers: [pre, decompilation, unknown]
tools: [radare2]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-51fbdf4f6d60
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# pre

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-51fbdf4f6d60.json` (`TECH-702279FD5B9F320E`)
**Source validation:** `imported`

## When to use

- pre
- decompilation
- Unknown

## Steps

### 1. x86 and x64

x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features Documented artifact: xor al, al mov ebx, edi repne scasb sub edi, ebx

**Expected:** TBD

### 2. x86 and x64 (command 2)

x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features Documented artifact: mov edi, [ebp+8] ; edi = [ebp+8] (address of a str) mov edx, edi ; edx = edi (duplicate address) xor eax, eax ; eax = 0 (null-byte) or ecx, 0FFFFFFFFh ; ecx = -1 (no. of repititions) repne scasb ; while(edi!=null && ecx!=0) { edi++; ecx--; } add ecx, 2 ; ecx+=2 (starting at -1 and null byte) neg ecx ; ecx = -ecx (length of string is positive) mov al, [ebp+0Ch] ; al = [ebp+0Ch] (value of a chr) mov edi, edx ; edi = edx (back to original str) rep stosb ; while(ecx!=0) { edi=a

**Expected:** TBD

### 3. x86 and x64 (command 3)

x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features Documented artifact: IMUL reg/mem — Same as MUL (stored in AX, DX:AX, EDX:EAX) IMUL reg1, reg2/mem — reg1 = reg1 * reg2/mem IMUL reg1, reg2/mem, imm — reg1 = reg2 * imm

**Expected:** TBD

### 4. ARM

ARM families and architectures (source): History: The Wikipedia article on arm seems interesting. Arm, previously Advanced RISC Machine, originally Acorn RISC Machine. Keil is a German software subsidiary of ARM. The first version of the architecture was introduced in 1985, starting from ARMv1 to the latest ARMv8-a. While Intel and AMD manufacture their own processors, ARM licenses these designs to a number of companies. Additional extensions can be added to the processor which can also be licen Documented artifact: STM R1, {R6-R10} ; store R6-R10 at the address specified by R1 (R6 at R1, R7 at R1+4 and so on) STM R2, {R3,R4} ; non-consecutive registers can also be stored STM R1!, {R6-R10} ; store as before, and update R1 to address after R10

**Expected:** ; read coprocessor 15’s C2/C0 register using opcode 0/0 and store the result in the general-purpose register R0 MRC p15, 0, r0, c2, c0, 0 ; save translation base register (TTBR) in r0 ... $ as program.s -o program.o $ ld program.o -o program ... STR Ra, [Rb, imm] LDR Ra, [Rc, imm] ... STR Ra, [Rb, Rc] LDR Ra, [Rb, Rc]

### 5. ARM (command 2)

ARM families and architectures (source): History: The Wikipedia article on arm seems interesting. Arm, previously Advanced RISC Machine, originally Acorn RISC Machine. Keil is a German software subsidiary of ARM. The first version of the architecture was introduced in 1985, starting from ARMv1 to the latest ARMv8-a. While Intel and AMD manufacture their own processors, ARM licenses these designs to a number of companies. Additional extensions can be added to the processor which can also be licen Documented artifact: LDR R3, [R0] ; R3 = *R0 STR R3, [R4] ; *R4 = R3;

**Expected:** ; read coprocessor 15’s C2/C0 register using opcode 0/0 and store the result in the general-purpose register R0 MRC p15, 0, r0, c2, c0, 0 ; save translation base register (TTBR) in r0 ... $ as program.s -o program.o $ ld program.o -o program ... STR Ra, [Rb, imm] LDR Ra, [Rc, imm] ... STR Ra, [Rb, Rc] LDR Ra, [Rb, Rc]

### 6. ARM (command 3)

ARM families and architectures (source): History: The Wikipedia article on arm seems interesting. Arm, previously Advanced RISC Machine, originally Acorn RISC Machine. Keil is a German software subsidiary of ARM. The first version of the architecture was introduced in 1985, starting from ARMv1 to the latest ARMv8-a. While Intel and AMD manufacture their own processors, ARM licenses these designs to a number of companies. Additional extensions can be added to the processor which can also be licen Documented artifact: LDR Ra, [Rb, Rc, ] STR Ra, [Rb, Rc, ] LDR.W R2, [R0,R3,LSL#2] ; example

**Expected:** ; read coprocessor 15’s C2/C0 register using opcode 0/0 and store the result in the general-purpose register R0 MRC p15, 0, r0, c2, c0, 0 ; save translation base register (TTBR) in r0 ... $ as program.s -o program.o $ ld program.o -o program ... STR Ra, [Rb, imm] LDR Ra, [Rc, imm] ... STR Ra, [Rb, Rc] LDR Ra, [Rb, Rc]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
