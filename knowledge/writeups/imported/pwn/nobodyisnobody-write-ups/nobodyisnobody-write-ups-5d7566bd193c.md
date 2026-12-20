# write flag where.series

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E07BE910C707F7C2`
> Repository: nobodyisnobody/write-ups
> Original path: Google.CTF.Quals.2023/pwn/write-flag-where.series/README.md
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/Google.CTF.Quals.2023/pwn/write-flag-where.series/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Google.CTF.Quals.2023
**Difficulty:** 

## Description

were a serie of 3 challenges from Google CTF Quals 2023. not really difficult, just tricky basically the programs give us the memory mapping address by dumping /proc/self/maps then you can write the number of characters you want from the flag, where you want in memory. The program use /proc/self/memfor doing that, you can write over read-only zones too.. well so here are the solutions:

## Concept

were a serie of 3 challenges from Google CTF Quals 2023. not really difficult, just tricky basically the programs give us the memory mapping address by dumping /proc/self/maps then you can write the number of characters you want from the flag, where you want in memory. The program use /proc/self/memfor doing that, you can write over read-only zones too.. well so here are the solutions:

## Objective

Reproduce the documented solution for write flag where.series and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2nd - write-flag-where2:
- 2nd - write-flag-where2: (command 2)
- 2nd - write-flag-where2: (command 3)

## Phases

### flag_recovery: 2nd - write-flag-where2:

this time the dprintf message output was removed from the main loop, but by inspecting the code after the exit part, you can see that there is a dprintf code given by the challenge author that is not reachable. so the idea, is to write the flag over the *"Somehow you got here??\n"* string at offset 0x20d5 with the flag. then to overwrite the call _exitopcodes at offset 0x1440 to 0x1444, with the flag..to nop it.. we know the flag start by "<REDACTED_FLAG>", or 4354467B in hexadecimal. like you see , by usi

Documented artifact:
.text:000000000000143B                                  loc_143B:                               ; CODE XREF: main+24F↑j
.text:000000000000143B BF 00 00 00 00                                   mov     edi, 0          ; status
.text:0000000000001440 E8 8B FC FF FF                                   call    _exit
.text:0000000000001445                                  ; -----------------------------------------------
.text:0000000000001445 8B 45 F4                                         mov     eax, [rbp+var_C]
.text:0000000000001448 48 8D 15 86 0C 00 00                             lea     rdx, large cs:20D5h ; "Somehow you got here??\n"
.text:000000000000144F 48 89 D6                                         mov     rsi, rdx        ; fmt
.text:0000000000001452 89 C7                                            mov     edi, eax        ; fd
.text:0000000000001454 B8 00 00 00 00                                   mov     eax, 0
.text:0000000000001459 E8 32 FC FF FF

**Expected:** output was removed from the main loop, but by inspecting the code after the exit part, you can see that there is a dprintf code given by the challenge author that is not reachable.

### flag_recovery: 2nd - write-flag-where2: (command 2)

this time the dprintf message output was removed from the main loop, but by inspecting the code after the exit part, you can see that there is a dprintf code given by the challenge author that is not reachable. so the idea, is to write the flag over the *"Somehow you got here??\n"* string at offset 0x20d5 with the flag. then to overwrite the call _exitopcodes at offset 0x1440 to 0x1444, with the flag..to nop it.. we know the flag start by "<REDACTED_FLAG>", or 4354467B in hexadecimal. like you see , by usi

```bash
pwn disasm -c amd64 '4354'
   0:    43 54                    rex.XB push r12
```

**Expected:** output was removed from the main loop, but by inspecting the code after the exit part, you can see that there is a dprintf code given by the challenge author that is not reachable.

### flag_recovery: 2nd - write-flag-where2: (command 3)

this time the dprintf message output was removed from the main loop, but by inspecting the code after the exit part, you can see that there is a dprintf code given by the challenge author that is not reachable. so the idea, is to write the flag over the *"Somehow you got here??\n"* string at offset 0x20d5 with the flag. then to overwrite the call _exitopcodes at offset 0x1440 to 0x1444, with the flag..to nop it.. we know the flag start by "<REDACTED_FLAG>", or 4354467B in hexadecimal. like you see , by usi

```bash
pwn disasm -c amd64 '54'
   0:    54                       push   rsp
```

**Expected:** output was removed from the main loop, but by inspecting the code after the exit part, you can see that there is a dprintf code given by the challenge author that is not reachable.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `Google.CTF.Quals.2023/pwn/write-flag-where.series/README.md`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/Google.CTF.Quals.2023/pwn/write-flag-where.series/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
