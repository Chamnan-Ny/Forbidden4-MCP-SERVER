# Bug Where -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-040FFE0AAD38EB54`
> Repository: secopssite/BHMEA26
> Original path: pwn/bug-where.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/pwn/bug-where.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Unknown
**Difficulty:** insane

## Description

A Linux kernel challenge in the io_uring subsystem. "Use whatever you own" = you keep referencing a provided-buffer bundle after it's released → a dangling iovec → double-free. Reclaim the freed object as a pipe_buffer, replace its operations table, and reach the privilege-escalation path. KASLR is beaten with a QEMU prefetch side channel. Correction vs. our original live analysis: this is io_uring, not SCTP. Our in-event work pursued an SCTP-UAF hypothesis; the official/intended bug is the io_uring provided-buffer double-free below.

## Concept

A stale iovec reference after a provided-buffer bundle is freed creates the double-free. Reclaiming that slot as a pipe_buffer and swapping its ops pointer gives control of a kernel function pointer invoked on pipe operations → run the escalation path.

## Objective

Reproduce the documented solution for Bug Where -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y qemu-system-x86 build-essential gcc gdb

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Solution

## Tools

gdb

## Phases

### analysis: Analysis

A stale iovec reference after a provided-buffer bundle is freed creates the double-free. Reclaiming that slot as a pipe_buffer and swapping its ops pointer gives control of a kernel function pointer invoked on pipe operations → run the escalation path.

**Expected:** Subsystem   : io_uring provided-buffer bundles
Fault       : dangling iovec after releasing a provided-buffer bundle -> double free
Reclaim     : pipe_buffer  (replace its pipe_buf_operations table)
Hardening   : CONFIG_KMALLOC_PARTITION_RANDOM (randomized kmalloc partitions)
KASLR leak  : QEMU PREFETCH side channel

### exploitation: Solution

1. Set up io_uring with a provided-buffer bundle; release it but keep the dangling iovec reference → trigger the double free. 2. Spray pipe_buffer objects to reclaim the freed slot; overwrite the pipe_buf_operations table pointer with a controlled one. 3. Defeat KASLR via the QEMU PREFETCH timing side channel to locate kernel symbols despite CONFIG_KMALLOC_PARTITION_RANDOM. 4. On a pipe operation, the hijacked ops pointer runs the escalation path (commit_creds(prepare_kernel_cred(0))) → root → r

```bash
gcc -static -o exploit exploit.c    # into the initramfs, then in the VM:
./exploit && cat /flag*
```

## Source

- Repository: `secopssite/BHMEA26`
- Path: `pwn/bug-where.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/pwn/bug-where.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
