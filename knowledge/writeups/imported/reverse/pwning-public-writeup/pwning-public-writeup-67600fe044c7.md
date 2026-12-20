# EBC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-181F3C240A91ADF9`
> Repository: pwning/public-writeup
> Original path: twctf2019/ebc/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2019/ebc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Twctf 2019
**Difficulty:** 

## Description

The EBC challenge is a classical reverse engineering challenge where you are given a binary that validates the flag you give it. For this challenge we recieved a PE binary with machine type EBC, or EFI Byte Code -- a type VM language that runs in the EFI bootloader to allow creation of cross platform drivers.

## Concept

The EBC challenge is a classical reverse engineering challenge where you are given a binary that validates the flag you give it. For this challenge we recieved a PE binary with machine type EBC, or EFI Byte Code -- a type VM language that runs in the EFI bootloader to allow creation of cross platform drivers.

## Objective

Reproduce the documented solution for EBC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Solution
- Solution (command 2)

## Tools

python, ida, radare2, z3

## Phases

### analysis: Reversing

Reversing this challenge was difficult because the ABI for native calls from EBC is not well documented and the call tables that allow these to work were not implemented in the VM's we found for running the binary. This mean that we were stuck statically guessing the meaning of external function calls, particularly print, read, flush, etc. After deciding where input was recieved, we were able to focus on the input validation. From the input handling code and the final flag output, we were able t

```text
def validate(flag):
    f1, f2, f3, f4 = eight_byte_chunk(flag)

    validate_1 = xor_decrypt(g_xor_key, enc_validate_1)
    if validate_1(f1) is fail:
        return fail

    validate_2 = xor_decrypt(hash(f1), enc_validate_2)
    if validate_2(f2) is fail:
        return fail

    validate_3 = xor_decrypt(hash(f2), enc_validate_3)
    if validate_3(f3) is fail:
        return fail

    validate_4 = xor_decrypt(hash(f3), enc_validate_4)
    if validate_4(hash(f4), f4) is fail:
        return fail

    return success
```

**Expected:** output, we were able to determine that the flag was "<REDACTED_FLAG>".

### exploitation: Solution

Since the first xor key is stored as a global, we can use this to decrypt to the first validate function. Doing so gives: Basically, we just do some math over the first 8 bytes of the flag and check that it is equal to some value. From this, we can translate to Z3 and solve for the flag input. This is especially easy because it is just straight line code (see convert.py). The outputted Z3 code looks roughly like: Using this, we get f1 = 0x65376e315f434245 = EBC_1n7e. We don't know the hash funct

Documented artifact:
MOVqw       R1, [SP+arg_0]
MOVIqq      R2, 0xFFFFFFFF95F628F2
MOVIqq      R3, 0xFFFFFFFFC6737B8B
MOVIqq      R4, 0x5D685155
MOVIqq      R5, 0xFFFFFFFFD2083355
MOVIqq      R6, 0xFFFFFFFFB2FF5134
MOVIqq      R7, 0xFFFFFFFFE369AB3D
ADD64       R1, R6
SUB64       R1, R5
MOVIqq      R7, 0xFFFFFFFFCBB452AE
XOR64       R1, R7
...
MOVIqq      R7, 0x3032FAED
CMP64eq     R1, R7
JMP8cc      success
MOVIqw      R1, 1
JMP8        fail
success:
MOVIqw      R1, 0
fail:
MOVqw       R7, R1
RET

**Expected:** outputted Z3 code looks roughly like: Using this, we get f1 = 0x65376e315f434245 = EBC_1n7e.

### exploitation: Solution (command 2)

Since the first xor key is stored as a global, we can use this to decrypt to the first validate function. Doing so gives: Basically, we just do some math over the first 8 bytes of the flag and check that it is equal to some value. From this, we can translate to Z3 and solve for the flag input. This is especially easy because it is just straight line code (see convert.py). The outputted Z3 code looks roughly like: Using this, we get f1 = 0x65376e315f434245 = EBC_1n7e. We don't know the hash funct

```python
v = BitVector(64)
R1 = v
R2 = 0xFFFFFFFF95F628F2
...
R7 = 0x3032FAED
solve.add(R1 == R7)
```

**Expected:** outputted Z3 code looks roughly like: Using this, we get f1 = 0x65376e315f434245 = EBC_1n7e.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2019/ebc/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2019/ebc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
