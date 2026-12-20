# kaboom

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80B2B89849B43B5A`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: misc/kaboom/writeup.md
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/misc/kaboom/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

Need to overflow a 20_000_000 byte buffer with a zip file of at most 1994 bytes (all files in the zip get concatenated) Use repeated central directory headers for the same file contents to increase the unzipped size These params Since we have Make the unzipped data start with "sh\x00" since it's passed to fn

## Concept

Need to overflow a 20_000_000 byte buffer with a zip file of at most 1994 bytes (all files in the zip get concatenated) Use repeated central directory headers for the same file contents to increase the unzipped size These params Since we have Make the unzipped data start with "sh\x00" since it's passed to fn

## Objective

Reproduce the documented solution for kaboom and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- brief writeup:
- brief writeup: (command 2)
- running

## Tools

python, file, git

## Phases

### analysis: brief writeup:

Need to overflow a 20_000_000 byte buffer with a zip file of at most 1994 bytes (all files in the zip get concatenated) Use repeated central directory headers for the same file contents to increase the unzipped size These params Since we have Make the unzipped data start with "sh\x00" since it's passed to fn

```py
MAX_UNCOMPRESSED_SIZE = 1000001
NUM_FILES = 20
```

### analysis: brief writeup: (command 2)

Need to overflow a 20_000_000 byte buffer with a zip file of at most 1994 bytes (all files in the zip get concatenated) Use repeated central directory headers for the same file contents to increase the unzipped size These params Since we have Make the unzipped data start with "sh\x00" since it's passed to fn

```c
struct zip_action {
    char unzipped[MAX_UNZIPPED_SIZE];
    char *(*fn)(const char *, size_t);
    size_t fn_arg;
};
```

### analysis: running

makezip.py is based on https://www.bamsoftware.com/hacks/zipbomb/ and https://www.bamsoftware.com/git/zipbomb.git

```bash
python3 ./soln/makezip.py
python3 ./soln/exploit.py
```

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `misc/kaboom/writeup.md`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/misc/kaboom/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
