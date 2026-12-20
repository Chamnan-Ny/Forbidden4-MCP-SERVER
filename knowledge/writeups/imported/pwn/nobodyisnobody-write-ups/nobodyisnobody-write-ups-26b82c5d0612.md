# bloat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A78884C2A06B4F0E`
> Repository: nobodyisnobody/write-ups
> Original path: UTCTF.2022/pwn/bloat/README.md
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/UTCTF.2022/pwn/bloat/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** UTCTF.2022
**Difficulty:** 

## Description

Bloat was a kernel exploitation challenge from UTCTF 2022. It was a very basic kernel challenge, and make a good introduction to kernel vulnerability exploitation.. As often with kernel challenges, we were given a kernel image "bzImage", an initramfs image containing the root filesystem named "rootfs.cpio.gz" and script to launch the challenge via qemu. first we extracted the filesystem like this: We use sudo in our commands, because some files are going to be created as root user in the original filesystem. we inspect the filesystem, and found a custom module named "bloat.ko" that will be that module that we have to exploit. if you want to make any modifications to the filesystem, like adding tools, changing user to root, or anything you will need to work.. you will have to re-create the rootfs.cpio.gz archive like this: The bzImage can be extracted to a vmlinux (uncompressed version),

## Concept

Bloat was a kernel exploitation challenge from UTCTF 2022. It was a very basic kernel challenge, and make a good introduction to kernel vulnerability exploitation.. As often with kernel challenges, we were given a kernel image "bzImage", an initramfs image containing the root filesystem named "rootfs.cpio.gz" and script to launch the challenge via qemu. first we extracted the filesystem like this: We use sudo in our commands, because some files are going to be created as root user in the original filesystem. we inspect the filesystem, and found a custom module named "bloat.ko" that will be that module that we have to exploit. if you want to make any modifications to the filesystem, like adding tools, changing user to root, or anything you will need to work.. you will have to re-create the rootfs.cpio.gz archive like this: The bzImage can be extracted to a vmlinux (uncompressed version),

## Objective

Reproduce the documented solution for bloat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

gdb, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
mkdir rootfs
cd rootfs
zcat ../rootfs.cpio.gz | sudo cpio -idv
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
cd rootfs
sudo find . | sudo cpio --create --format=newc | gzip -9c > ../rootfs.cpio.gz
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
vmlinux-to-elf vmlinux vmlinux.elf
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
#!/bin/sh
qemu-system-x86_64 \
    -m 128M \
    -cpu kvm64 \
    -kernel bzImage \
    -initrd rootfs.cpio.gz \
    -hdb flag.txt \
    -snapshot \
    -nographic \
    -monitor /dev/null \
    -no-reboot \
    -append "rootwait root=/dev/vda console=ttyS0 kpti=1 panic=1 nokaslr quiet" \
    -s -S
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
gdb -ex 'set architecture i386:x86_64' -ex 'target remote localhost:1234' -ex 'add-symbol-file bloat.ko 0xffffffffc0000000' -ex 'b load_bloat_binary' -ex 'c' ./vmlinux.elf
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** the kernel executes `call_modprobe` which creates a user-space process with root privileges. `modprobe_path` is a global variable (`char [256]`) pointing to `/sbin/modprobe` by default (and can be set to an arbitrary path via `sysctl kernel.modprobe`).

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `UTCTF.2022/pwn/bloat/README.md`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/UTCTF.2022/pwn/bloat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
