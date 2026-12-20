# BlackHat MEA 2023 CTF Finals: Reverse Engineering Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4050A142A23C2826`
> Repository: url/robinx0-github-io-904f4ec689
> Original path: https://robinx0.github.io/blogs/ctf-writeups/blackhat-mea-2023-reverse/
> Source: https://robinx0.github.io/blogs/ctf-writeups/blackhat-mea-2023-reverse/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Blackhat Mea 2023 Reverse.html
**Difficulty:** 

## Description

BlackHat MEA 2023 was held in Riyadh, Saudi Arabia. Our team competed in the CTF final round, placing 31st among 250+ international teams. The competition spanned three days with challenges released each day across categories including reverse engineering, pwn, cryptography, forensics, and web exploitation. This writeup covers the Ground Hog Day challenge released on Day 3 - a reverse engineering problem that required understanding function behavior, identifying the flag generation logic, and extracting the flag either through static analysis or careful dynamic debugging.

## Concept

The flag characters are being generated at runtime, not stored statically. This confirms we need to understand the program’s logic.

## Objective

Reproduce the documented solution for BlackHat MEA 2023 CTF Finals: Reverse Engineering Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Reconnaissance
- Running the Binary
- Strings Analysis
- Approach 1: Static Recovery (Preferred)

## Tools

python, gdb, checksec, strings, file, ghidra

## Phases

### recon: Initial Reconnaissance

A zip file was provided containing a single binary called main. Let’s start with basic file analysis: Key observations: ELF 64-bit - standard Linux binary Dynamically linked - uses libc, we can identify standard functions Not stripped - symbol names are preserved (function names visible) NX enabled - stack is non-executable (not relevant for RE but good to note) No PIE - addresses are fixed, simplifies debugging No canary - no stack protection (again, more relevant for pwn)

**Expected:** $ 
file main
main: ELF 64-bit LSB executable, x86-64, version 1 
(
SYSV
)
, dynamically linked,
      interpreter /lib64/ld-linux-x86-64.so.2, not stripped

$ 
checksec 
--file
=
main
RELRO           STACK CANARY      NX            PIE
Partial RELRO   No canary found   NX enabled    No PIE

### analysis: Running the Binary

Interesting - the binary prints part of the flag but then hangs without completing. It doesn’t crash; it just stops producing output. Something in the program’s logic is preventing the full flag from being printed.

**Expected:** $ 
./main
BLACKh4t_CTF
{
fl4g_p4rt_

### analysis: Strings Analysis

The flag characters are being generated at runtime, not stored statically. This confirms we need to understand the program’s logic.

**Expected:** $ 
strings main | 
grep
 
-i
 flag

# Nothing obvious - the flag isn't stored as a plaintext string

### exploitation: Approach 1: Static Recovery (Preferred)

Since the flag generation logic is entirely deterministic and based on the loop index, we can extract the transformation algorithm from Ghidra and reimplement it in Python, skipping the why function entirely: This immediately prints the complete flag without needing to execute the binary at all.

**Expected:** # Extracted from Ghidra's decompilation

encoded
 
=
 
[
0x42
,
 
0x4c
,
 
0x41
,
 
0x43
,
 
0x4b
,
 
...]
  
# byte array from binary

key_schedule
 
=
 
[...]
  
# transformation parameters

flag
 
=
 
""

for
 
i
 
in
 
range
(
len
(
encoded
)):

    
b
 
=
 
encoded
[
i
]

    
b
 
^=
 
key_schedule
[
i
 
%
 
len
(
key_schedule
)]

    
b
 
=
 
((
b
 
>>
 
3
)
 
|
 
(
b
 
<<
 
5
))
 
&
 
0xFF

    
flag
 
+=
 
chr
(
b
)

print
(
flag
)

### analysis: Approach 2: Dynamic Patching

In GDB, let the binary run until it enters the why function, then force-return from it: Alternatively, NOP out the call why instruction entirely and run the patched binary.

```python
$ 
gdb ./main

(
gdb
)
 
break 
why

(
gdb
)
 run

# Hits breakpoint at why

(
gdb
)
 
return

# Force return from why without executing it

(
gdb
)
 
continue

# Binary continues printing the rest of the flag
```

**Expected:** return from it: Alternatively, NOP out the call why instruction entirely and run the patched binary.

## Source

- Repository: `url/robinx0-github-io-904f4ec689`
- Path: `https://robinx0.github.io/blogs/ctf-writeups/blackhat-mea-2023-reverse/`
- Commit: ``
- URL: https://robinx0.github.io/blogs/ctf-writeups/blackhat-mea-2023-reverse/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
