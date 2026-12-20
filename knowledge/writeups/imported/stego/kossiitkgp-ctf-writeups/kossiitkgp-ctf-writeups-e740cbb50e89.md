# Finders Keepers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87EB52697A033A72`
> Repository: kossiitkgp/ctf-writeups
> Original path: BITSCTF/for/finders_keepers/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/for/finders_keepers/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** BITSCTF
**Difficulty:** 

## Description

Public bitsctf write-up for Finders Keepers.

## Concept

Public bitsctf write-up for Finders Keepers.

## Objective

Reproduce the documented solution for Finders Keepers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

binwalk, steghide, foremost

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
binwalk -ave weird.png
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
❯ steghide extract -sf image.jpg
Enter passphrase: snooooooppppppp
wrote extracted data to "flag.txt".
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
foremost weird.png
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `BITSCTF/for/finders_keepers/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/for/finders_keepers/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
