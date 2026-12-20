# hxp silicon foundaries hack4 from hXP 2024

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A7A051FA75EC7C6`
> Repository: justcatthefish/ctf-writeups
> Original path: hxp2024/hxp_silicon_foundaries_hack4/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/hxp2024/hxp_silicon_foundaries_hack4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Hxp 2024
**Difficulty:** 

## Description

There are at least two bugs here: 1. The scratch memory space initialization in QEMU sets it so that a scratch buffer located on the stack is set up as a backing memory for the scratch space: 2. The newly added instructions do not restore the access_enabled bit if they crash in the middle of execution. And we can trigger a crash by executing those instructions on an address that is unmapped. This segfaults our process, but access_enabled is not restored.

## Concept

There are at least two bugs here: 1. The scratch memory space initialization in QEMU sets it so that a scratch buffer located on the stack is set up as a backing memory for the scratch space: 2. The newly added instructions do not restore the access_enabled bit if they crash in the middle of execution. And we can trigger a crash by executing those instructions on an address that is unmapped. This segfaults our process, but access_enabled is not restored.

## Objective

Reproduce the documented solution for hxp silicon foundaries hack4 from hXP 2024 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bugs
- Exploit TL;DR

## Tools

netcat, checksec

## Phases

### analysis: Bugs

There are at least two bugs here: 1. The scratch memory space initialization in QEMU sets it so that a scratch buffer located on the stack is set up as a backing memory for the scratch space: 2. The newly added instructions do not restore the access_enabled bit if they crash in the middle of execution. And we can trigger a crash by executing those instructions on an address that is unmapped. This segfaults our process, but access_enabled is not restored.

```c
uint16_t scratch[AI1337_SCRATCH_SIZE];
...
memory_region_init_ram_ptr(env->scratch_region, NULL, "ai1337-scratch", AI1337_SCRATCH_SIZE, scratch);
```

### exploitation: Exploit TL;DR

Stage 1: Enable the "access enabled" scratch space bit Set scratch virtual address to busybox address Crash process => so busybox executes its code and our shellcode Stage 2: We are now uid=0 Use MSR to increase scratch space Read stack memory to leak some addresses Overwrite stack memory to pwn the QEMU return address and prepare ROP payload with system(our_command) call Trigger an exit of QEMU to execute arbitrary code and get out the flag Note: Busybox - pid 1 process that runs as root (uid 0

**Expected:** user@user:~/hxp/hxp_silicon_foundaries_hack4/unpacked/bin$ pwn checksec busybox
[*] '/home/user/hxp/hxp_silicon_foundaries_hack4/unpacked/bin/busybox'
    Arch:       amd64-64-little
    RELRO:      Partial RELRO
    Stack:      No canary found
    NX:         NX enabled
    PIE:        No PIE (0x400000)
    SHSTK:      Enabled
    IBT:        Enabled

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `hxp2024/hxp_silicon_foundaries_hack4/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/hxp2024/hxp_silicon_foundaries_hack4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
