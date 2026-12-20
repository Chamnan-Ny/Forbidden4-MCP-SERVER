# build/

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-630C735F4EF533BC`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/KITCTFCTF/2022/pwn/sys_jail/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/KITCTFCTF/2022/pwn/sys_jail/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

You can modify the used filesystem by modifying files in the fs/ directory and running ./rebuild_fs.sh afterwards. ./launch.sh will invoke qemu with the built kernel and the filesystem. ./go.sh is just a shortcut for ./rebuild_fs.sh and ./launch.sh.

## Concept

You can modify the used filesystem by modifying files in the fs/ directory and running ./rebuild_fs.sh afterwards. ./launch.sh will invoke qemu with the built kernel and the filesystem. ./go.sh is just a shortcut for ./rebuild_fs.sh and ./launch.sh.

## Objective

Reproduce the documented solution for build/ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
cd build/
git clone https://github.com/torvalds/linux/
cd linux
git checkout eb7081409f94a9a8608593d0fb63a1aa3d6f95d8
git apply ../sys_jail.patch
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
make menuconfig  # You don't need to configure anything. Just leave the default there and exit. This should create a .config file.
make bzImage -j $(nproc)
# You might need to set
# CONFIG_SYSTEM_TRUSTED_KEYS="", CONFIG_SYSTEM_REVOCATION_KEYS="",
# CONFIG_DEBUG_INFO_BTF=n
# in your .config if there is no bzImage in arch/x86/boot/ after the make and rerun the command above.
cp arch/x86/boot/bzImage ../
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/KITCTFCTF/2022/pwn/sys_jail/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/KITCTFCTF/2022/pwn/sys_jail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
