---
id: challenge-windows-process-internals-with-windbg-164794
name: windows process internals with windbg
description: Here we’re going to start notepad process as example. Click File → Launch Executable then select C:\Windows\System32\notepad.exe. After that, if we’ve not already set symbol file path, run the following commands:
category: pwn
triggers: [windows process internals with windbg, general, unknown, windows, process, internals, windbg]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-exploit-notes-ec82d547cbbc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# windows process internals with windbg

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-ec82d547cbbc.json` (`TECH-DFB5F84864254726`)
**Source validation:** `imported`

## When to use

- windows process internals with windbg
- general
- Unknown

## Steps

### 1. Preparation

Here we’re going to start notepad process as example. Click File → Launch Executable then select C:\Windows\System32\notepad.exe. After that, if we’ve not already set symbol file path, run the following commands:

```bash
.sympath SRV*c:\symbols*http://msdl.microsoft.com/download/symbols
.reload /f
```

### 2. 1. Get Address of Module Base Address

Firstly, we need to get the module (notepad here) base address. To do that, list loaded modules with the following command: Output: As output above, the address of the notepad is 00007ff652990000 so take a note of this address.

```bash
lm
```

**Expected:** Output: As output above, the address of the notepad is 00007ff652990000 so take a note of this address.

### 3. 1. Get Address of Module Base Address (command 2)

Firstly, we need to get the module (notepad here) base address. To do that, list loaded modules with the following command: Output: As output above, the address of the notepad is 00007ff652990000 so take a note of this address.

```bash
start             end                 module name
00007ff6`52990000 00007ff6`529ea000   notepad    (pdb symbols)          C:\ProgramData\Dbg\sym\notepad.pdb\123456789ABCDEF123456789ABCDEF123\notepad.pdb
00007ffb`0e1a0000 00007ffb`0e433000   COMCTL32   (deferred)
00007ffb`29c10000 00007ffb`29d21000   ucrtbase   (deferred)
```

**Expected:** Output: As output above, the address of the notepad is 00007ff652990000 so take a note of this address.

### 4. 2. Examine IMAGE_DOS_HEADER Structure

To get inside the DOS header, run the following command with specified address that we retrieved in the previous section: Output: Maybe what data we should check are e_magic and e_lfanew . e_magic: It contains 2-byte (0x5A4D : MZ in ASCII) data. e_lfanew: It holds an offset of NT Headers.

```bash
dt ntdll!_IMAGE_DOS_HEADER 00007ff6`52990000
```

**Expected:** Output: Maybe what data we should check are e_magic and e_lfanew .

### 5. 2. Examine IMAGE_DOS_HEADER Structure (command 2)

To get inside the DOS header, run the following command with specified address that we retrieved in the previous section: Output: Maybe what data we should check are e_magic and e_lfanew . e_magic: It contains 2-byte (0x5A4D : MZ in ASCII) data. e_lfanew: It holds an offset of NT Headers.

```bash
+0x000 e_magic          : 0x5a4d
   ...
   +0x03c e_lfanew         : 0n240
```

**Expected:** Output: Maybe what data we should check are e_magic and e_lfanew .

### 6. 3. Examine e_magic

Output: As above, we can see the value contains 5A4D.

```bash
dd 00007ff6`52990000 L1
```

**Expected:** Output: As above, we can see the value contains 5A4D.

### 7. 3. Examine e_magic (command 2)

Output: As above, we can see the value contains 5A4D.

```bash
00007ff6`52990000  00905a4d
```

**Expected:** Output: As above, we can see the value contains 5A4D.

### 8. 4. Examine e_lfanew

To see the value of e_lfanew, run the following command with specifying the offset 0x03C: Output: As above, we get 000000f0 . This value is an offset of PE Header.

```bash
dd 00007ff6`52990000+0x03C L1
```

**Expected:** Output: As above, we get 000000f0 .

### 9. 4. Examine e_lfanew (command 2)

To see the value of e_lfanew, run the following command with specifying the offset 0x03C: Output: As above, we get 000000f0 . This value is an offset of PE Header.

```bash
00007ff6`5299003c  000000f0
```

**Expected:** Output: As above, we get 000000f0 .

### 10. 5. Examine PE Header

To get information of PE header, run the following command with specifying the offset 0x0F0: Output: The result value is 00004550 that is \0\0EP (little-endian, so it means PE\0\0 in ASCII.

```bash
dd 00007ff6`52990000+0x0F0 L1
```

**Expected:** Output: The result value is 00004550 that is \0\0EP (little-endian, so it means PE\0\0 in ASCII.

### 11. 5. Examine PE Header (command 2)

To get information of PE header, run the following command with specifying the offset 0x0F0: Output: The result value is 00004550 that is \0\0EP (little-endian, so it means PE\0\0 in ASCII.

```bash
00007ff6`529900f0  00004550
```

**Expected:** Output: The result value is 00004550 that is \0\0EP (little-endian, so it means PE\0\0 in ASCII.

### 12. 1. Get Address of PEB

At first, we need to know the PEB (Process Environment Block) address with the following command: Output: Although the output is large, we can get the address at the first line as above.

```bash
!peb
```

**Expected:** Output: Although the output is large, we can get the address at the first line as above.

## Placeholders to review

`SRV`, `COMCTL32`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
