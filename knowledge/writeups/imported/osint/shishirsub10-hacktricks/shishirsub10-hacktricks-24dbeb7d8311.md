# Firmware Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C1F9EF192C41A1C`
> Repository: shishirsub10/hacktricks
> Original path: hardware-physical-access/firmware-analysis/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/hardware-physical-access/firmware-analysis/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `social_media_osint`
**Platform:** Unknown
**Difficulty:** 

## Description

Firmware is essential software that enables devices to operate correctly by managing and facilitating communication between the hardware components and the software that users interact with. It's stored in permanent memory, ensuring the device can access vital instructions from the moment it's powered on, leading to the operating system's launch. Examining and potentially modifying firmware is a critical step in identifying security vulnerabilities.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

Reproduce the documented solution for Firmware Analysis and recover the flag.

## Prerequisites

- Install: sudo apt-get install qemu qemu-user qemu-user-static qemu-system-arm qemu-system-mips qemu-system-x86 qemu-utils

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Runtime analysis involves interacting with a process or binary in its operating environment, using tools like gdb-multiarch, Frida, and Ghidra for setting breakpoints and identifyi

## Tools

gdb, checksec, strings, file, binwalk, ghidra, frida

## Phases

### analysis: Analyzing the firmware

Now that you have the firmware, you need to extract information about it to know how to treat it. Different tools you can use for that: If you don't find much with those tools check the entropy of the image with binwalk -E , if low entropy, then it's not likely to be encrypted. If high entropy, Its likely encrypted (or compressed in some way). Moreover, you can use these tools to extract files embedded inside the firmware: {% content-ref url="../../generic-methodologies-and-resources/basic-foren

```bash
file 
strings -n8 
strings -tx  #print offsets in hex
hexdump -C -n 512  > hexdump.out
hexdump -C  | head # might find signatures in header
fdisk -lu  #lists a drives partition and filesystems if multiple
```

### exfiltration: Manual Filesystem Extraction

Sometimes, binwalk will not have the magic byte of the filesystem in its signatures. In these cases, use binwalk to find the offset of the filesystem and carve the compressed filesystem from the binary and manually extract the filesystem according to its type using the steps below. Run the following dd command carving the Squashfs filesystem. Alternatively, the following command could also be run. $ dd if=DIR850L_REVB.bin bs=1 skip=$((0x1A0094)) of=dir.squashfs For squashfs (used in the example

```bash
binwalk DIR850L_REVB.bin

DECIMAL HEXADECIMAL DESCRIPTION
----------------------------------------------------------------------------- ---

0 0x0 DLOB firmware header, boot partition: """"dev=/dev/mtdblock/1""""
10380 0x288C LZMA compressed data, properties: 0x5D, dictionary size: 8388608 bytes, uncompressed size: 5213748 bytes
1704052 0x1A0074 PackImg section delimiter tag, little endian size: 32256 bytes; big endian size: 8257536 bytes
1704084 0x1A0094 Squashfs filesystem, little endian, version 4.0, compression:lzma, size: 8256900 bytes, 2688 inodes, blocksize: 131072 bytes, created: 2016-07-12 02:28:41
```

### exfiltration: Manual Filesystem Extraction (command 2)

Sometimes, binwalk will not have the magic byte of the filesystem in its signatures. In these cases, use binwalk to find the offset of the filesystem and carve the compressed filesystem from the binary and manually extract the filesystem according to its type using the steps below. Run the following dd command carving the Squashfs filesystem. Alternatively, the following command could also be run. $ dd if=DIR850L_REVB.bin bs=1 skip=$((0x1A0094)) of=dir.squashfs For squashfs (used in the example

Documented artifact:
$ dd if=DIR850L_REVB.bin bs=1 skip=1704084 of=dir.squashfs 

8257536+0 records in

8257536+0 records out

8257536 bytes (8.3 MB, 7.9 MiB) copied, 12.5777 s, 657 kB/s

### analysis: Initial Analysis Tools

A set of commands is provided for initial inspection of the binary file (referred to as ). These commands help in identifying file types, extracting strings, analyzing binary data, and understanding the partition and filesystem details: To assess the encryption status of the image, the entropy is checked with binwalk -E . Low entropy suggests a lack of encryption, while high entropy indicates possible encryption or compression. For extracting embedded files, tools and resources like the file-dat

```bash
file 
strings -n8 
strings -tx  #prints offsets in hexadecimal
hexdump -C -n 512  > hexdump.out
hexdump -C  | head #useful for finding signatures in the header
fdisk -lu  #lists partitions and filesystems, if there are multiple
```

### exfiltration: Extracting the Filesystem

Using binwalk -ev , one can usually extract the filesystem, often into a directory named after the filesystem type (e.g., squashfs, ubifs). However, when binwalk fails to recognize the filesystem type due to missing magic bytes, manual extraction is necessary. This involves using binwalk to locate the filesystem's offset, followed by the dd command to carve out the filesystem: Afterwards, depending on the filesystem type (e.g., squashfs, cpio, jffs2, ubifs), different commands are used to manual

```bash
binwalk DIR850L_REVB.bin

dd if=DIR850L_REVB.bin bs=1 skip=1704084 of=dir.squashfs
```

**Fallback:** when binwalk fails to recognize the filesystem type due to missing magic bytes, manual extraction is necessary.

### analysis: Example with MIPS Architecture

To emulate a MIPS architecture binary, one can use the command: And to install the necessary emulation tools: For MIPS (big-endian), qemu-mips is used, and for little-endian binaries, qemu-mipsel would be the choice.

```bash
file ./squashfs-root/bin/busybox
```

### analysis: Example with MIPS Architecture (command 2)

To emulate a MIPS architecture binary, one can use the command: And to install the necessary emulation tools: For MIPS (big-endian), qemu-mips is used, and for little-endian binaries, qemu-mipsel would be the choice.

```bash
sudo apt-get install qemu qemu-user qemu-user-static qemu-system-arm qemu-system-mips qemu-system-x86 qemu-utils
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `hardware-physical-access/firmware-analysis/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/hardware-physical-access/firmware-analysis/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
