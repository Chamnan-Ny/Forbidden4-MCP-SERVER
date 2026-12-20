# 9447 CTF 2014: johnlions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA550A5A01FE93C4`
> Repository: ctfs/write-ups-2014
> Original path: 9447-ctf-2014/johnlions/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/9447-ctf-2014/johnlions/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 9447 CTF 2014
**Difficulty:** 

## Description

Write-up by hypnosec Write-up + exploit by Ricky Zhou

## Concept

Write-up by hypnosec Write-up + exploit by Ricky Zhou

## Objective

Reproduce the documented solution for 9447 CTF 2014: johnlions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
telnet johnlions.9447.plumbing
Trying {target_ip}...
Connected to johnlions.9447.plumbing.
Escape character is '^]'.
login: ctf
ls -lsa
total 134
   1 drwxrwxr-x 9 root      272 Sep 22 06:38 .
   1 drwxrwxr-x 9 root      272 Sep 22 06:38 ..
   5 drwxrwxr-x 2 bin      2512 Sep 22 06:38 bin
  18 -rwxr-xr-x 1 bin      8986 Jun  8  1979 boot
   1 drwxrwxr-x 2 bin       208 Sep 22 05:56 dev
   1 drwxrwxr-x 2 bin       336 Sep 22 06:24 etc
   1 -r-------- 1 root       28 Sep 22 06:25 flag
   1 drwxrwxr-x 2 bin       320 Sep 22 05:33 lib
   1 drwxrwxr-x 2 root       96 Sep 22 05:46 mdec
   1 drwxrwxrwx 2 root      112 Sep 22 06:36 tmpc
 102 -rwxr-xr-x 1 root    51982 Jun  8  1979 uniax
   1 drwxrwxr-x12 root      208 Sep 22 05:58 ustr
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `9447-ctf-2014/johnlions/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/9447-ctf-2014/johnlions/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
