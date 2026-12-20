# VULN#006 — FreeType embedded BDF property lookup OOB read

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-245A8705263057CB`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: VULN006.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/VULN006.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

VULN#006 — 94 points. A font-inspection service loads whatever font file you send it and reads one piece of metadata off it. The service takes a 4-byte big-endian length followed by the raw font bytes. The handout is a FreeType 2.14.1 source tree plus a small harness. The target is a crash oracle: only the intended memory-safety bug returns the flag.

## Concept

VULN#006 — 94 points. A font-inspection service loads whatever font file you send it and reads one piece of metadata off it. The service takes a 4-byte big-endian length followed by the raw font bytes. The handout is a FreeType 2.14.1 source tree plus a small harness. The target is a crash oracle: only the intended memory-safety bug returns the flag.

## Objective

Reproduce the documented solution for VULN#006 — FreeType embedded BDF property lookup OOB read and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Harness and target path
- The bug
- PoC construction

## Tools

python, strings, file

## Phases

### analysis: Harness and target path

harness/harness.c performs exactly three FreeType calls: The last call reads the embedded BDF table of an SFNT font — the path through src/sfnt/ttbdf.c, not the standalone BDF driver. The source tree is byte-identical to upstream 2.14.1 (only harness/ was added).

```c
FT_New_Memory_Face(library, buf, len, 0, &face);
FT_Set_Pixel_Sizes(face, 0, 16);
FT_Get_BDF_Property(face, "FOO", &prop);
```

### analysis: The bug

tt_face_find_bdf_prop() validates the property's string offset against strings_size but then gives ft_memchr() the *full* string-table size instead of the remaining size: The scan starts at strings + value, so it can read up to value bytes past the end of the string table. With value = strings_size - 1 and no NUL byte after the last offset, the memchr walks off the allocation. The bug dates back to 2005. It was fixed by FreeType commit b6c6934 (2026-07-19, *"src/sfnt/ttbdf.c (tt_face_find_bdf_pr

```c
if ( value strings_size &&
     ft_memchr( bdf->strings + value, 0, bdf->strings_size ) )
```

### analysis: PoC construction

The PoC is a minimal SFNT built with FontTools containing a BDF table that ends exactly at the end of the file: ft_memchr(strings + 1021, 0, 1022) reads one byte from the final table byte and then continues past the allocation. ASAN confirms: PoC:

**Expected:** ERROR: AddressSanitizer: heap-buffer-overflow ... memchr
  #1 tt_face_find_bdf_prop   src/sfnt/ttbdf.c:216
  #2 FT_Get_BDF_Property     src/base/ftbdf.c:82
  #3 main                    harness/harness.c:67
0 bytes to the right of 1936-byte region
...
foo.ttf
1,936 bytes
sha256 d88f2cb9f9cdf46370ce05ba55ae58b17ac0d337407f141eecfb92a550517921

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `VULN006.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/VULN006.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
