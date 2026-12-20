# 01 — File Structure & Syntax

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD0D11F835B7D800`
> Repository: laudebugs/laminapdf
> Original path: docs/research/pdf/01-file-structure.md
> Source: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/01-file-structure.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Writer defaults: Header %PDF-1.7, or %PDF-2.0 when 2.0 features are used, plus the binary marker. LF line endings. Xref entries nnnnnnnnnn ggggg n\r\n. Always write /ID, generated from a content hash so output is deterministic, with an option for a random ID. Default to object streams + cross-reference streams (smaller files, universally supported since about 2005). Offer a "classic" mode for maximal compatibility and debugging, and a "QDF-like" readable mode (uncompressed, one object per line, comments with object labels). Deterministic output: stable object numbering, sorted dictionary keys only where semantics allow it, no timestamps unless requested. This makes golden-file tests possible. Streams: FlateDecode with a configurable level. PNG Up predictor for xref streams. Never LZW. Never BrotliDecode by default. /Length written directly when known, indirectly when streaming. A balance

## Concept

Writer defaults: Header %PDF-1.7, or %PDF-2.0 when 2.0 features are used, plus the binary marker. LF line endings. Xref entries nnnnnnnnnn ggggg n\r\n. Always write /ID, generated from a content hash so output is deterministic, with an option for a random ID. Default to object streams + cross-reference streams (smaller files, universally supported since about 2005). Offer a "classic" mode for maximal compatibility and debugging, and a "QDF-like" readable mode (uncompressed, one object per line, comments with object labels). Deterministic output: stable object numbering, sorted dictionary keys only where semantics allow it, no timestamps unless requested. This makes golden-file tests possible. Streams: FlateDecode with a configurable level. PNG Up predictor for xref streams. Never LZW. Never BrotliDecode by default. /Length written directly when known, indirectly when streaming. A balance

## Objective

Reproduce the documented solution for 01 — File Structure & Syntax and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3.3 Header and binary marker (§7.5.2)
- 4.6 Streams (§7.3.8)
- 4.7 Indirect objects and references (§7.3.10)
- 5. Physical file structure (§7.5)

## Tools

python, strings, file, john, qpdf, pdfinfo

## Phases

### analysis: 3.3 Header and binary marker (§7.5.2)

The header is %PDF- followed by the version: 1.0…1.7 or 2.0. The spec says it is at byte 0. Real-world tolerance: Acrobat accepts the header anywhere within the first 1024 bytes (an implementation note in the old Adobe PDF Reference; ISO 32000-1 §7.5.2 has no such allowance and simply says the header is the first line). Other major readers do the same. This tolerance is the root of many polyglot tricks (§13). If the file contains binary data, which nearly every file does, the header line shall b

**Expected:** %PDF-1.7\n
%âãÏÓ\n          ← bytes 25 E2 E3 CF D3 0A

### analysis: 4.6 Streams (§7.3.8)

A stream is a dictionary followed by a byte sequence. Streams must be indirect objects (inside n g obj … endobj). A direct stream would make the object model ambiguous. /Length (required) is the number of bytes between the EOL after stream and the EOL before endstream. It may be an indirect reference (/Length 6 0 R). This lets a single-pass writer stream compressed output without knowing its size in advance, then write 6 0 obj 12345 endobj afterwards. Other common stream dictionary keys: Content

Documented artifact:
>
stream⏎                ← EOL here must be CR LF or LF (not CR alone)
…exactly /Length bytes of (encoded) data…
⏎endstream              ← an EOL before endstream SHOULD be present, NOT counted in /Length

**Expected:** output without knowing its size in advance, then write 6 0 obj 12345 endobj afterwards.

### analysis: 4.7 Indirect objects and references (§7.3.10)

Object number: positive integer. Object 0 is reserved as the head of the free list. Generation number: non-negative integer up to 65,535. All objects in a newly written file have generation 0. The generation only grows when an object number is freed and reused in an incremental update (§5.3). The pair (number, generation) identifies the object. A reference to an undefined object is a reference to the null object and is not an error (§7.3.9, §7.3.10). The spec states this for nonexistent objects;

Documented artifact:
12 0 obj          ← object number 12, generation 0
  >
endobj

/Parent 12 0 R    ← an indirect reference to it

### analysis: 5. Physical file structure (§7.5)

A conventional ("classic") PDF has four parts: All offsets are byte offsets from the start of the file (byte 0 is the % of %PDF). Some readers measure offsets relative to the header when junk comes before it, so a reader has to guess which convention a broken file used (§11).

Documented artifact:
+-------------------------------+  offset 0
| Header        %PDF-1.7        |
|               %âãÏÓ           |
+-------------------------------+
| Body          1 0 obj … endobj|
|               2 0 obj … endobj|
|               …               |
+-------------------------------+  ← byte offset X
| Cross-reference table         |
|   xref                        |
|   0 6                         |
|   0000000000 65535 f␍␊        |
|   0000000015 00000 n␍␊        |
|   …                           |
+-------------------------------+
| Trailer                       |
|   trailer                     |
|   > |
|   startxref                   |
|   X                           |
|   %%EOF                       |
+-------------------------------+

### analysis: 5.2 The `startxref` / `%%EOF` tail

startxref is followed by the byte offset of the last cross-reference section. That is either the xref keyword of a table, or the n g obj of a cross-reference stream. %%EOF ends the file, and each trailer of an incremental update ends with its own %%EOF (§7.5.6). Acrobat only searches the last 1024 bytes for %%EOF (an old Adobe implementation note, not part of ISO 32000-1). Garbage after %%EOF (padding added by mail gateways or web servers) is common, so readers search backwards for startxref rat

**Expected:** startxref
416
%%EOF

### analysis: 5.3 The cross-reference table (§7.5.4)

The table maps object numbers to byte offsets. It is made of one or more subsections, each starting with a line first count: Each entry is exactly 20 bytes, so entry *k* of a subsection can be found by arithmetic: For in-use (n) entries, nnnnnnnnnn is the 10-digit, zero-padded byte offset of the n g obj line, and ggggg is the 5-digit generation. For free (f) entries, nnnnnnnnnn is the object number of the next free object, and ggggg is the generation number to use if this number is reused. The f

Documented artifact:
xref
0 6                      ← subsection: objects 0..5
0000000000 65535 f␍␊
0000000015 00000 n␍␊
0000000064 00000 n␍␊
0000000121 00000 n␍␊
0000000253 00000 n␍␊
0000000323 00000 n␍␊

### analysis: 5.3 The cross-reference table (§7.5.4) (command 2)

The table maps object numbers to byte offsets. It is made of one or more subsections, each starting with a line first count: Each entry is exactly 20 bytes, so entry *k* of a subsection can be found by arithmetic: For in-use (n) entries, nnnnnnnnnn is the 10-digit, zero-padded byte offset of the n g obj line, and ggggg is the 5-digit generation. For free (f) entries, nnnnnnnnnn is the object number of the next free object, and ggggg is the generation number to use if this number is reused. The f

Documented artifact:
nnnnnnnnnn ggggg n eol
└──10────┘ └─5─┘ │ └2┘
 offset    gen   type   2-byte EOL: SP CR, SP LF, or CR LF
  (or next free obj#)  ('n' in use, 'f' free)

### analysis: 5.3 The cross-reference table (§7.5.4) (command 3)

The table maps object numbers to byte offsets. It is made of one or more subsections, each starting with a line first count: Each entry is exactly 20 bytes, so entry *k* of a subsection can be found by arithmetic: For in-use (n) entries, nnnnnnnnnn is the 10-digit, zero-padded byte offset of the n g obj line, and ggggg is the 5-digit generation. For free (f) entries, nnnnnnnnnn is the object number of the next free object, and ggggg is the generation number to use if this number is reused. The f

Documented artifact:
xref
0 1
0000000000 65535 f␍␊
3 1
0000025325 00000 n␍␊
23 2
0000025518 00002 n␍␊
0000025635 00000 n␍␊

### analysis: 5.4 The trailer dictionary (§7.5.5, Table 15)

In an incremental update, each trailer repeats all keys of the previous trailer except /Prev, whether their values changed or not (changed keys carry their new values), and adds a new /Prev (§7.5.6). A reader uses the newest trailer's /Root, /Info, /Encrypt and /ID.

Documented artifact:
trailer
 ] >>

### analysis: 6.1 Object streams (`/Type /ObjStm`)

An object stream packs many non-stream objects into one (usually Flate-compressed) stream: Decoded content (taken from our verified example in §12.4): /N: number of objects. /First: byte offset of the first object within the decoded data. /Extends: optional reference to another object stream that this one logically extends (rarely used). Objects inside are written without n g obj / endobj. Their generation is implicitly 0. What cannot go in an object stream: stream objects objects with generatio

Documented artifact:
6 0 obj
>
stream
…compressed bytes…
endstream
endobj

### analysis: 6.1 Object streams (`/Type /ObjStm`) (command 2)

An object stream packs many non-stream objects into one (usually Flate-compressed) stream: Decoded content (taken from our verified example in §12.4): /N: number of objects. /First: byte offset of the first object within the decoded data. /Extends: optional reference to another object stream that this one logically extends (rarely used). Objects inside are written without n g obj / endobj. Their generation is implicitly 0. What cannot go in an object stream: stream objects objects with generatio

Documented artifact:
1 0 2 30 3 66 4 163 > > > >
└────── header ────┘└── object data starts at /First = 20 ──────────────────────────────────────────────────────────────
pairs: (objnum, offset relative to /First)

### analysis: 6.2 Cross-reference streams (`/Type /XRef`)

A cross-reference stream replaces both the xref table and the trailer. Its dictionary carries the trailer keys (/Size /Root /Info /ID /Encrypt /Prev), and startxref points at the stream object: Rows are fixed-width, big-endian binary integers. After decoding (often with a PNG Up predictor, /DecodeParms >, to make the delta-like data compress better), each row means: Decoded rows of the verified example (W = [1 2 1]): Rules worth knowing: The cross-reference stream needs an xref entry like any in

Documented artifact:
7 0 obj
>
stream
…binary rows…
endstream
endobj
startxref
362
%%EOF

## Source

- Repository: `laudebugs/laminapdf`
- Path: `docs/research/pdf/01-file-structure.md`
- Commit: `1552e431d33ac6ef1e0f25411c4bfa78e20d1257`
- URL: https://github.com/laudebugs/laminapdf/blob/1552e431d33ac6ef1e0f25411c4bfa78e20d1257/docs/research/pdf/01-file-structure.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
