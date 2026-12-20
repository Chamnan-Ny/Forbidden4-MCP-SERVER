# Pwnium CTF 2014: So basic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C1EAA6AC3E76AF2`
> Repository: ctfs/write-ups-2014
> Original path: pwnium-ctf-2014/so-basic/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pwnium-ctf-2014/so-basic/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Pwnium CTF 2014
**Difficulty:** 

## Description

We are given several (39) files with a md5sum as fiename and two characters, a hex byte, as the content of each file. If we concat all files and decode it from hex to ascii, we get something that is not quite right: We see an upper case P as well as an opening and closing curly brace {/}, so this might be our flag, just not in the right order. Though we could theroetically bruteforce the flag, we might have to submit each created flag, so that is not a proper solution. However, we still have the md5sums as filenames. If we decrypt one or two of these md5sums, e.g. with an online md5 cracker, we quickly see that these are the numbers in the range 0-39. So lets concat the hex bytes in the give

## Concept

We are given several (39) files with a md5sum as fiename and two characters, a hex byte, as the content of each file. If we concat all files and decode it from hex to ascii, we get something that is not quite right: We see an upper case P as well as an opening and closing curly brace {/}, so this might be our flag, just not in the right order. Though we could theroetically bruteforce the flag, we might have to submit each created flag, so that is not a proper solution. However, we still have the md5sums as filenames. If we decrypt one or two of these md5sums, e.g. with an online md5 cracker, we quickly see that these are the numbers in the range 0-39. So lets concat the hex bytes in the give

## Objective

Reproduce the documented solution for Pwnium CTF 2014: So basic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file

## Phases

### analysis: Write-up

We are given several (39) files with a md5sum as fiename and two characters, a hex byte, as the content of each file. If we concat all files and decode it from hex to ascii, we get something that is not quite right: We see an upper case P as well as an opening and closing curly brace {/}, so this might be our flag, just not in the right order. Though we could theroetically bruteforce the flag, we might have to submit each created flag, so that is not a proper solution. However, we still have the

```bash
cat * | sed 's/\\x//g' | xxd -r -p
c{352dc0cf9c7efdf560dbb5ued17we7n2Pe}emi
```

**Expected:** We see an upper case P as well as an opening and closing curly brace {/}, so this might be our flag, just not in the right order.

### analysis: Write-up (command 2)

We are given several (39) files with a md5sum as fiename and two characters, a hex byte, as the content of each file. If we concat all files and decode it from hex to ascii, we get something that is not quite right: We see an upper case P as well as an opening and closing curly brace {/}, so this might be our flag, just not in the right order. Though we could theroetically bruteforce the flag, we might have to submit each created flag, so that is not a proper solution. However, we still have the

```bash
for i in {0..39}; do cat `echo -n $i | md5` | gsed 's/\\x//g' | xxd -r -p; done
<REDACTED_FLAG>
```

**Expected:** We see an upper case P as well as an opening and closing curly brace {/}, so this might be our flag, just not in the right order.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `pwnium-ctf-2014/so-basic/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pwnium-ctf-2014/so-basic/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
