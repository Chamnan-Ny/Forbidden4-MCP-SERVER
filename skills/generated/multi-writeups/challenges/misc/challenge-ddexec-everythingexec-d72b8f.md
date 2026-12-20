---
id: challenge-ddexec-everythingexec-d72b8f
name: DDexec / EverythingExec
description: In Linux in order to run a program it must exist as a file, it must be accessible in some way through the file system hierarchy (this is just how execve() works). This file may reside on disk or in ram (tmpfs, memfd) but you need a filepath. This has made very easy to control what is run on a Linux system, it makes easy to detect threats and attacker's tools or to prevent them from trying to execute anything of theirs at all (_e. g._ not allowing unprivileged users to place executable files anywhere). But this technique is here to change all of this. If you can not start the process you want..
category: misc
triggers: [ddexec everythingexec, encoding, unknown, ddexec, everythingexec]
tools: [gdb, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-af8b09655a51
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DDexec / EverythingExec

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-af8b09655a51.json` (`TECH-4D08ADC74F5CE6F4`)
**Source validation:** `imported`

## When to use

- DDexec / EverythingExec
- encoding
- Unknown

## Steps

### 1. Dependencies

The final script depends on the following tools to work, they need to be accessible in the system you are attacking (by default you will find all of them everywhere): Documented artifact: dd bash | zsh | ash (busybox) head tail cut grep od readlink wc tr base64

### 2. EverythingExec

There are several alternatives to dd, one of which, tail, is currently the default program used to lseek() through the mem file (which was the sole purpose for using dd). Said alternatives are: Setting the variable SEEKER you may change the seeker used, _e. g._: If you find another valid seeker not implemented in the script you may still use it setting the SEEKER_ARGS variable: Block this, EDRs.

```bash
tail
hexdump
cmp
xxd
```

### 3. EverythingExec (command 2)

There are several alternatives to dd, one of which, tail, is currently the default program used to lseek() through the mem file (which was the sole purpose for using dd). Said alternatives are: Setting the variable SEEKER you may change the seeker used, _e. g._: If you find another valid seeker not implemented in the script you may still use it setting the SEEKER_ARGS variable: Block this, EDRs.

```bash
SEEKER=cmp bash ddexec.sh ls -l <<< $(base64 -w0 /bin/ls)
```

### 4. EverythingExec (command 3)

There are several alternatives to dd, one of which, tail, is currently the default program used to lseek() through the mem file (which was the sole purpose for using dd). Said alternatives are: Setting the variable SEEKER you may change the seeker used, _e. g._: If you find another valid seeker not implemented in the script you may still use it setting the SEEKER_ARGS variable: Block this, EDRs.

```bash
SEEKER=xxd SEEKER_ARGS='-s $offset' zsh ddexec.sh ls -l <<< $(base64 -w0 /bin/ls)
```

## Placeholders to review

`SEEKER`, `SEEKER_ARGS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
