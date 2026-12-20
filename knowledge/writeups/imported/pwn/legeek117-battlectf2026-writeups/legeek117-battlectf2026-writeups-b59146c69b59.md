# PWN#004 — Pets Shelter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57E6F02D206F5787`
> Repository: Legeek117/battlectf2026_writeups
> Original path: writeups/pwn/pwn004-pets.md
> Source: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/pwn/pwn004-pets.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Unknown
**Difficulty:** 

## Description

A C++ "pet shelter" (Add/Remove/Poke/Speak pet, Add/Remove/Peek note, leak, exit) over the same hand-written pool allocator as PWN#003. Two memory bugs: poke pet = read(0, stack, 0x20) + memcpy(pets[idx], stack, len) into a freed object → freelist poisoning; remove pet = call *(*(pets[idx])+8) (virtual call) with no whitelist check. Same primitives as PWN#003 give arbitrary read/write within the binary. Because every note index is single-use and the binary exits on EOF, we go all the way to FILE-structure exploitation: FSOP "House of Apple 2" through the wide vtable, hijacking _IO_list_all and triggering on exit(0) (option 8, or EOF in read_long) → _IO_wfile_overflow → _IO_wdoallocbuf → syst

## Concept

A C++ "pet shelter" (Add/Remove/Poke/Speak pet, Add/Remove/Peek note, leak, exit) over the same hand-written pool allocator as PWN#003. Two memory bugs: poke pet = read(0, stack, 0x20) + memcpy(pets[idx], stack, len) into a freed object → freelist poisoning; remove pet = call *(*(pets[idx])+8) (virtual call) with no whitelist check. Same primitives as PWN#003 give arbitrary read/write within the binary. Because every note index is single-use and the binary exits on EOF, we go all the way to FILE-structure exploitation: FSOP "House of Apple 2" through the wide vtable, hijacking _IO_list_all and triggering on exit(0) (option 8, or EOF in read_long) → _IO_wfile_overflow → _IO_wdoallocbuf → syst

## Objective

Reproduce the documented solution for PWN#004 — Pets Shelter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The trap: re-pointed ELF entry
- 6. FSOP — House of Apple 2 (trigger on `exit`)

## Tools

python, file

## Phases

### analysis: 1. The trap: re-pointed ELF entry

The provided binary is booby-trapped: its .e_entry (0x269e) points at a junk trampoline that SIGSEGVs *before* main, on purpose. The real _start is at 0x1130. Fix for local testing — patch e_entry: Remote was already run with the correct entry, so this only affects local runs.

```python
# copy 'pets' -> pets_e ; then
data = open("pets_e","rb").read()
# ELF64 header e_entry at file offset 0x18
open("pets_e","wb").write(data[:0x18] + struct.pack("<Q", 0x1130) + data[0x20:])
```

### analysis: 6. FSOP — House of Apple 2 (trigger on `exit`)

Because every index is single-use and there is no direct system(x) gadget with controlled rdi, we hijack the exit(0) path (option 8, or EOF) via _IO_cleanup → _IO_flush_all. Chain: F[0x00] = " /bin/sh" — low byte 0x20, so _IO_NO_WRITES (bit 3) is CLEAR; and as a C string this is " /bin/sh", which system happily runs. (This is the bug that cost hours: the natural "/bin/sh\x00" has low byte 0x2f → bit 3 set → _IO_wfile_overflow returns EBADF and _IO_wdoallocbuf is never reached.) F[0x28] = 1 (_IO_

Documented artifact:
_IO_list_all = F
_IO_flush_all walks the list; F->_wide_data  ->  _IO_wfile_overflow(F)
  _IO_wfile_overflow:  if (_flags & _IO_NO_WRITES(0x8)) -> EBADF (NO doallocate!)
                       else if (_wide->_IO_write_base  _IO_wdoallocbuf(F)
  _IO_wdoallocbuf: call _wide->_wide_vtable->__doallocate(F)

**Expected:** returns EBADF and _IO_wdoallocbuf is never reached.

## Source

- Repository: `Legeek117/battlectf2026_writeups`
- Path: `writeups/pwn/pwn004-pets.md`
- Commit: `22ceb19d52c85bcfcd4bdc0c2395ebe352178bad`
- URL: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/pwn/pwn004-pets.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
