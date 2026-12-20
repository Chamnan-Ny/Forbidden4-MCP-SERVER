# CTF Pwn - Kernel Protection Bypass - Exploit Delivery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8C2FB0A4D92D560`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/kernel-bypass.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/kernel-bypass.md#cet-shadow-stack-shstk-and-ibt-signal-frame-bypass-wolv-ierae-2024
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Shared directory via virtio-9p — transfer exploits between host and QEMU without rebuilding initramfs: Extract and modify initramfs: Key modifications to /init for debugging: Comment out exec su -l ctf (or similar) to keep root privileges Comment out echo 1 > /proc/sys/kernel/kptr_restrict to see /proc/kallsyms Comment out echo 1 > /proc/sys/kernel/dmesg_restrict to see dmesg Comment out chmod 400 /proc/kallsyms to read symbol addresses

## Concept

Shared directory via virtio-9p — transfer exploits between host and QEMU without rebuilding initramfs: Extract and modify initramfs: Key modifications to /init for debugging: Comment out exec su -l ctf (or similar) to keep root privileges Comment out echo 1 > /proc/sys/kernel/kptr_restrict to see /proc/kallsyms Comment out echo 1 > /proc/sys/kernel/dmesg_restrict to see dmesg Comment out chmod 400 /proc/kallsyms to read symbol addresses

## Objective

Apply the documented CET Shadow Stack (SHSTK) and IBT — Signal-Frame Bypass (Wolv / IERAE 2024) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (used at Pwn2Own / CTF kernel challenges with CET enabled):
- CET Shadow Stack (SHSTK) and IBT — Signal-Frame Bypass (Wolv / IERAE 2024)
- Load vulnerable kernel module symbols in GDB for source-level debugging:
- GDB Kernel Module Debugging
- Shared directory via virtio-9p — transfer exploits between host and QEMU without rebuilding initramfs: Extract and modify initramfs: Key modifications to /init for debugging: Comme
- Initramfs and virtio-9p Workflow
- require CONFIG_KALLSYMS_ALL=y.
- Finding Symbol Offsets Without CONFIG KALLSYMS ALL
- Kernel exploits are typically large static binaries. Minimize size for remote delivery:
- Exploit Delivery

## Tools

python, pwntools, gdb, file

## Phases

### analysis: Recognize Exploit Delivery

Kernel exploits are typically large static binaries. Minimize size for remote delivery:

### exploitation: Exploit Delivery

Apply the documented exploit delivery technique with challenge-specific parameters and inspect the result.

```bash
# 1. Compile with musl-libc (much smaller than glibc)
musl-gcc -static -O2 -o exploit exploit.c

# 2. Strip symbols
strip exploit

# 3. Compress and encode for transfer
gzip exploit && base64 exploit.gz > exploit.b64

# 4. On target: decode and decompress
base64 -d exploit.b64 | gunzip > /tmp/exploit && chmod +x /tmp/exploit

# Optional: UPX compression (further reduces size)
upx --best exploit
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/kernel-bypass.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/kernel-bypass.md#cet-shadow-stack-shstk-and-ibt-signal-frame-bypass-wolv-ierae-2024
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/kernel-bypass.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/kernel-bypass.md#gdb-kernel-module-debugging
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/kernel-bypass.md#initramfs-and-virtio-9p-workflow
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/kernel-bypass.md#finding-symbol-offsets-without-config-kallsyms-all
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/kernel-bypass.md#exploit-delivery

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
