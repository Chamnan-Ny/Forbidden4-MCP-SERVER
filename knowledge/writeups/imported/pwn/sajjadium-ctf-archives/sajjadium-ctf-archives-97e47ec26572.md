# Deployment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-311589223BB26F1E`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/L3HCTF/2024/pwn/bad_nft/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/L3HCTF/2024/pwn/bad_nft/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Public ctfs write-up for Deployment.

## Concept

Reproduce the documented solution for Deployment and recover the flag.

## Objective

Reproduce the documented solution for Deployment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

wget

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
wget https://gitee.com/openeuler/kernel/repository/archive/5.10.0-153.37.0 -O openeuler-5.10.0-153.37.0.zip
unzip -q openeuler-5.10.0-153.37.0.zip
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
cd kernel-5.10.0-153.37.0
patch -p1 -i ../vuln.patch
cp ../config .config
make oldconfig
make
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
cp kernel-5.10.0-153.37.0/vmlinux .
cp kernel-5.10.0-153.37.0/arch/arm64/boot/Image .
./run.sh
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/L3HCTF/2024/pwn/bad_nft/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/L3HCTF/2024/pwn/bad_nft/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
