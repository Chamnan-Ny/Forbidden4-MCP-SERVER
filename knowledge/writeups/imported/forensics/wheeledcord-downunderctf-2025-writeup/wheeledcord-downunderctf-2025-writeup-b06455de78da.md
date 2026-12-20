# for golf beginner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F429D149A13398C`
> Repository: WheeledCord/DownUnderCTF-2025-Writeup
> Original path: for_golf_beginner/WRITEUP.md
> Source: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/for_golf_beginner/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

for_golf_beginner ================= this challenge gives you a network disk over NBD (network block device) instead of making you download some huge disk image. pretty clever i guess.

## Concept

for_golf_beginner ================= this challenge gives you a network disk over NBD (network block device) instead of making you download some huge disk image. pretty clever i guess.

## Objective

Reproduce the documented solution for for golf beginner and recover the flag.

## Prerequisites

- Install: apt install nbd-client

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- solution
- solution (command 2)
- solution (command 3)

## Tools

file

## Phases

### exploitation: solution

first need to install nbd-client if you don't have it: connect to the NBD server: mount the filesystem: the flag is sitting there as a symlink called flag.jpg in the root directory. the actual flag file gets placed randomly in some deep directory structure, but the symlink makes it easy to find. opening the image shows the flag rendered as text in a jpeg. looking at the source, it generates a 3-level directory tree with dummy files everywhere, picks a random bottom directory for the real flag, b

```bash
apt install nbd-client
```

**Expected:** shows the flag rendered as text in a jpeg.

### exploitation: solution (command 2)

first need to install nbd-client if you don't have it: connect to the NBD server: mount the filesystem: the flag is sitting there as a symlink called flag.jpg in the root directory. the actual flag file gets placed randomly in some deep directory structure, but the symlink makes it easy to find. opening the image shows the flag rendered as text in a jpeg. looking at the source, it generates a 3-level directory tree with dummy files everywhere, picks a random bottom directory for the real flag, b

```bash
nbd-client -N root   /dev/nbd0
```

**Expected:** shows the flag rendered as text in a jpeg.

### exploitation: solution (command 3)

first need to install nbd-client if you don't have it: connect to the NBD server: mount the filesystem: the flag is sitting there as a symlink called flag.jpg in the root directory. the actual flag file gets placed randomly in some deep directory structure, but the symlink makes it easy to find. opening the image shows the flag rendered as text in a jpeg. looking at the source, it generates a 3-level directory tree with dummy files everywhere, picks a random bottom directory for the real flag, b

```bash
mkdir /tmp/ctf
mount /dev/nbd0 /tmp/ctf
```

**Expected:** shows the flag rendered as text in a jpeg.

## Source

- Repository: `WheeledCord/DownUnderCTF-2025-Writeup`
- Path: `for_golf_beginner/WRITEUP.md`
- Commit: `0b5d25fadda7a8e17ec3c153c3a66d22c721fab7`
- URL: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/for_golf_beginner/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
