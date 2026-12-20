# MMA-CTF-2015: how-to-use-30

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3ECED511BB58E77E`
> Repository: ctfs/write-ups-2015
> Original path: mma-ctf-2015/reverse/how-to-use-30/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/reverse/how-to-use-30/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Mma CTF 2015
**Difficulty:** 

## Description

by polym Keywords: Windows PE32 DLL stdcall Calling Convention FPO Frame Pointer Omission We are given a PE32 executable DLL for Windows: Running the binary through pedump, we see we deal with a DLL that imports standard functions from MSVCR90.dll and KERNEL32.dll, while exporting one weirdly named function ?fnhowtouse@@YAHH@Z: We disassemble the binary using radare2 and jump to said function to see the following: We can see that the function reserves 0xb4 Bytes for local variables as well as the use of the Frame Pointer Omission Optimization, in which local variables are referenced from the current stack pointer (esp) position instead of a static stack base pointer (ebp). We can also see se

## Concept

by polym Keywords: Windows PE32 DLL stdcall Calling Convention FPO Frame Pointer Omission We are given a PE32 executable DLL for Windows: Running the binary through pedump, we see we deal with a DLL that imports standard functions from MSVCR90.dll and KERNEL32.dll, while exporting one weirdly named function ?fnhowtouse@@YAHH@Z: We disassemble the binary using radare2 and jump to said function to see the following: We can see that the function reserves 0xb4 Bytes for local variables as well as the use of the Frame Pointer Omission Optimization, in which local variables are referenced from the current stack pointer (esp) position instead of a static stack base pointer (ebp). We can also see se

## Objective

Reproduce the documented solution for MMA-CTF-2015: how-to-use-30 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, radare2

## Phases

### analysis: Write-up

by polym Keywords: Windows PE32 DLL stdcall Calling Convention FPO Frame Pointer Omission We are given a PE32 executable DLL for Windows: Running the binary through pedump, we see we deal with a DLL that imports standard functions from MSVCR90.dll and KERNEL32.dll, while exporting one weirdly named function ?fnhowtouse@@YAHH@Z: We disassemble the binary using radare2 and jump to said function to see the following: We can see that the function reserves 0xb4 Bytes for local variables as well as th

```bash
file howtouse-8913ee93d7d40c9859ee0a29c456d54ba44aabf78ebdbc4e1be016af62c8a606
howtouse-8913ee93d7d40c9859ee0a29c456d54ba44aabf78ebdbc4e1be016af62c8a606: PE32 executable (DLL) (GUI) Intel 80386, for MS Windows
```

**Expected:** $ pedump how.dll 

=== MZ Header ===

                     signature:                     "MZ"
           bytes_in_last_block:        144          0x90
[...]
               Characteristics:       8450        0x2102  EXECUTABLE_IMAGE, 32BIT_MACHINE, DLL
[...]
=== IMPORTS ===

MODULE_NAME      HINT   ORD  FUNCTION_NAME
MSVCR90.dll       276        _lock
MSVCR90.dll        96        __dllonexit
[...]
MSVCR90.dll       16a        _encode_pointer
KERNEL32.dll      1aa        GetCurrentProcessId
[...]
=== EXPORTS ===
[...]
  ORD ENTRY_VA  NAME
    1     1130  ?fnhowtouse@@YAHH@Z
[..,]
...
-------------------
esp_new |EDI |ESI |
esp+00h |M   |M   |
esp+08h |A   |{   |
esp+10h |f   |c   |
esp+18h |7   |d   |
esp+20h |9   |0   |
esp+28h |c   |a   |
esp+30h |0   |0   |
esp+38h |1   |f   |
esp+40h |c   |8   |
esp+48h |7   |1   |
esp+50h |2   |4   |
esp+58h |9   |7   |
esp+60h |d   |8   |
esp+68h |8   |d   |
esp+70h |9   |e   |
esp+78h |e   |7   |
esp+80h |e   |f   |
esp+88h |a   |9   |
esp+90h |e   |9   |
esp+98h |b   |3   |
esp+A0h |2   |e   |
esp+A8h |d   |8   |
esp+B0h |}   |    |
esp+B8h |    |    |
[...]
-------------------

### analysis: Write-up (command 2)

by polym Keywords: Windows PE32 DLL stdcall Calling Convention FPO Frame Pointer Omission We are given a PE32 executable DLL for Windows: Running the binary through pedump, we see we deal with a DLL that imports standard functions from MSVCR90.dll and KERNEL32.dll, while exporting one weirdly named function ?fnhowtouse@@YAHH@Z: We disassemble the binary using radare2 and jump to said function to see the following: We can see that the function reserves 0xb4 Bytes for local variables as well as th

Documented artifact:
10001000 -
10001010 a
10001020 b
10001030 c
10001040 d
10001050 e
10001060 f
10001070 A
10001080 M
10001090 0
100010A0 1
100010B0 2
100010C0 3
100010D0 4
100010E0 7
100010F0 8
10001100 9
10001110 {
10001120 }

**Expected:** $ pedump how.dll 

=== MZ Header ===

                     signature:                     "MZ"
           bytes_in_last_block:        144          0x90
[...]
               Characteristics:       8450        0x2102  EXECUTABLE_IMAGE, 32BIT_MACHINE, DLL
[...]
=== IMPORTS ===

MODULE_NAME      HINT   ORD  FUNCTION_NAME
MSVCR90.dll       276        _lock
MSVCR90.dll        96        __dllonexit
[...]
MSVCR90.dll       16a        _encode_pointer
KERNEL32.dll      1aa        GetCurrentProcessId
[...]
=== EXPORTS ===
[...]
  ORD ENTRY_VA  NAME
    1     1130  ?fnhowtouse@@YAHH@Z
[..,]
...
-------------------
esp_new |EDI |ESI |
esp+00h |M   |M   |
esp+08h |A   |{   |
esp+10h |f   |c   |
esp+18h |7   |d   |
esp+20h |9   |0   |
esp+28h |c   |a   |
esp+30h |0   |0   |
esp+38h |1   |f   |
esp+40h |c   |8   |
esp+48h |7   |1   |
esp+50h |2   |4   |
esp+58h |9   |7   |
esp+60h |d   |8   |
esp+68h |8   |d   |
esp+70h |9   |e   |
esp+78h |e   |7   |
esp+80h |e   |f   |
esp+88h |a   |9   |
esp+90h |e   |9   |
esp+98h |b   |3   |
esp+A0h |2   |e   |
esp+A8h |d   |8   |
esp+B0h |}   |    |
esp+B8h |    |    |
[...]
-------------------

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `mma-ctf-2015/reverse/how-to-use-30/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/reverse/how-to-use-30/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
