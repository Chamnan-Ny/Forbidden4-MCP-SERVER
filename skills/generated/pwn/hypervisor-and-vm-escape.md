---
id: hypervisor-and-vm-escape
name: Hypervisor and VM escape
description: QEMU device emulation, virtio, MMIO/PIO, heap overflow/UAF, and escape to the host.
category: pwn
triggers: [qemu, vm escape, virtio, mmio, hypervisor, escape]
tools: [GDB, IDA]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-hypervisor-and-vm-escape
source_type: technique
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [QEMU]
---
# Hypervisor and VM escape

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-hypervisor-and-vm-escape.json` (`TECH-B4FDD191DE524F55`)
**Source validation:** `imported`

## When to use

- QEMU
- VM escape
- virtio
- MMIO

## Steps

### 1. Enumerate devices

List PCI/MMIO/PIO devices and the exposed BARs; identify custom or legacy devices.

```bash
lspci -vv
cat /proc/iomem
```

**Expected:** A target device and interface.

### 2. Reverse the handler

Locate MMIO/PIO callbacks in QEMU source/binary and audit length/index checks.

**Expected:** A controllable memory corruption.

### 3. Build the primitive

Spray QEMU heap objects, turn OOB/UAF into read/write, and leak host pointers.

**Expected:** Host memory read/write.

### 4. Escape

Overwrite a function pointer or QEMU state to execute on the host; verify within the sandbox.

**Expected:** Host code execution/flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
