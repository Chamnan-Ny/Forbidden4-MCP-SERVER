# auxv

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A21E62801C625256`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/Potluck/2023/pwn/auxv/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Potluck/2023/pwn/auxv/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Connect to the remote server with nc -nv challenge09.play.potluckctf.com 31337. For detailed instructions, see README.md in the provided challenge09-dist.tgz file.

## Concept

Connect to the remote server with nc -nv challenge09.play.potluckctf.com 31337. For detailed instructions, see README.md in the provided challenge09-dist.tgz file.

## Objective

Reproduce the documented solution for auxv and recover the flag.

## Prerequisites

- Finding and closing all currently open file descriptors on Linux is not easy. I mean, just look at this library. So, I wrote a simple kernel patch that allows you to enumerate currently open file descriptors from userspace. I did my best to ensure this patch is memory-safe, so it should definitely NOT* introduce any new security vulerabilities such as, say, local privilege escalation to root. To p

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to hack
- How to hack harder

## Tools

netcat, gdb, file, docker

## Phases

### analysis: How to hack

Install qemu-system-x86_64 and launch ./run.sh from the directory with this README. If your exploit works in this local setup, it should also work on the remote. You can also run docker compose up from the directory with this README to re-create the exact setup the remote server runs (the server will listen locally on port 31337). This is basically run.sh with TCP connection handling and some proof-of-work slapped on top. Pro tip: use base64 to deliver binaries/exploits to the remote. E.g., on a

**Expected:** $ musl-gcc -O2 -static -o pwn pwn.c && base64 pwn | wl-copy
...
$ base64 -d >/tmp/pwn <<EOF && chmod +x /tmp/pwn && /tmp/pwn
[...PASTE THE CONTENTS OF YOUR BUFFER HERE...]
EOF

### analysis: How to hack harder

The challenge environment (kernel/initramfs) used by run.sh is located in prebuilt_system/. You can run docker build --output=prebuilt_system --target=output -f Dockerfile.build_system . to (hopefully) re-create the prebuilt files exactly. For smooth debugging experience, run the following: This will create an environment suitable for debugging in custom_system/: gdb will be installed in the guest system for userspace debugging the kernel will be recompiled with various debugging options The run

Documented artifact:
$ patch -p1 < debugging-goodies.patch
$ docker build --output=custom_system --target=output -f Dockerfile.build_system .

**Expected:** output=prebuilt_system --target=output -f Dockerfile.

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/Potluck/2023/pwn/auxv/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Potluck/2023/pwn/auxv/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
