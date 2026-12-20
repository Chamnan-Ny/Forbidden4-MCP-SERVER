# The Alphabet That Wasn't There

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D90820C3EF14E5ED`
> Repository: hax1ng/Cryovault-2026-Quals
> Original path: forensics/the-alphabet-that-wasnt-there/README.md
> Source: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/the-alphabet-that-wasnt-there/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Cryovault 2026 Quals
**Difficulty:** 

## Description

Decode the 16×16 symbol grid on the page of the document in damaged.pdf whose catalog carries the /CaseID bytes <REDACTED_HASH>. In reference.pdf the n-th symbol from the left is the n-th hex digit of 8bd4e257f916c30a. Reading order, in the page's default user space: rows top→bottom (descending baseline y), left→right within a row (ascending baseline x). A symbol drawn rotated is still the same symbol. Evidence fields, in order: the CaseID (32 lowercase hex), then the grid (256 lowercase hex, in reading order). Those two strings are fed through scrypt + AES-GCM (recipe supplied with the challenge) to produce the flag. Flag format: isfcr{...}. Given: reference.pdf (the 16-symbol alphabet) and damaged.pdf (several PDF revisions ending in a damaged one).

## Concept

Reproduce the documented solution for The Alphabet That Wasn't There and recover the flag.

## Objective

Reproduce the documented solution for The Alphabet That Wasn't There and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Initial Analysis
- Exploitation
- Flag

## Tools

python, strings, file

## Phases

### analysis: Initial Analysis

The task *sounds* like OCR, but it's really PDF forensics. damaged.pdf contains two complete revisions plus ~42 KB of trailing objects with no final xref / startxref — that missing final cross-reference is the damage. Among the loose trailing objects: object stream 226 (the catalog with the requested /CaseID), object stream 225 (page object 3), a new page tree 2, and many fonts/forms for the final page. mutool clean -d damaged.pdf recovered.pdf reconstructs a usable file — but its scan-based rep

**Expected:** first startxref:  15118
second startxref: 22231   (/Prev 15118)
final file size:  64872   (trailing objects, no final xref)

### exploitation: Exploitation

1. Repair while respecting the xref. mutool clean the damaged file, then ensure object 10 / the /Ov Do overlay is not applied, giving the correct target page. 2. Build shape fingerprints. For each Type3 glyph: decode its CharProc, collect re rectangle ops with their fill rule and the glyph cm transform, rasterize to unit cells, translate to origin, generate all 4 rotations, and take the lexicographically smallest as the fingerprint. Map the 16 reference fingerprints to the digits of 8bd4e257f916

**Expected:** e7463684552dfb02 7076afdf977a1a94 bb89d9112b4ace4b c9207e7c18b3fbf5
5526ba3a9e437c7d 6c4a3ef3bf7e0dcd 4694f7288fc5d4c1 89be389bbbaadd51
4031b50de7eba382 0e5230915ddfa4bc c793d2b7aa7c880f 1900cd60b1caedd9
507009b6658d86d3 ce052d46f8f4c16d 13c9e5e6302733f3 906ff5e24f690ab6
...
$ python3 decrypt_flag.py
FLAG: <REDACTED_FLAG>

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- A PDF can hold several historical revisions at once; objects after the last %%EOF may be a damaged final update.
- An xref free entry (type 0) means an object is deleted even if its bytes still sit in the file — scan-based repair tools happily resurrect it.
- Type3 fonts are drawing programs: compare glyph *shapes* (rotation-canonicalized) when codes/names are randomized.
- Page /Rotate is display-only; "default user space" ordering ignores it.
- AES-GCM authentication is the oracle — a plausible grid that fails the tag means you got the forensics wrong.

## Source

- Repository: `hax1ng/Cryovault-2026-Quals`
- Path: `forensics/the-alphabet-that-wasnt-there/README.md`
- Commit: `f93878a9e631c8fa68c5a49d1e1add381aec4b5b`
- URL: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/the-alphabet-that-wasnt-there/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
