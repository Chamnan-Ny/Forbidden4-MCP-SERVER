---
id: gap-reverse-custom-vm
name: Custom VM reversing
description: Map a dispatch loop, dump bytecode/rodata, and identify the validation path.
category: reverse
triggers: [custom vm, bytecode, dispatch, virtual machine, opcode, score, rolling state]
tools: [file, readelf, objdump, strings, python3, gdb, rizin]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, challenge-pre-4e0130]
references: [skill:reverse-category-overview, skill:challenge-pre-4e0130]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Custom VM

## Steps

### 1. Identify the interpreter, score loader, and data transform

```bash
file "{attachment}"
readelf -SW "{attachment}" 2>/dev/null | head -40
strings -a -n 4 "{attachment}" | head -120
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B3 -A12 -E 'jmp.*\[|movsxd|movzx|pshuf|rol|ror' | head -200
```

If the challenge ships a separate program/score/script file, inspect the loader in the target for:
- magic, code length, and data length fields
- where the code and data segments are placed in VM memory
- any loop that decrypts the data segment, e.g. `data[i] ^= (constant + step*i) & 0xff`

### 2. Map opcode decoding and build a disassembler

A dispatcher may decode the opcode before table lookup, such as:

```text
actual = code[ip] ^ ((A*ip + B) & 0xff)
logical = opcode_map[actual]
target = jump_table[logical]
```

Do not assume raw opcode bytes are stable across positions. For every handler, record:
- instruction length
- operand decoding (register nibbles, XOR masks, signed vs unsigned immediates)
- branch offset base (`ip + length + signext16`)
- register, memory, stack, I/O, and halt semantics

Write a linear disassembler with per-opcode decoders:

```python
def disassemble(code, opcode_map, jump_table):
    ip = 0
    while ip < len(code):
        actual = code[ip] ^ ((A_PLACEHOLDER * ip + B_PLACEHOLDER) & 0xff)
        logical = opcode_map[actual]
        mnemonic, length, operand_decoder = ISA[logical]
        operands = operand_decoder(code, ip)
        print(f"{ip:04x}: {mnemonic:<6} {operands}")
        ip += length
```

For operand decoding, follow each handler exactly: some encodings extract two register indices from one nibble pair, while others XOR the register nibble with a constant.

### 3. Decode the program and isolate the constraint

```bash
python3 emit_disasm.py score.bin > score.asm
grep -nE 'INPUT|LOAD|STORE|ROL|ROR|ADD|SUB|MUL|MOD|XOR|ANDI|ADDI|CMP|BEQ|JNZ|PUTC|HALT' score.asm | head -200
```

Look for:
- an exact input length gate
- an input instruction that copies stdin into VM memory
- per-byte loops that compare transformed input bytes with target memory
- rolling state, where the next iteration's state depends on the current input byte (`state = (a*state + c) & 0xff`)
- secondary arithmetic/product checks over selected input indices

### 4. Invert the loop in program order

If the loop uses a rolling state, solve byte `i` before computing the state for `i+1`. Undo rotations with the inverse rotation and mask every intermediate value to 8 bits. Watch the actual branch direction too: a handler may jump when a counter is **nonzero** and fall through at zero.

Verify the candidate with the original target and a negative control:

```bash
printf '%s\n' 'PREFIX{placeholder_body}' | "{attachment}" score.bin
```

The success branch should appear only for the candidate.

## Expected

A decoded handler table and readable VM score, the inverse of the rolling input constraint, and a confirmed success run against the original target.
