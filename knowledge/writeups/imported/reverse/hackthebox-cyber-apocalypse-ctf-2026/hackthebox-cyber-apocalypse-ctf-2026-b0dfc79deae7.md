# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31470314F46238B4`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: rev/Cinderbound/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/Cinderbound/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Cinderbound 5th June 2026 Prepared By: KailashS Challenge Author(s): KailashS Difficulty: Very Easy

## Concept

The 16 target integer constants are the only values stored as tagged integer objects (0x07 ) in the binary. Every other numeric value (the multiplier 13, the mask 0xFF, the initial accumulator 0x5A) lives as an inline literal directly in the bytecode and is not tagged the same way. This means we can extract the target tuple directly from the raw binary without even needing mpy-tool.py:

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic familiarity with Python
- Ability to work with an unfamiliar binary format

## Tools

python, strings, file, git, uncompyle6

## Phases

### analysis: Analyzing the challenge

We get one file from the challenge: cinderbound.zip. Let's extract it. Let's check what we have. The OS says "data" and nothing more. That is not very helpful. Let's look at the raw bytes. Two things jump out. First: the file starts with 4D 06. Second: the ASCII dump shows the strings judge_src.py and judge, names from a Python source file. This is not random data. It is compiled Python of some kind.

```bash
unzip rev_cinderbound.zip
Archive:  rev_cinderbound.zip
  inflating: cinderbound.mpy
```

**Expected:** shows the strings judge_src.

### analysis: Analyzing the challenge (command 2)

We get one file from the challenge: cinderbound.zip. Let's extract it. Let's check what we have. The OS says "data" and nothing more. That is not very helpful. Let's look at the raw bytes. Two things jump out. First: the file starts with 4D 06. Second: the ASCII dump shows the strings judge_src.py and judge, names from a Python source file. This is not random data. It is compiled Python of some kind.

```bash
file cinderbound.mpy
cinderbound.mpy: data
```

**Expected:** shows the strings judge_src.

### analysis: Analyzing the challenge (command 3)

We get one file from the challenge: cinderbound.zip. Let's extract it. Let's check what we have. The OS says "data" and nothing more. That is not very helpful. Let's look at the raw bytes. Two things jump out. First: the file starts with 4D 06. Second: the ASCII dump shows the strings judge_src.py and judge, names from a Python source file. This is not random data. It is compiled Python of some kind.

```bash
xxd cinderbound.mpy | head -3
00000000: 4d06 001f 0801 186a 7564 6765 5f73 7263  M......judge_src
00000010: 2e70 7900 0f0a 6a75 6467 6500 7910 7379  .py...judge.y.sy
00000020: 6c6c 6162 6c65 0081 5781 6f81 5900 0702  llable..W.o.Y...
```

**Expected:** shows the strings judge_src.

### analysis: Identifying the VM

The CPython .pyc magic for Python 3.11 is 55 0D 0D 0A. Our file starts with 4D 06. These are not the same. 0x4D is the ASCII character M, as in MicroPython. And 0x06 is the format version. Let's confirm: This is a MicroPython v6 .mpy file. Standard CPython tools will all reject it. Let's try anyway to see the error: Confirmed. We need the MicroPython toolchain.

```bash
python3 -c "print(hex(ord('M')))"
0x4d
```

### analysis: Identifying the VM (command 2)

The CPython .pyc magic for Python 3.11 is 55 0D 0D 0A. Our file starts with 4D 06. These are not the same. 0x4D is the ASCII character M, as in MicroPython. And 0x06 is the format version. Let's confirm: This is a MicroPython v6 .mpy file. Standard CPython tools will all reject it. Let's try anyway to see the error: Confirmed. We need the MicroPython toolchain.

```bash
python3 -m dis cinderbound.mpy

uncompyle6 cinderbound.mpy
Unsupported Python version 0x4d06001f
```

### analysis: Disassembling the bytecode

MicroPython ships a disassembler called mpy-tool.py in its repository under tools/. We can grab it along with its dependency makeqstrdata.py: The output shows one function, judge(syllable), with a loop body. The key operations in the bytecode, translated from MicroPython opcodes, are: The key thing to notice: MicroPython's BINARY_OP takes an argument that identifies the operation. XOR is op 10, AND is op 11, multiply is op 16, add is op 14. These are different from CPython's named opcodes (BINAR

```bash
git clone --depth 1 https://github.com/micropython/micropython.git
cd micropython/tools
python3 mpy-tool.py -d /path/to/cinderbound.mpy
```

**Expected:** output shows one function, judge(syllable), with a loop body.

### analysis: Disassembling the bytecode (command 2)

MicroPython ships a disassembler called mpy-tool.py in its repository under tools/. We can grab it along with its dependency makeqstrdata.py: The output shows one function, judge(syllable), with a loop body. The key operations in the bytecode, translated from MicroPython opcodes, are: The key thing to notice: MicroPython's BINARY_OP takes an argument that identifies the operation. XOR is op 10, AND is op 11, multiply is op 16, add is op 14. These are different from CPython's named opcodes (BINAR

Documented artifact:
LOAD_CONST  t = (57, 129, 154, 31, 199, 192, 73, 243,
                 43, 176, 255, 173, 112, 196, 175, 74)
LOAD_CONST  acc = 90   (0x5A)
FOR_ITER    loop over range(len(syllable))
  BINARY_OP   ord(syllable[i]) ^ acc       ; XOR op
  BINARY_OP   ... ^ (i * 13 & 0xFF)        ; XOR + multiply + and
  BINARY_OP   acc + ord(syllable[i])       ; ADD for accumulator update
  AND 0xFF
COMPARE     out == list(t)

**Expected:** output shows one function, judge(syllable), with a loop body.

### analysis: The algorithm

The target tuple t is what out must equal for judge to return True.

```python
acc = 0x5A
for i in range(len(syllable)):
    v = ord(syllable[i]) ^ acc ^ (i * 13 & 0xFF)
    acc = (acc + ord(syllable[i])) & 0xFF
    out.append(v)
return out == list(t)
```

**Expected:** return True.

### analysis: Finding the vulnerability

The 16 target integer constants are the only values stored as tagged integer objects (0x07 ) in the binary. Every other numeric value (the multiplier 13, the mask 0xFF, the initial accumulator 0x5A) lives as an inline literal directly in the bytecode and is not tagged the same way. This means we can extract the target tuple directly from the raw binary without even needing mpy-tool.py:

```python
import re

data = open('cinderbound.mpy', 'rb').read()
vals = []
for m in re.finditer(rb'\x07([\x01-\x09])([\x30-\x39]+)', data):
    if m.group(1)[0] == len(m.group(2)):
        vals.append(int(m.group(2)))

print(vals)
# [57, 129, 154, 31, 199, 192, 73, 243, 43, 176, 255, 173, 112, 196, 175, 74]
```

### exploitation: Exploitation

Now we invert the loop. Since XOR is its own inverse, recovering the original character is almost the same operation as the forward pass: To get back ord(c): Then we update acc the same way, using the recovered character: We can walk forward through all 16 positions and recover every character.

Documented artifact:
v = ord(c) ^ acc ^ (i * 13 & 0xFF)

### exploitation: Exploitation (command 2)

Now we invert the loop. Since XOR is its own inverse, recovering the original character is almost the same operation as the forward pass: To get back ord(c): Then we update acc the same way, using the recovered character: We can walk forward through all 16 positions and recover every character.

Documented artifact:
ord(c) = v ^ acc ^ (i * 13 & 0xFF)

### exploitation: Exploitation (command 3)

Now we invert the loop. Since XOR is its own inverse, recovering the original character is almost the same operation as the forward pass: To get back ord(c): Then we update acc the same way, using the recovered character: We can walk forward through all 16 positions and recover every character.

Documented artifact:
acc = (acc + ord(c)) & 0xFF

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `rev/Cinderbound/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/Cinderbound/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
