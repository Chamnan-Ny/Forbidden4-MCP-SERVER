# Baby DFIR

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF22737AD7FF28E1`
> Repository: kossiitkgp/ctf-writeups
> Original path: BITSCTF/dfir/babydfir/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/dfir/babydfir/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** BITSCTF
**Difficulty:** 

## Description

Public bitsctf write-up for Baby DFIR.

## Concept

Reproduce the documented solution for Baby DFIR and recover the flag.

## Objective

Reproduce the documented solution for Baby DFIR and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
tar -xf ad1tools-1.0.tar.gz
cd ad1tools-1/
./configure
cd AD1-tools/
sudo make
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
❯ ad1extract -i abc.ad1 --output-dir ./extract/ --metadata --verbose
Extracting files
Finished extracting⏎

❯ ll ./extract/
total 8.0K
-rw-r--r-- 1 subzcuber subzcuber 282 Feb  6 22:20 desktop.ini
-rw-r--r-- 1 subzcuber subzcuber  47 Feb  6 22:51 flag.txt

❯ cat ./extract/flag.txt
<REDACTED_FLAG>
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `BITSCTF/dfir/babydfir/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/BITSCTF/dfir/babydfir/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
