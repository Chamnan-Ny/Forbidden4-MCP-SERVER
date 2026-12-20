# Python Storage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-569BEF8E1607DDF2`
> Repository: google/google-ctf
> Original path: 2024/quals/misc-py-storage/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/misc-py-storage/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2024
**Difficulty:** 

## Description

The solution for the challenge relies on the fact that python implements a so called *Universal Newline* to address the newline difference across platforms. If you're interested in the detail, you can refer to pep-278, but the basic idea is that no matter what platform the python is on, it will always regards the following three sequences as newline by default: 1. CR LF (Windows) 2. LF (Unix) 3. CR (Old Macintosh) Most of the common systems nowadays include at least the LF in its newline sequence, so it is easy to overlook that CR alone could be a newline and is in fact built into any common python release.

## Concept

The solution for the challenge relies on the fact that python implements a so called *Universal Newline* to address the newline difference across platforms. If you're interested in the detail, you can refer to pep-278, but the basic idea is that no matter what platform the python is on, it will always regards the following three sequences as newline by default: 1. CR LF (Windows) 2. LF (Unix) 3. CR (Old Macintosh) Most of the common systems nowadays include at least the LF in its newline sequence, so it is easy to overlook that CR alone could be a newline and is in fact built into any common python release.

## Objective

Reproduce the documented solution for Python Storage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

When validating the key/value pair to insert into the database, the implementation checks whether there's a LF inside the sequence. The intention is to confine a single entry into a single line, so the logic to enumerate entries is basically enumerating lines. Unfortunately, as a CR is regarded as newline as well, it is totally possible to insert an entry which will then be parsed as two entries later on. As a result, the permission check guarding secret entry can be bypassed and we're free to m

**Expected:** add x x\rsecret_password:x

## Source

- Repository: `google/google-ctf`
- Path: `2024/quals/misc-py-storage/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2024/quals/misc-py-storage/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
