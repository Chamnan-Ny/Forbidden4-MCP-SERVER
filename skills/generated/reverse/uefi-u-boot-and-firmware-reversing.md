---
id: uefi-u-boot-and-firmware-reversing
name: UEFI, U-Boot, and firmware reversing
description: SPI/firmware extraction, UEFITool, DXE/SMM modules, U-Boot shell, secure boot, and Unicorn emulation.
category: reverse
triggers: [uefi, u-boot, firmware, secure boot, reversing]
tools: [binwalk]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-uefi-u-boot-and-firmware-reversing
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [UEFITool, Unicorn, QEMU]
---
# UEFI, U-Boot, and firmware reversing

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-uefi-u-boot-and-firmware-reversing.json` (`TECH-1DF9A580AB995406`)
**Source validation:** `imported`

## When to use

- UEFI
- U-Boot
- firmware
- secure boot

## Steps

### 1. Extract the image

Dump SPI/flash or firmware update; identify volumes, FFS files, and the bootloader.

```bash
binwalk -e firmware.bin
uefitool firmware.bin
```

**Expected:** A module tree.

### 2. Reverse boot stages

Analyze SEC/PEI/DXE/BDS or U-Boot board init, environment, and boot commands.

**Expected:** The boot flow and trust boundaries.

### 3. Check secure boot

Inspect PK/KEK/db/dbx or U-Boot verified boot and signature checks.

**Expected:** The verification path.

### 4. Emulate/extract

Use Unicorn/QEMU to run custom decrypt/verify routines and recover keys/images.

**Expected:** Decrypted firmware/flag.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
