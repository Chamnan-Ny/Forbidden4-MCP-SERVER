# how to make

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09A9D33534924C8B`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/D3CTF/2022/pwn/d3bpf-v2/how-to-make.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/D3CTF/2022/pwn/d3bpf-v2/how-to-make.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Public ctfs write-up for how to make.

## Concept

Reproduce the documented solution for how to make and recover the flag.

## Objective

Reproduce the documented solution for how to make and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

wget, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
wget https://cdn.kernel.org/pub/linux/kernel/v5.x/linux-5.16.12.tar.xz
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
git apply > ./Kconfig
make menuconfig # enter BPF subsystem, excludes the "Disable unprivileged BPF by default", save and exit
sed -i 's/CONFIG_SYSTEM_TRUSTED_KEYS=/#&/' ./.config
sed -i 's/CONFIG_SYSTEM_REVOCATION_KEYS=/#&/' ./.config
make bzImage -j$(nproc)
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/D3CTF/2022/pwn/d3bpf-v2/how-to-make.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/D3CTF/2022/pwn/d3bpf-v2/how-to-make.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
