# STREAM PARAMETERS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72ED7A090CED71BC`
> Repository: corkami/collisions
> Original path: examples/pepdf.pdf
> Source: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/examples/pepdf.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

startxref points to XREF xref points to each object trailer is parsed references are followed document is rendered

## Concept

startxref points to XREF xref points to each object trailer is parsed references are followed document is rendered

## Objective

Reproduce the documented solution for STREAM PARAMETERS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- %PDF-1.?
- identifier (with / )
- 1
- string

## Phases

### analysis: %PDF-1.?

is checked

**Expected:** >>

### analysis: identifier (with / )

startxref points to XREF xref points to each object trailer is parsed references are followed document is rendered

**Expected:** endobj
...
2 0 obj
<<
...
/Type /Pages

### analysis: 1

Begin text font f1 (Arial) set to size 110

**Expected:** stream
...
BT
...
/F1 110 Tf

### analysis: string

Move to coordinate 10, 400

**Expected:** 10 400 Td

### analysis: pages

output text "Hello World!"

**Expected:** (Hello World!)Tj

### analysis: PARENT

(standard first empty object 0 offset to object 1, rev 0

**Expected:** 0000000000 65535 f
...
0000000010
00000 n

### analysis: table

to object 2... 3...

**Expected:** 0000000047
00000 n
...
0000000111
00000 n

## Source

- Repository: `corkami/collisions`
- Path: `examples/pepdf.pdf`
- Commit: `e3c2088246bdb2ce377e77fdd4742fc6adea0276`
- URL: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/examples/pepdf.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
