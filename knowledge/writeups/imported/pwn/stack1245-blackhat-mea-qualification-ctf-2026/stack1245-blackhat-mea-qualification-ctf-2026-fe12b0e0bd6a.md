# Bug Where

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD56497636F49E83`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: pwn/Bug Where/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/Bug%20Where/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This kernel-exploitation challenge turns an io_uring provided-buffer lifetime bug into controlled kernel-heap reuse.

## Concept

The vulnerable path and execution environment were checked against the supplied kernel configuration and patches. The established exploit source and retry harness are preserved as analysis material.

## Objective

Reproduce the documented solution for Bug Where and recover the flag.

## Prerequisites

- The vulnerable path and execution environment were checked against the supplied kernel configuration and patches. The established exploit source and retry harness are preserved as analysis material.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file, git

## Phases

### analysis: Core Analysis

A stale iovec reference after releasing a provided-buffer bundle creates a double-free condition. Reclaiming the object as a pipe_buffer and replacing its operations table reaches the kernel privilege-escalation path.

**Expected:** Kernel: Linux 7.2-rc3
Subsystem: io_uring provided-buffer bundles
Fault: dangling iovec -> double free
Reclaim: pipe_buffer
Hardening: CONFIG_KMALLOC_PARTITION_RANDOM
KASLR side channel: QEMU PREFETCH

### exploitation: Solution and Reproduction

../solve.py uses the built guest exploit and the TCP endpoint from ../instance.json, retrying a bounded number of times for the required heap-partition collision.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- The vulnerability and practical reclaim success rate are separate concerns.
- Under randomized partitions, fresh-VM retries are part of the reproducibility contract.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `pwn/Bug Where/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/pwn/Bug%20Where/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
