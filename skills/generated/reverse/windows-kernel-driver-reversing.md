---
id: windows-kernel-driver-reversing
name: Windows kernel driver reversing
description: DriverEntry, IOCTL dispatch, IRP handling, pool tags, and WinDbg kernel debugging.
category: reverse
triggers: [windows driver, ioctl, irp, windbg, windows, kernel, driver, reversing]
tools: [IDA]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-windows-kernel-driver-reversing
source_type: technique
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [WinDbg, Ghidra]
---
# Windows kernel driver reversing

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-windows-kernel-driver-reversing.json` (`TECH-79F1654D979CC6A3`)
**Source validation:** `imported`

## When to use

- Windows driver
- IOCTL
- IRP
- WinDbg

## Steps

### 1. Enumerate the driver

Identify the device name, symbolic link, IOCTL codes, and dispatch routines.

```bash
!drvobj \Driver\Name 2
!devobj
```

**Expected:** The driver/device interface.

### 2. Reverse IOCTL handlers

Map each IOCTL to input/output buffers, sizes, and lifetime assumptions.

**Expected:** Controllable kernel operations.

### 3. Debug dynamically

Set breakpoints in WinDbg, inspect pool allocations and IRP stack locations.

```bash
ba e1 <addr>
```

**Expected:** Runtime behavior.

### 4. Find the bug

Look for unchecked sizes, user-pointer dereferences, and UAF/double-free.

**Expected:** An exploitable primitive.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
