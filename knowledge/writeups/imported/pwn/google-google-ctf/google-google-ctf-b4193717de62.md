# Google CTF 2023 - pwn: UBF writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7690B2459D52578`
> Repository: google/google-ctf
> Original path: 2023/quals/pwn-ubf/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/pwn-ubf/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

Public 2023 write-up for Google CTF 2023 - pwn: UBF writeup.

## Concept

Public 2023 write-up for Google CTF 2023 - pwn: UBF writeup.

## Objective

Reproduce the documented solution for Google CTF 2023 - pwn: UBF writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
struct ubf_packed {
  int block_size;
  char type;
  short count;
  short metadata_size;
  // metadata[metadata_size]
  // data[count]
};

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
if (packed->metadata_size != packed->count * sizeof(short))

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
char* data = (char*)unpacked->raw_data + unpacked->metadata_size;
  char* end = (char*)unpacked->raw_data + unpacked->raw_size;
  for (int i = 0; i count; ++i) {
    if (data + i >= end) break;
    data[i] = !!data[i];
  }

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/pwn-ubf/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/pwn-ubf/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
