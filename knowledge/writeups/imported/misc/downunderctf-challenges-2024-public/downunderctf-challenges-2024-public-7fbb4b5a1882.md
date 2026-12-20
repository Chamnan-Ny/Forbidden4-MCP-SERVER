# WRITEUP!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A6FB370369F609D`
> Repository: downunderctf/Challenges_2024_Public
> Original path: misc/mkductfiso/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/misc/mkductfiso/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2024 Public
**Difficulty:** 

## Description

Public challenges 2024 public write-up for WRITEUP!.

## Concept

Public challenges 2024 public write-up for WRITEUP!.

## Objective

Reproduce the documented solution for WRITEUP! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
xorriso -as mkisofs \
	-iso-level 3 \
	-full-iso9660-filenames \
	-volid "DUCTF_LINUX" \
	-appid "DUCTF LINUX" \
	-publisher "DUCTF Linux " \
	-preparer "prepared by joseph and pix" \
	-no-emul-boot \
	-boot-load-size 4 \
	-boot-info-table \
	-isohybrid-mbr fix/boot/syslinux/isohdpfx.bin \
	-eltorito-boot boot/syslinux/isolinux.bin \
	-eltorito-catalog boot/syslinux/boot.cat \
	-no-emul-boot \
	-output fixed.iso \
	fix
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
grep -Fqa 'accessibility=' /proc/cmdline
```

## Source

- Repository: `downunderctf/Challenges_2024_Public`
- Path: `misc/mkductfiso/solve/WRITEUP.md`
- Commit: `f2797a33d8f5851508f37e854afceedf85eee8a3`
- URL: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/misc/mkductfiso/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
