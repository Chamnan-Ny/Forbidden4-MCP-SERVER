# Lesh — Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E2E40402B9E78262`
> Repository: amirali-cheraghi-cyber/olympics-ctf-2026-writeups
> Original path: challenges/Lesh/README.md
> Source: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/Lesh/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

We got an incomplete Lesh shellcode, try to run and catch the flag! The challenge provides an incomplete shellcode blob encoded as hexadecimal data. The main difficulty is that the shellcode contains misleading execution paths and constructs a fake flag on the stack, while the actual flag is associated with data that is no longer directly recoverable from the provided artifact.

## Concept

Near the end of the shellcode another API lookup is performed. The code resolves a function associated with: and then constructs another stack string: The resulting text is essentially: This is another useful execution clue, but it is not the actual ASIS{...} flag.

## Objective

Reproduce the documented solution for Lesh — Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Decoding the Shellcode
- 2. Analyzing the Initial Stub
- 3. Identifying the Infinite Jump
- 3. Identifying the Infinite Jump (command 2)

## Tools

python, strings, file

## Phases

### exploitation: 1. Decoding the Shellcode

The provided lesh.hex file contains hexadecimal bytes on a single line. First, the hex data was converted into a binary file: Output: The resulting binary is 7182 bytes.

```bash
python3 - <<'PY'
from pathlib import Path

h = Path("Lesh/lesh.hex").read_text().strip()
data = bytes.fromhex(h)

Path("lesh.bin").write_bytes(data)

print("hex chars:", len(h))
print("decoded bytes:", len(data))
print("header:", data[:16].hex())
PY
```

**Expected:** hex chars: 14364
decoded bytes: 7182
header: 31d2b230648b128b520c8b521c8b4208

### analysis: 2. Analyzing the Initial Stub

The beginning of the shellcode contains a Windows-style module traversal and API-resolution routine. The first instructions include: The code then checks module names and searches for a module whose name begins with: After resolving the required function, the shellcode continues into a large region containing many push / pop / conditional-jump sequences. These instructions do not immediately reveal meaningful application logic and are largely treated as obfuscation/junk.

```asm
xor edx, edx
mov dl, 0x30
mov edx, fs:[edx]
mov edx, [edx+0x0c]
mov edx, [edx+0x1c]
mov eax, [edx+8]
mov esi, [edx+0x20]
mov edx, [edx]
```

**Expected:** Slee

### analysis: 3. Identifying the Infinite Jump

A particularly important location appears at: The bytes there are: which decode to: This is an infinite self-jump. A normal linear/emulated execution that follows this branch will never reach the interesting part of the shellcode. Therefore, during analysis this path has to be skipped or patched temporarily, for example conceptually as: or by redirecting execution beyond the loop. This was one of the key observations required to continue static analysis.

```asm
EB FE
```

**Expected:** 0x02a4

### analysis: 3. Identifying the Infinite Jump (command 2)

A particularly important location appears at: The bytes there are: which decode to: This is an infinite self-jump. A normal linear/emulated execution that follows this branch will never reach the interesting part of the shellcode. Therefore, during analysis this path has to be skipped or patched temporarily, for example conceptually as: or by redirecting execution beyond the loop. This was one of the key observations required to continue static analysis.

```asm
jmp $
```

**Expected:** 0x02a4

### analysis: 3. Identifying the Infinite Jump (command 3)

A particularly important location appears at: The bytes there are: which decode to: This is an infinite self-jump. A normal linear/emulated execution that follows this branch will never reach the interesting part of the shellcode. Therefore, during analysis this path has to be skipped or patched temporarily, for example conceptually as: or by redirecting execution beyond the loop. This was one of the key observations required to continue static analysis.

```asm
nop
nop
```

**Expected:** 0x02a4

### analysis: 4. The Interesting Stack Operation

The most important part of the provided shellcode occurs around: Immediately before the visible flag-like string is constructed: The important observation is that the two stack-pointer modifications occur before the pushes: Together they move the stack pointer by: This means that the data previously located in that stack region is discarded from the current stack view before the fake flag is constructed. That discarded region is significant because the available artifact does not contain those b

```asm
0x169a  add esp, 0x1c
0x169d  lea esp, [esp+0x11]
0x16a1  push 0x5f5f5f5f
0x16a6  push 0x5f5f5f5f
0x16ab  push 0x5f5f5f5f
0x16b0  push 0x5f5f5f67
0x16b5  push 0x616c465f
0x16ba  push 0x65425f74
0x16bf  push 0x6e61435f
0x16c4  push 0x497b5349
0x16c9  push 0x53410000
```

**Expected:** 0x169a
...
0x1c + 0x11 = 0x2d bytes

### analysis: 4. The Interesting Stack Operation (command 2)

The most important part of the provided shellcode occurs around: Immediately before the visible flag-like string is constructed: The important observation is that the two stack-pointer modifications occur before the pushes: Together they move the stack pointer by: This means that the data previously located in that stack region is discarded from the current stack view before the fake flag is constructed. That discarded region is significant because the available artifact does not contain those b

```asm
add esp, 0x1c
lea esp, [esp+0x11]
```

**Expected:** 0x169a
...
0x1c + 0x11 = 0x2d bytes

### recon: 5. Reconstructing the Visible String

The following instructions push immediate 32-bit values onto the stack. Because x86 is little-endian, every immediate has to be reversed byte-wise when reconstructing the resulting ASCII string. For example: is stored as: Likewise: becomes: and: becomes: Working through all nine pushes produces the following stack layout: Since the final push becomes the lowest address on the stack, reading the resulting bytes from [ESP] reconstructs a flag-shaped string. The resulting string begins with: This w

```asm
push 0x616c465f
```

**Expected:** _Fla
...
t_Be
...
_Can
...
____
____
____
g___
_Fla
t_Be
_Can
IS{I
\x00\x00AS
...
<REDACTED_FLAG>

### recon: 5. Reconstructing the Visible String (command 2)

The following instructions push immediate 32-bit values onto the stack. Because x86 is little-endian, every immediate has to be reversed byte-wise when reconstructing the resulting ASCII string. For example: is stored as: Likewise: becomes: and: becomes: Working through all nine pushes produces the following stack layout: Since the final push becomes the lowest address on the stack, reading the resulting bytes from [ESP] reconstructs a flag-shaped string. The resulting string begins with: This w

```asm
push 0x65425f74
```

**Expected:** _Fla
...
t_Be
...
_Can
...
____
____
____
g___
_Fla
t_Be
_Can
IS{I
\x00\x00AS
...
<REDACTED_FLAG>

### recon: 5. Reconstructing the Visible String (command 3)

The following instructions push immediate 32-bit values onto the stack. Because x86 is little-endian, every immediate has to be reversed byte-wise when reconstructing the resulting ASCII string. For example: is stored as: Likewise: becomes: and: becomes: Working through all nine pushes produces the following stack layout: Since the final push becomes the lowest address on the stack, reading the resulting bytes from [ESP] reconstructs a flag-shaped string. The resulting string begins with: This w

```asm
push 0x6e61435f
```

**Expected:** _Fla
...
t_Be
...
_Can
...
____
____
____
g___
_Fla
t_Be
_Can
IS{I
\x00\x00AS
...
<REDACTED_FLAG>

### analysis: 6. Recognizing the Decoy

The challenge intentionally makes the reconstructed stack string look like a flag. However, the surrounding control flow and the stack manipulation indicate that this is a decoy. The critical clue is: The shellcode moves past approximately 0x2d bytes of previously existing stack data before creating the visible string. Therefore, the interesting data existed before the fake flag construction. The provided lesh.hex contains the immediate values used to construct the decoy, but it does not contain

```asm
add esp, 0x1c
lea esp, [esp+0x11]
```

### analysis: 7. Tail Analysis

Near the end of the shellcode another API lookup is performed. The code resolves a function associated with: and then constructs another stack string: The resulting text is essentially: This is another useful execution clue, but it is not the actual ASIS{...} flag.

```asm
push 0x013f3f3f
push 0x47414c46
push 0x20574153
mov ecx, esp
dec byte [ecx+0xb]
```

**Expected:** FatalExit
...
SAW FLAG???

## Source

- Repository: `amirali-cheraghi-cyber/olympics-ctf-2026-writeups`
- Path: `challenges/Lesh/README.md`
- Commit: `891f27238701e2a460b4b94721129c6266120924`
- URL: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/Lesh/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
