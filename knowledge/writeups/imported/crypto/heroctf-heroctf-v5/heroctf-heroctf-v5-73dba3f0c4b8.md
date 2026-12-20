# Chm0d

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0E9CFD89858BC496`
> Repository: HeroCTF/HeroCTF_v5
> Original path: System/Chm0d/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/System/Chm0d/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Catch-22: a problematic situation for which the only solution is denied by a circumstance inherent in the problem. Credentials: user:password123 Format : <REDACTED_FLAG> Author : Alol

## Concept

Catch-22: a problematic situation for which the only solution is denied by a circumstance inherent in the problem. Credentials: user:password123 Format : <REDACTED_FLAG> Author : Alol

## Objective

Reproduce the documented solution for Chm0d and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

file, docker

## Phases

### analysis: Write up

This situation looks like it should be impossible to resolve, thankfully it isn't. We can't change the file permissions on /bin/chmod because it's owned by root so we'll have to change them on /flag.txt. The easy way: Another way: The harder way: The "why" way:

```bash
user@88265204b262:~$ ls -l /flag.txt /bin/chmod
---------- 1 root root 64448 Sep 24  2020 /bin/chmod
---------- 1 user user    40 May 10 19:36 /flag.txt
```

### analysis: Write up (command 2)

This situation looks like it should be impossible to resolve, thankfully it isn't. We can't change the file permissions on /bin/chmod because it's owned by root so we'll have to change them on /flag.txt. The easy way: Another way: The harder way: The "why" way:

```bash
perl -e "chmod 0755,'/flag.txt'"
```

### analysis: Write up (command 3)

This situation looks like it should be impossible to resolve, thankfully it isn't. We can't change the file permissions on /bin/chmod because it's owned by root so we'll have to change them on /flag.txt. The easy way: Another way: The harder way: The "why" way:

```bash
# get a copy of the "chmod" binary from a debian:11 docker image
# (version info found in /etc/os-release)
docker run --rm -it -v $PWD:/app debian:11 cp /bin/chmod /app

# upload it to the server and use it to change the perms
scp -P XXXX chmod user@AAA.BBB.CCC.DDD:
```

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `System/Chm0d/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/System/Chm0d/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
