# Incident Response 3: Karma

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C9E214AA70585AB`
> Repository: Cryptonite-MIT/niteCTF-2025
> Original path: forensics/ir_3_karma/README.md
> Source: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/forensics/ir_3_karma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** NiteCTF 2025
**Difficulty:** 

## Description

The program starts at start (0x403e3f), which calls WinMain to initialize the GUI application. Located at StartAddress (0x401c00) is WinMain, which performs the following steps: 1. Initializes GDI+ for image rendering 2. Creates a dimmed overlay window covering the entire screen 3. Creates the main UAC-style dialog window 4. Enters the message loop The password verification process involves several steps: 1. User Input: Password is entered in the edit control 2. Worker Thread: When "Yes" is clicked, a worker thread is created (ProcessLogicThread) 3. Password Verification: The thread calls VerifyPassword() which: Uses API hashing to resolve advapi32.dll functions Decrypts the module name stri

## Concept

The program starts at start (0x403e3f), which calls WinMain to initialize the GUI application. Located at StartAddress (0x401c00) is WinMain, which performs the following steps: 1. Initializes GDI+ for image rendering 2. Creates a dimmed overlay window covering the entire screen 3. Creates the main UAC-style dialog window 4. Enters the message loop The password verification process involves several steps: 1. User Input: Password is entered in the edit control 2. Worker Thread: When "Yes" is clicked, a worker thread is created (ProcessLogicThread) 3. Password Verification: The thread calls VerifyPassword() which: Uses API hashing to resolve advapi32.dll functions Decrypts the module name stri

## Objective

Reproduce the documented solution for Incident Response 3: Karma and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- VM Disassembly and Pseudocode
- VM Disassembly and Pseudocode (command 2)
- VM Disassembly and Pseudocode (command 3)
- GetVersionEx and GetComputerName Usage

## Tools

file, radare2

## Phases

### analysis: VM Disassembly and Pseudocode

The VM PRNG is defined by the following bytecode: The pseudocode for the PRNG is as follows: The VM-based hash function is defined by the following bytecode: The pseudocode for the hash function is as follows: Notes: The PRNG VM is used to decrypt the hash function VM instructions Both VMs use a similar structure: initialize constants, loop through input string, perform hash operations ROL = Rotate Left (circular shift)

Documented artifact:
0000: LOAD_CONST_R0        0x8E3F9A2D
0005: LOAD_CONST_R1        0x4C7B2E1F
000A: LOAD_CONST_R3        0x2A5D8C3B
L000F:
000F: LOAD_BYTE_R2_R1
0010: JZ_R2_OFFSET         16 (-> 0023)
0013: XOR_R0_R2
0014: ADD_R0_R2
0015: ROL_R0_CONST         5
0017: XOR_R0_R1
0018: ROL_R0_CONST         3
001A: XOR_R0_R2
001B: ADD_R0_R2
001C: ROL_R0_CONST         7
001E: XOR_R0_R1
001F: INC_R1
0020: JMP_OFFSET           -20 (-> 000F)
L0023:
0023: RET_R0

### analysis: VM Disassembly and Pseudocode (command 2)

The VM PRNG is defined by the following bytecode: The pseudocode for the PRNG is as follows: The VM-based hash function is defined by the following bytecode: The pseudocode for the hash function is as follows: Notes: The PRNG VM is used to decrypt the hash function VM instructions Both VMs use a similar structure: initialize constants, loop through input string, perform hash operations ROL = Rotate Left (circular shift)

Documented artifact:
function prng(input_str):
    R1 = input_str
    R0 = 0x8E3F9A2D
    R1_val = 0x4C7B2E1F
    R3 = 0x2A5D8C3B
L1:
    R2 = (BYTE)*R1
    if R2 == 0: goto L0
    R0 = R0 ^ R2
    R0 = (R0 + R2) & 0xFFFFFFFF
    R0 = ROL(R0, 5)
    R0 = R0 ^ R1_val
    R0 = ROL(R0, 3)
    R0 = R0 ^ R2
    R0 = (R0 + R2) & 0xFFFFFFFF
    R0 = ROL(R0, 7)
    R0 = R0 ^ R1_val
    R1++
    goto L1
L0:
    return R0

### analysis: VM Disassembly and Pseudocode (command 3)

The VM PRNG is defined by the following bytecode: The pseudocode for the PRNG is as follows: The VM-based hash function is defined by the following bytecode: The pseudocode for the hash function is as follows: Notes: The PRNG VM is used to decrypt the hash function VM instructions Both VMs use a similar structure: initialize constants, loop through input string, perform hash operations ROL = Rotate Left (circular shift)

Documented artifact:
0000: LOAD_CONST_R0        0xA3F2C8D1
0005: LOAD_CONST_R1        0x7B9E4A2F
000A: LOAD_CONST_R3        0x5D1C8B3E
L000F:
000F: LOAD_BYTE_R2_R1
0010: JZ_R2_OFFSET         25 (-> 002C)
0013: OR_R2_CONST          0x00000020
0018: XOR_R0_R2
0019: ADD_R0_R2
001A: ROL_R0_CONST         11
001C: XOR_R0_R1
001D: ROL_R0_CONST         7
001F: XOR_R0_R2
0020: ADD_R0_R2
0021: ROL_R0_CONST         15
0023: XOR_R0_R1
0024: ROL_R0_CONST         12
0026: XOR_R0_R2
0027: ADD_R0_R2
0028: INC_R1
0029: JMP_OFFSET           -29 (-> 000F)
L002C:
002C: RET_R0

### analysis: GetVersionEx and GetComputerName Usage

Implementation in ProcessLogicThread: 1. Resolving kernel32.dll: char moduleName[] = { /* XOR-encrypted "kernel32.dll" */ }; DecryptString(moduleName, sizeof(moduleName), 0xAA); DWORD kernel32Hash = HashStringFNV1A(moduleName); PVOID kernel32Base = GetModuleBaseByHash(kernel32Hash); Decrypts "kernel32.dll" string (XOR key 0xAA) Hashes the module name Uses PEB walking to find kernel32.dll base address 2. Resolving GetVersionEx: const DWORD GETVERSIONEX_HASH = 0x889877CE; pGetVersionEx GetVersionE

Documented artifact:
Input: "10.0.19041" + "MyPass123" + "DESKTOP-ABC"
Combined: "10.0.19041MyPass123DESKTOP-ABC"
MD5: [16-byte hash]
AES Key: [MD5 hash used as 128-bit AES key]

### exploitation: Final Payload Recovery

Using either method: Intended: exact key and IV Unintended: CBC structural weakness The decrypted file yields readable PNG data. Extracting embedded text reveals the final flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Cryptonite-MIT/niteCTF-2025`
- Path: `forensics/ir_3_karma/README.md`
- Commit: `4843a9002bdabb7897a5a3d6ec8e225999dabf55`
- URL: https://github.com/Cryptonite-MIT/niteCTF-2025/blob/4843a9002bdabb7897a5a3d6ec8e225999dabf55/forensics/ir_3_karma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
