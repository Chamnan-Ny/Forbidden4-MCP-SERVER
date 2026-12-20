# Exploiting Tools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73A22B2392115770`
> Repository: shishirsub10/hacktricks
> Original path: exploiting/tools/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/exploiting/tools/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

While debugging GDB will have slightly different addresses than the used by the binary when executed. You can make GDB have the same addresses by doing: unset env LINES unset env COLUMNS set env _= _Put the absolute path to the binary_ Exploit the binary using the same absolute route PWD and OLDPWD must be the same when using GDB and when exploiting the binary

## Concept

While debugging GDB will have slightly different addresses than the used by the binary when executed. You can make GDB have the same addresses by doing: unset env LINES unset env COLUMNS set env _= _Put the absolute path to the binary_ Exploit the binary using the same absolute route PWD and OLDPWD must be the same when using GDB and when exploiting the binary

## Objective

Reproduce the documented solution for Exploiting Tools and recover the flag.

## Prerequisites

- Install: apt-get install gdb

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Backtrace to find functions called
- Debugging in remote linux

## Tools

gdb, checksec, objdump, strings, file, ghidra, strace

## Phases

### analysis: Backtrace to find functions called

When you have a statically linked binary all the functions will belong to the binary (and no to external libraries). In this case it will be difficult to identify the flow that the binary follows to for example ask for user input.\ You can easily identify this flow by running the binary with gdb until you are asked for input. Then, stop it with CTRL+C and use the bt (backtrace) command to see the functions called:

Documented artifact:
gef➤  bt
#0  0x00000000004498ae in ?? ()
#1  0x0000000000400b90 in ?? ()
#2  0x0000000000400c1d in ?? ()
#3  0x00000000004011a9 in ?? ()
#4  0x0000000000400a5a in ?? ()

### analysis: Debugging in remote linux

Inside the IDA folder you can find binaries that can be used to debug a binary inside a linux. To do so move the binary _linux\_server_ or _linux\_server64_ inside the linux server and run it nside the folder that contains the binary: Then, configure the debugger: Debugger (linux remote) --> Proccess options...: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download H

```bash
./linux_server64 -Ppass
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `exploiting/tools/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/exploiting/tools/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
