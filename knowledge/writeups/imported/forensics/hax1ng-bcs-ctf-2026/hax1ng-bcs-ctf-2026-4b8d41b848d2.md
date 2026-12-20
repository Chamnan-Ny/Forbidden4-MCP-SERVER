# Windows Workstation Disk Investigation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DE7F765AD2E09A6`
> Repository: hax1ng/bcs-ctf-2026
> Original path: forensics/windows-disk-investigation/README.md
> Source: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/forensics/windows-disk-investigation/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

All four parts share the same flavor text: An automated alert flagged a leaked financial schema from a corporate accounting workstation. The primary target directory, containing upcoming projects sensitive information that were compromised. To prove corporate espionage, your assignment to extract information from the artifact and solve all forensic challenges from 1 to 10. Each part then asks one specific question (hostname, tampered SID, vol5 start sector, USB serial for user arif).

## Concept

Reproduce the documented solution for Windows Workstation Disk Investigation and recover the flag.

## Objective

Reproduce the documented solution for Windows Workstation Disk Investigation and recover the flag.

## Prerequisites

- The organizers provide a single ~7.5 GB archive, BCSCTF.7z (8,075,133,066 bytes). It is not committed to this repo because of its size — treat it as provided by the organizers. Inside is a six-segment EWF disk image: bcsctf.E01 through bcsctf.E06. Those six files are *pieces of one image*, not six separate drives. The archive password is the image's own SHA1 — a cute touch, and the intended challe

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- The Artifact & Setup
- Mount the EWF image once
- Carve out the registry hives (read-only)
- Q1 — Workstation hostname

## Tools

file, sleuthkit

## Phases

### analysis: The Artifact & Setup

The organizers provide a single ~7.5 GB archive, BCSCTF.7z (8,075,133,066 bytes). It is not committed to this repo because of its size — treat it as provided by the organizers. Inside is a six-segment EWF disk image: bcsctf.E01 through bcsctf.E06. Those six files are *pieces of one image*, not six separate drives. The archive password is the image's own SHA1 — a cute touch, and the intended challenge password:

```bash
# password is the SHA1 of the image itself
7z x -p'd60891020dc7028ef0d4c536b7c28cea227f761f' BCSCTF.7z
```

### analysis: Mount the EWF image once

ewfmount exposes the whole .E0x set as a single raw disk (ewf1). Then mmls (from The Sleuth Kit) prints the partition layout so we know where the Windows filesystem lives. The main Windows NTFS partition is entry 003, starting at sector 104448. Every icat/fls command below uses -o 104448 to tell The Sleuth Kit "the filesystem starts at this sector offset."

```bash
mkdir ewf
ewfmount bcsctf.E01 ewf
mmls ewf/ewf1
```

**Expected:** DOS Partition Table
Offset Sector: 0
Units are in 512-byte sectors

      Slot      Start        End          Length       Description
000:  Meta      0000000000   0000000000   0000000001   Primary Table (#0)
001:  -------   0000000000   0000002047   0000002048   Unallocated
002:  000:000   0000002048   0000104447   0000102400   NTFS / exFAT (0x07)
003:  000:001   0000104448   0028438527   0028334080   NTFS / exFAT (0x07)
004:  000:002   0028438528   0029360065   0000921538   Unknown Type (0x27)
005:  -------   0029360066   0029360127   0000000062   Unallocated

### analysis: Carve out the registry hives (read-only)

icat copies a file out of the image by its inode number without modifying the evidence. We pull the system-wide hives and, later, a user hive and the device-install log: Inode numbers were found by browsing the partition with fls, e.g. fls -o 104448 -p "$IMG" . With the image mounted and the hives extracted, each question is a quick registry/layout lookup.

```bash
IMG=ewf/ewf1
icat -o 104448 "$IMG" 66743 > SYSTEM            # Windows/System32/config/SYSTEM
icat -o 104448 "$IMG" 66746 > SOFTWARE          # Windows/System32/config/SOFTWARE
icat -o 104448 "$IMG" 34768 > SAM               # Windows/System32/config/SAM
icat -o 104448 "$IMG" 80196 > arif-NTUSER.DAT   # Users/arif/NTUSER.DAT
icat -o 104448 "$IMG" 68527 > setupapi.dev.log  # Windows/INF/setupapi.dev.log
```

### analysis: Q1 — Workstation hostname

Concept. Windows stores its computer name in the SYSTEM hive, but under a *control set* (ControlSet001, ControlSet002, …). The \Select\Current value tells you which control set is the active one, so you read ComputerName from that set rather than guessing. Flag:

```bash
hivexget SYSTEM '\Select' Current
# 1   -> active control set is ControlSet001

hivexget SYSTEM '\ControlSet001\Control\ComputerName\ComputerName' ComputerName
# DESKTOP-N106FR1
```

### analysis: Q2 — Tampered account SID

Concept. A Windows account is identified by a SID like S-1-5-21--. When an account is deleted and a same-named one recreated, Windows mints a *new* RID and gives the new profile a disambiguated folder (C:\Users\.). The leftover profile in the SOFTWARE hive's ProfileList, with no matching entry in the current SAM, is the "tampered" (replaced) original. Two forensic profiles survive in ProfileList: The disambiguated path (forensic.DESKTOP-N106FR1) belongs to the newer account, RID 1003. Confirm wh

```bash
hivexget SOFTWARE '\Microsoft\Windows NT\CurrentVersion\ProfileList\S-1-5-21-1883243207-2011820343-4193110713-1001' ProfileImagePath
# C:\Users\forensic

hivexget SOFTWARE '\Microsoft\Windows NT\CurrentVersion\ProfileList\S-1-5-21-1883243207-2011820343-4193110713-1003' ProfileImagePath
# C:\Users\forensic.DESKTOP-N106FR1
```

**Expected:** S-1-5-21-1883243207-2011820343-4193110713-1001

### analysis: Q2 — Tampered account SID (command 2)

Concept. A Windows account is identified by a SID like S-1-5-21--. When an account is deleted and a same-named one recreated, Windows mints a *new* RID and gives the new profile a disambiguated folder (C:\Users\.). The leftover profile in the SOFTWARE hive's ProfileList, with no matching entry in the current SAM, is the "tampered" (replaced) original. Two forensic profiles survive in ProfileList: The disambiguated path (forensic.DESKTOP-N106FR1) belongs to the newer account, RID 1003. Confirm wh

```bash
hivexget SAM '\SAM\Domains\Account\Users\Names\forensic'
# "@"=hex(1003):
```

**Expected:** S-1-5-21-1883243207-2011820343-4193110713-1001

### analysis: Q4 — Starting sector of vol5

Concept. The question asks for a sector number, not a byte offset — and, crucially, mmls counts unallocated gaps as volume entries too. So vol5 is the sixth row in the layout (it is zero-indexed: slot 005), the tiny unallocated sliver at the very end of the disk. Re-reading the mmls output from the setup section: vol5 is slot 005; its Start column is 0029360066. Drop the padding zeroes: 29,360,066. Trap to avoid: don't pick 28438528 (the start of slot 004, the recovery partition). Because unallo

**Expected:** 005:  -------   0029360066   0029360127   0000000062   Unallocated

### analysis: Q5 — USB device serial (user `arif`)

Concept. This is a two-hop correlation. The image contains *more than one* USB storage device, so grabbing the first serial you see is a guess. Instead: 1. Each user's NTUSER.DAT records the removable volumes that user opened, under ...\Explorer\MountPoints2. 2. The machine-wide SYSTEM hive (MountedDevices + USBSTOR enum) maps that volume GUID to the physical device and its serial. 3. The device-install log (setupapi.dev.log) gives an independent confirmation of the serial. Reading the hives wit

**Expected:** SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2
  {78fe7374-b3c7-11f1-9e1e-000c29e042f1}
...
_??_USBSTOR#Disk&Ven_VendorC&Prod_ProductCode&Rev_3.00#FC3256A53...
...
SYSTEM\ControlSet001\Enum\USBSTOR\Disk&Ven_VendorC&Prod_ProductCode&Rev_3.00
  -> FC3256A533501&0
...
USB\VID_346D&PID_5678\FC3256A533501

## Lessons Learned

- Mount once, reuse everywhere. A segmented EWF image (.E01–.E0n) is one disk. ewfmount + mmls + icat -o is the reusable base for an entire multi-part disk investigation.
- Registry is the forensic goldmine. hivexget/regipy on offline hives answer most "what machine / what user / what device" questions: hostname from SYSTEM\\Control\ComputerName, account history from SOFTWARE\...\ProfileList cross-checked against SAM, and USB history from MountPoints2 → MountedDevices
- mmls counts gaps. Unallocated regions are numbered volume entries, so vol5 may not be the fifth *partition* — watch the zero-indexed slot numbers.
- Correlate per-user before you commit. With multiple USB devices present, user-scoped MountPoints2 plus setupapi.dev.log turns a guess into a provable attribution — and remember the &0 LUN suffix isn't part of the serial.

## Source

- Repository: `hax1ng/bcs-ctf-2026`
- Path: `forensics/windows-disk-investigation/README.md`
- Commit: `0fa033bed8311d2d33e6f1ba4046f641ceefeefe`
- URL: https://github.com/hax1ng/bcs-ctf-2026/blob/0fa033bed8311d2d33e6f1ba4046f641ceefeefe/forensics/windows-disk-investigation/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
