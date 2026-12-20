# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-334179AB4948979A`
> Repository: hackthebox/university-ctf-2025
> Original path: reversing/Clock Work Memory/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/Clock%20Work%20Memory/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Clock Work Memory 16th 12 2025 Prepared By: kailash Challenge Author: kailash Difficulty: Very Easy Classification: Official

## Concept

1. Finding the Encrypted Data At the bottom of the pocketwatch.wat file, we find the (data ...) section. 2. Finding the Key Inside (func 1) (the check_flag function), we see a constant integer being stored in memory. This number, 1262702420, seems random. However, if we convert it from decimal to hexadecimal, its purpose becomes clear. 1262702420 (decimal) = 4B434F54 (Hex) = KCOT (ASCII) The files uses little endian and hence the ASCII is reversed , so our key would be TOCK. 3. Finding the Algorithm Inside the main loop of (func 1), we see the following key instructions: This logic confirms our theory: it's a repeating-key XOR cipher. It XORs each byte of the encrypted data with a byte from

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Python
- Researching

## Tools

python, strings, file

## Phases

### exploitation: Analyzing the source code

We are provided with a single file: pocketwatch.wasm. As a first step, we can run strings on the binary to see if there are any obvious clues. The standard tool for converting a .wasm binary to the human-readable WebAssembly Text Format (.wat) is wasm2wat (part of the WABT toolkit). This command gives us the pocketwatch.wat file, Using cat on the file gives us the full source code of the module. If we look at pocketwatch.wat, we can see that our goal is: Specify the goal of the challenge: The fl

```bash
strings pocketwatch.wasm
memory
check_flag
__indirect_function_table
_initialize
_emscripten_stack_restore
emscripten_stack_get_current
A k"
A j$
0#{0&
s'un>
```

**Expected:** gives us the pocketwatch.

### exploitation: Analyzing the source code (command 2)

We are provided with a single file: pocketwatch.wasm. As a first step, we can run strings on the binary to see if there are any obvious clues. The standard tool for converting a .wasm binary to the human-readable WebAssembly Text Format (.wat) is wasm2wat (part of the WABT toolkit). This command gives us the pocketwatch.wat file, Using cat on the file gives us the full source code of the module. If we look at pocketwatch.wat, we can see that our goal is: Specify the goal of the challenge: The fl

```bash
wasm2wat pocketwatch.wasm -o pocketwatch.wat
```

**Expected:** gives us the pocketwatch.

### analysis: Finding the vulnerability

1. Finding the Encrypted Data At the bottom of the pocketwatch.wat file, we find the (data ...) section. 2. Finding the Key Inside (func 1) (the check_flag function), we see a constant integer being stored in memory. This number, 1262702420, seems random. However, if we convert it from decimal to hexadecimal, its purpose becomes clear. 1262702420 (decimal) = 4B434F54 (Hex) = KCOT (ASCII) The files uses little endian and hence the ASCII is reversed , so our key would be TOCK. 3. Finding the Algor

```bash
(data (;0;) (i32.const 1024) "\1c\1b\010#{0&\0b=p=\0b~0\147\7fs'un>")
```

**Expected:** we see a constant integer being stored in memory.

### analysis: Finding the vulnerability (command 2)

1. Finding the Encrypted Data At the bottom of the pocketwatch.wat file, we find the (data ...) section. 2. Finding the Key Inside (func 1) (the check_flag function), we see a constant integer being stored in memory. This number, 1262702420, seems random. However, if we convert it from decimal to hexadecimal, its purpose becomes clear. 1262702420 (decimal) = 4B434F54 (Hex) = KCOT (ASCII) The files uses little endian and hence the ASCII is reversed , so our key would be TOCK. 3. Finding the Algor

Documented artifact:
(func (;1;) (type 1) (param i32) (result i32)
  i32.const 1262702420
  i32.store offset=27 align=1

**Expected:** we see a constant integer being stored in memory.

### analysis: Finding the vulnerability (command 3)

1. Finding the Encrypted Data At the bottom of the pocketwatch.wat file, we find the (data ...) section. 2. Finding the Key Inside (func 1) (the check_flag function), we see a constant integer being stored in memory. This number, 1262702420, seems random. However, if we convert it from decimal to hexadecimal, its purpose becomes clear. 1262702420 (decimal) = 4B434F54 (Hex) = KCOT (ASCII) The files uses little endian and hence the ASCII is reversed , so our key would be TOCK. 3. Finding the Algor

Documented artifact:
local.get 1         ;; This is the loop counter 'i'
  i32.const 3         ;; The number 3 (binary 11)
  i32.and           ;; This calculates (i % 4)
  i32.add           ;; Adds to the key's base address
  i32.load8_u       ;; Loads one byte of the key
  i32.load8_u offset=1024 ;; Loads one byte of encrypted data
  i32.xor             ;; Performs the XOR operation

**Expected:** we see a constant integer being stored in memory.

### exploitation: Exploitation

Let us consider our attack scenario. First, we need to parse the custom-escaped string from the .wat file into a clean byte array. We will use the provided Python helper script for this. Next, we define our key, TOCK. Finally, we loop through the encrypted byte array, XORing each byte i with key[i % 4]. The result of this operation, converted back to characters, will be the flag. Note : The string \1c\1b\010#{0&\0b=p=\0b~0\147\7fs'un> is not regular unescape or hex it's Wat specific so we would

```python
encoded_key = [0x4E, 0x55, 0x59, 0x51]
meta = 0x1A
key_bytes = bytes([b ^ meta for b in encoded_key])
key = key_bytes.decode()

print("Recovered key:", key)
```

### exploitation: Exploitation (command 2)

Let us consider our attack scenario. First, we need to parse the custom-escaped string from the .wat file into a clean byte array. We will use the provided Python helper script for this. Next, we define our key, TOCK. Finally, we loop through the encrypted byte array, XORing each byte i with key[i % 4]. The result of this operation, converted back to characters, will be the flag. Note : The string \1c\1b\010#{0&\0b=p=\0b~0\147\7fs'un> is not regular unescape or hex it's Wat specific so we would

```python
encoded_flag = [
0x1C, 0x1B, 0x01, 0x30, 0x23, 0x7B, 0x30, 0x26, 0x0B, 0x3D,
0x70, 0x3D, 0x0B, 0x7E, 0x30, 0x14, 0x37, 0x7F, 0x73, 0x27,
0x75, 0x6E, 0x3E
]

decoded = bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(encoded_flag)])
print("Decoded flag:", decoded.decode())
```

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `reversing/Clock Work Memory/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/Clock%20Work%20Memory/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
