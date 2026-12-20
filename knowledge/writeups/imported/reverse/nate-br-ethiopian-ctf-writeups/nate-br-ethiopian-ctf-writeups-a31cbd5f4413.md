# Uncle's Last Byte — PyInstaller

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A60DADF85B752106`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/reverse/Uncle's Last Byte — PyInstaller.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/reverse/Uncle's%20Last%20Byte%20—%20PyInstaller.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** BunaByte
**Difficulty:** 

## Description

A stripped ELF binary that turns out to be a PyInstaller-packed Python program. It prints a masked "treasure location" and never reveals the real message — exactly as Uncle's hint warns: don't believe what the program tells you at first glance. Files: treasure.zip → treasure (ELF 64-bit LSB executable, x86-64, dynamically linked, stripped)

## Concept

A stripped ELF binary that turns out to be a PyInstaller-packed Python program. It prints a masked "treasure location" and never reveals the real message — exactly as Uncle's hint warns: don't believe what the program tells you at first glance. Files: treasure.zip → treasure (ELF 64-bit LSB executable, x86-64, dynamically linked, stripped)

## Objective

Reproduce the documented solution for Uncle's Last Byte — PyInstaller and recover the flag.

## Prerequisites

- Install: pip3 install pyinstxtractor-ng

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract and Identify the Binary
- 2. Extract the PyInstaller Bundle
- 3. Decompile/Disassemble the Python Bytecode
- 3. Decompile/Disassemble the Python Bytecode (command 2)

## Tools

python, strings, file, uncompyle6

## Phases

### analysis: 1. Extract and Identify the Binary

The binary is stripped (no debug symbols). However, the strings output reveals this is a PyInstaller-packed Python executable: References to Python modules (base64, hashlib, etc.) "PYZ.pyz" (Python archive) "treasure.pyc" (compiled Python bytecode) "libpython3.13.so" (Python 3.13)

```bash
unzip treasure.zip -d treasure
file treasure/treasure
treasure/treasure: ELF 64-bit LSB executable, x86-64, version 1
(SYSV), dynamically linked, stripped
```

**Expected:** output reveals this is a PyInstaller-packed Python executable: References to Python modules (base64, hashlib, etc.

### exfiltration: 2. Extract the PyInstaller Bundle

PyInstaller bundles a Python script into a single executable. The original bytecode can be extracted with pyinstxtractor: This extracts to treasure_extracted/ with: treasure.pyc (the main Python script) PYZ.pyz_extracted/ (all imported modules) base_library.zip Various .so libraries

```bash
pip3 install pyinstxtractor-ng
python3 -c "
import pyinstxtractor_ng
import sys
sys.argv = ['pyinstxtractor', 'treasure/treasure']
pyinstxtractor_ng.main()
"
```

### analysis: 3. Decompile/Disassemble the Python Bytecode

Since the binary uses Python 3.13, standard decompilers (e.g. uncompyle6) don't support it. Instead, use the dis module to disassemble: Or inspect the code constants:

```python
import dis, marshal, struct, types
with open('treasure_extracted/treasure.pyc', 'rb') as f:
    f.read(16)  # skip header
    code = marshal.load(f)
dis.dis(code)
```

### analysis: 3. Decompile/Disassemble the Python Bytecode (command 2)

Since the binary uses Python 3.13, standard decompilers (e.g. uncompyle6) don't support it. Instead, use the dis module to disassemble: Or inspect the code constants:

```python
import marshal, struct, types
with open('treasure_extracted/treasure.pyc', 'rb') as f:
    f.read(16)
    code = marshal.load(f)
for c in code.co_consts:
    if isinstance(c, (str, bytes)):
        print(repr(c))
    elif isinstance(c, types.CodeType):
        for cc in c.co_consts:
            if isinstance(cc, (str, bytes)):
                print(f'  {repr(cc)}')
```

### exploitation: 4. Reconstruct the Python Source Code

From the disassembly, the original source can be reconstructed: Key observations: 1. The base64 string decodes to: [REDACTED] 2. decode_message() XORs it with md5("s3cr3t_k3y")[:8] 3. main() calls decode_message() but does not print the result 4. The program only prints asterisks: ""

```python
import base64
import hashlib

def decode_message():
    encoded = '[REDACTED]'
    key = hashlib.md5(b's3cr3t_k3y').hexdigest()[:8]

    data = base64.b64decode(encoded).decode('utf-8')
    result = ''
    for i, char in enumerate(data):
        result += chr(ord(char) ^ ord(key[i % len(key)]))
    return result

def main():
    print('The secret treasure is hidden in: **********')
    hidden = decode_message()  # RESULT NEVER PRINTED!

if __name__ == '__main__':
    main()
```

## Lessons Learned

- PyInstaller reconnaissance — spotting the tell-tale strings (PYZ.pyz, .pyc, libpython*.so) identifies a packed Python binary even when stripped; pyinstxtractor recovers the bytecode.
- Bytecode analysis without a decompiler — when uncompyle6 and friends don't support the Python version, marshal + dis still let you read constants and instructions directly.
- Red herring detection — the md5-keyed XOR *looks* like the decryption step, but it produces garbage; the real flag is the base64 string itself.
- Dead code analysis — main() calls decode_message() and discards the return value. The result is never printed — a classic "don't believe what the program tells you" scenario, and the same MD5-derived-key + XOR motif seen in [[The Ransom]].

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/reverse/Uncle's Last Byte — PyInstaller.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/reverse/Uncle's%20Last%20Byte%20—%20PyInstaller.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
