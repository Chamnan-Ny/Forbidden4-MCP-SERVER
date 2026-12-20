# DDexec / EverythingExec

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D08ADC74F5CE6F4`
> Repository: shishirsub10/hacktricks
> Original path: linux-hardening/bypass-bash-restrictions/bypass-fs-protections-read-only-no-exec-distroless/ddexec.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/bypass-bash-restrictions/bypass-fs-protections-read-only-no-exec-distroless/ddexec.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

In Linux in order to run a program it must exist as a file, it must be accessible in some way through the file system hierarchy (this is just how execve() works). This file may reside on disk or in ram (tmpfs, memfd) but you need a filepath. This has made very easy to control what is run on a Linux system, it makes easy to detect threats and attacker's tools or to prevent them from trying to execute anything of theirs at all (_e. g._ not allowing unprivileged users to place executable files anywhere). But this technique is here to change all of this. If you can not start the process you want... then you hijack one already existing. This technique allows you to bypass common protection techni

## Concept

In Linux in order to run a program it must exist as a file, it must be accessible in some way through the file system hierarchy (this is just how execve() works). This file may reside on disk or in ram (tmpfs, memfd) but you need a filepath. This has made very easy to control what is run on a Linux system, it makes easy to detect threats and attacker's tools or to prevent them from trying to execute anything of theirs at all (_e. g._ not allowing unprivileged users to place executable files anywhere). But this technique is here to change all of this. If you can not start the process you want... then you hijack one already existing. This technique allows you to bypass common protection techni

## Objective

Reproduce the documented solution for DDexec / EverythingExec and recover the flag.

## Prerequisites

- The final script depends on the following tools to work, they need to be accessible in the system you are attacking (by default you will find all of them everywhere):

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Dependencies
- EverythingExec
- EverythingExec (command 2)
- EverythingExec (command 3)

## Tools

gdb, file

## Phases

### analysis: Dependencies

The final script depends on the following tools to work, they need to be accessible in the system you are attacking (by default you will find all of them everywhere):

Documented artifact:
dd
bash | zsh | ash (busybox)
head
tail
cut
grep
od
readlink
wc
tr
base64

### analysis: EverythingExec

There are several alternatives to dd, one of which, tail, is currently the default program used to lseek() through the mem file (which was the sole purpose for using dd). Said alternatives are: Setting the variable SEEKER you may change the seeker used, _e. g._: If you find another valid seeker not implemented in the script you may still use it setting the SEEKER_ARGS variable: Block this, EDRs.

```bash
tail
hexdump
cmp
xxd
```

### analysis: EverythingExec (command 2)

There are several alternatives to dd, one of which, tail, is currently the default program used to lseek() through the mem file (which was the sole purpose for using dd). Said alternatives are: Setting the variable SEEKER you may change the seeker used, _e. g._: If you find another valid seeker not implemented in the script you may still use it setting the SEEKER_ARGS variable: Block this, EDRs.

```bash
SEEKER=cmp bash ddexec.sh ls -l <<< $(base64 -w0 /bin/ls)
```

### analysis: EverythingExec (command 3)

There are several alternatives to dd, one of which, tail, is currently the default program used to lseek() through the mem file (which was the sole purpose for using dd). Said alternatives are: Setting the variable SEEKER you may change the seeker used, _e. g._: If you find another valid seeker not implemented in the script you may still use it setting the SEEKER_ARGS variable: Block this, EDRs.

```bash
SEEKER=xxd SEEKER_ARGS='-s $offset' zsh ddexec.sh ls -l <<< $(base64 -w0 /bin/ls)
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `linux-hardening/bypass-bash-restrictions/bypass-fs-protections-read-only-no-exec-distroless/ddexec.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/linux-hardening/bypass-bash-restrictions/bypass-fs-protections-read-only-no-exec-distroless/ddexec.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
