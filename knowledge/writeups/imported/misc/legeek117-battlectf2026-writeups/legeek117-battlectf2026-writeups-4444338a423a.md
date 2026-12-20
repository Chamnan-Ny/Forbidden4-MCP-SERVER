# VULN#007 — libarchive 3.8.0 7-Zip SFX ELF OOB Read

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D1119F5E8A4235A`
> Repository: Legeek117/battlectf2026_writeups
> Original path: writeups/vuln-research/vuln007-libarchive-7z.md
> Source: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/vuln-research/vuln007-libarchive-7z.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The service accepts a TCP connection, reads a 4-byte big-endian length prefix, then reads that many bytes as an archive file. It loads the archive with the unmodified libarchive 3.8.0 library (from the uploaded freetype-src.tar.gz… actually libarchive-src.tar.gz), lists entries via the standard archive_read_open_memory → archive_read_next_header loop, and replies with either status: not valid (no crash) or status: crash confirmed (...) plus the flag (ASAN detected a memory error).

## Concept

Located in libarchive/archive_read_support_format_7zip.c, function find_elf_data_sec() (line 742). This function is invoked from the 7-Zip format bidder (line 557) when the input begins with \x7FELF (POSIX 7-Zip SFX) or MZ (Windows PE SFX). Its job is to locate the embedded 7-Zip data section by parsing the ELF section header table.

## Objective

Reproduce the documented solution for VULN#007 — libarchive 3.8.0 7-Zip SFX ELF OOB Read and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The bug
- Exploit construction
- Exploit construction (command 2)
- Exploit construction (command 3)

## Tools

python, file

## Phases

### analysis: The bug

When e_shnum == e_shstrndx (which passes the < check), the index e_shstrndx * e_shentsize equals the full reserved buffer size e_shnum * e_shentsize. Adding 0x10 or 0x14 then reads past the end of the buffer returned by archive_read_ahead. With ASAN enabled and the file loaded via archive_read_open_memory (single heap allocation), those reads land in the heap redzone and crash the process.

```c
e_shoff     = (*dec32)(h + 0x20);
e_shentsize = (*dec16)(h + 0x2E);
e_shnum     = (*dec16)(h + 0x30);
e_shstrndx  = (*dec16)(h + 0x32);

/* BUG: only checks e_shnum < e_shstrndx, allows e_shnum == e_shstrndx */
if (e_shnum < e_shstrndx || e_shentsize < 0x18)
    break;

if (__archive_read_seek(a, e_shoff, SEEK_SET) < 0)
    break;

/* Reserves exactly e_shnum * e_shentsize bytes */
h = __archive_read_ahead(a, (size_t)e_shnum * (size_t)e_shentsize, NULL);
if (h == NULL)
    break;

/* Reads at h + e_shstrndx * e_shentsize + 0x10 and + 0x14 */
strtab_offset = (*dec32)(h + e_shstrndx * e_shentsize + 0x10);
strtab_size   = (*dec32)(h + e_shstrndx * e_shentsize + 0x14);
```

**Expected:** returned by archive_read_ahead.

### exploitation: Exploit construction

We craft an 81-byte ELF32 little-endian file that libarchive's 7-Zip bidder recognises as a potential SFX archive and hands to find_elf_data_sec(). The ELF header fields are set so that: After archive_read_ahead(73) returns h = buf (the 81-byte heap allocation), the code computes: Both reads are in the ASAN redzone. The first one (le32(buf + 89)) triggers: The service wrapper detects the ASAN crash and returns:

Documented artifact:
strtab_offset = le32(h + 1*73 + 0x10) = le32(buf + 89)   ← past the 81-byte allocation
strtab_size   = le32(h + 1*73 + 0x14) = le32(buf + 93)   ← past the 81-byte allocation

**Expected:** returns h = buf (the 81-byte heap allocation), the code computes: Both reads are in the ASAN redzone.

### exploitation: Exploit construction (command 2)

We craft an 81-byte ELF32 little-endian file that libarchive's 7-Zip bidder recognises as a potential SFX archive and hands to find_elf_data_sec(). The ELF header fields are set so that: After archive_read_ahead(73) returns h = buf (the 81-byte heap allocation), the code computes: Both reads are in the ASAN redzone. The first one (le32(buf + 89)) triggers: The service wrapper detects the ASAN crash and returns:

Documented artifact:
==PID== ERROR: AddressSanitizer: heap-buffer-overflow
READ of size 4 at 0x... offset 89 in 81-byte region

**Expected:** returns h = buf (the 81-byte heap allocation), the code computes: Both reads are in the ASAN redzone.

### exploitation: Exploit construction (command 3)

We craft an 81-byte ELF32 little-endian file that libarchive's 7-Zip bidder recognises as a potential SFX archive and hands to find_elf_data_sec(). The ELF header fields are set so that: After archive_read_ahead(73) returns h = buf (the 81-byte heap allocation), the code computes: Both reads are in the ASAN redzone. The first one (le32(buf + 89)) triggers: The service wrapper detects the ASAN crash and returns:

Documented artifact:
status: crash confirmed (heap-buffer-overflow in 7zip SFX detection)
FLAG: <REDACTED_FLAG>

**Expected:** returns h = buf (the 81-byte heap allocation), the code computes: Both reads are in the ASAN redzone.

## Lessons Learned

- libarchive 3.8.0's 7-Zip SFX ELF parser (find_elf_data_sec)
- The check e_shnum < e_shstrndx should be e_shnum <= e_shstrndx
- With ASAN + archive_read_open_memory, the file lives in a single
- The fix was merged upstream in commit dc6c0c5f (post-3.8.0).

## Source

- Repository: `Legeek117/battlectf2026_writeups`
- Path: `writeups/vuln-research/vuln007-libarchive-7z.md`
- Commit: `22ceb19d52c85bcfcd4bdc0c2395ebe352178bad`
- URL: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/vuln-research/vuln007-libarchive-7z.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
