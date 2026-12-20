# modprobe path

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C9A09D39ADF21645`
> Repository: smallkirby/kernelpwn
> Original path: technique/modprobe_path.md
> Source: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/technique/modprobe_path.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

modprobe_path overwriting technique is well-known technique to run your arbitrary shellscript as root privilege. This technique requires below conditions. 1. You have AAW, to overwrite modprobe_path. 2. You can write arbitrary two files. One has mal-formed format such as \xff\xff\xff\xff. The other is a shellscript which do what you like as root. 3. You can execve the latter file of 2. 4. CONFIG_STATIC_USERMODEHELPER is not enabled. In the most cases, 2 and 3 are fulfilled in kernel-pwn challs. So virtually, the only condition is that you have AAW. The sections below describes the principle of this tech.

## Concept

modprobe_path overwriting technique is well-known technique to run your arbitrary shellscript as root privilege. This technique requires below conditions. 1. You have AAW, to overwrite modprobe_path. 2. You can write arbitrary two files. One has mal-formed format such as \xff\xff\xff\xff. The other is a shellscript which do what you like as root. 3. You can execve the latter file of 2. 4. CONFIG_STATIC_USERMODEHELPER is not enabled. In the most cases, 2 and 3 are fulfilled in kernel-pwn challs. So virtually, the only condition is that you have AAW. The sections below describes the principle of this tech.

## Objective

Reproduce the documented solution for modprobe path and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- determine binary format
- determine binary format (command 2)
- determine binary format (command 3)

## Tools

gdb, file

## Phases

### analysis: determine binary format

When you type ./hoge on your shell, it calls execve systemcall. SYSCALL_DEFINE3(execve, const char user *, filename, const char user *const user *, argv, const char user *const user *, envp) { return do_execve(getname(filename), argv, envp); } $22 = { next = 0xffffffff8248d6e0 , prev = 0xffffffff824861c0 } $23 = { next = 0xffffffff8248d720 , prev = 0xffffffff8248d640 } $24 = { next = 0xffffffff8248d760 , prev = 0xffffffff8248d6e0 } $25 = { next = 0xffffffff824861c0 , prev = 0xffffffff8248d720 }

Documented artifact:
This calls `do_execveat_common()` > `bprm_execve()` > `exec_binprm()`, then `search_binary_handler()`. This func searches `formats` for the appropriate loader function for the specified binary. `formats` is just a list of `struct linux_binfmt`.

**Expected:** This list has four formats. `elf_format` is a common format of ELF binary. `compat_elf_format` seems to be identical with `elf_format`. `script_format` is for script files which begin with shebang(`#!`). `misc_format` is for misc binaries. I haven't checked it deeply, but binary types for misc can be registered separetely. Each formats have below structure. The most important member here is `load_binary`.
...
In `search_binary_handler()`, `formats` list is for-looped and each `load_binary()` is called for the binary.
...
For example, `load_binary` of `elf_format` is `load_elf_binary()`. It just checks the magic(`\x7FELF`) for ELF header of the binary.
...
If no handler is found for the specified binary format, it reaches the below path in `search_binary_handler()`.
...
It tries to load the specified binary as a module. Default helper name is defined as char-array in `kernel/kmod.c` as `/sbin/modprobe`. It is run as root priviledge. And It is not *const*.
...
Here, `path` is `modprobe_path`. If `CONFIG_STATIC_USERMODEHELPER` is defined, usermode helper is set to `CONFIG_STATIC_USERMODEHELPER_PATH`, which is defined as a constant value on build-time. Therefore, overwriting `modprobe_

### analysis: determine binary format (command 2)

When you type ./hoge on your shell, it calls execve systemcall. SYSCALL_DEFINE3(execve, const char user *, filename, const char user *const user *, argv, const char user *const user *, envp) { return do_execve(getname(filename), argv, envp); } $22 = { next = 0xffffffff8248d6e0 , prev = 0xffffffff824861c0 } $23 = { next = 0xffffffff8248d720 , prev = 0xffffffff8248d640 } $24 = { next = 0xffffffff8248d760 , prev = 0xffffffff8248d6e0 } $25 = { next = 0xffffffff824861c0 , prev = 0xffffffff8248d720 }

Documented artifact:
`load_binary` of `script_format` is `load_script()`. It just checks shebang. If shebang is vaild, `bprm->interpreter` is set to the specified interpreter and the original binary name becomes the one of argv, then re-search the appropriate handler in `search_binary_handler()`.

**Expected:** This list has four formats. `elf_format` is a common format of ELF binary. `compat_elf_format` seems to be identical with `elf_format`. `script_format` is for script files which begin with shebang(`#!`). `misc_format` is for misc binaries. I haven't checked it deeply, but binary types for misc can be registered separetely. Each formats have below structure. The most important member here is `load_binary`.
...
In `search_binary_handler()`, `formats` list is for-looped and each `load_binary()` is called for the binary.
...
For example, `load_binary` of `elf_format` is `load_elf_binary()`. It just checks the magic(`\x7FELF`) for ELF header of the binary.
...
If no handler is found for the specified binary format, it reaches the below path in `search_binary_handler()`.
...
It tries to load the specified binary as a module. Default helper name is defined as char-array in `kernel/kmod.c` as `/sbin/modprobe`. It is run as root priviledge. And It is not *const*.
...
Here, `path` is `modprobe_path`. If `CONFIG_STATIC_USERMODEHELPER` is defined, usermode helper is set to `CONFIG_STATIC_USERMODEHELPER_PATH`, which is defined as a constant value on build-time. Therefore, overwriting `modprobe_

### analysis: determine binary format (command 3)

When you type ./hoge on your shell, it calls execve systemcall. SYSCALL_DEFINE3(execve, const char user *, filename, const char user *const user *, argv, const char user *const user *, envp) { return do_execve(getname(filename), argv, envp); } $22 = { next = 0xffffffff8248d6e0 , prev = 0xffffffff824861c0 } $23 = { next = 0xffffffff8248d720 , prev = 0xffffffff8248d640 } $24 = { next = 0xffffffff8248d760 , prev = 0xffffffff8248d6e0 } $25 = { next = 0xffffffff824861c0 , prev = 0xffffffff8248d720 }

Documented artifact:
This checks if the specified binary's first 4bytes are not printable(non-ASCIIs w/o tab or newline). Then, it calls `request_module()` with the format name `binfmt-`. It just calls `__request_module()`, then `call_modprobe()`.

## request_module()

**Expected:** This list has four formats. `elf_format` is a common format of ELF binary. `compat_elf_format` seems to be identical with `elf_format`. `script_format` is for script files which begin with shebang(`#!`). `misc_format` is for misc binaries. I haven't checked it deeply, but binary types for misc can be registered separetely. Each formats have below structure. The most important member here is `load_binary`.
...
In `search_binary_handler()`, `formats` list is for-looped and each `load_binary()` is called for the binary.
...
For example, `load_binary` of `elf_format` is `load_elf_binary()`. It just checks the magic(`\x7FELF`) for ELF header of the binary.
...
If no handler is found for the specified binary format, it reaches the below path in `search_binary_handler()`.
...
It tries to load the specified binary as a module. Default helper name is defined as char-array in `kernel/kmod.c` as `/sbin/modprobe`. It is run as root priviledge. And It is not *const*.
...
Here, `path` is `modprobe_path`. If `CONFIG_STATIC_USERMODEHELPER` is defined, usermode helper is set to `CONFIG_STATIC_USERMODEHELPER_PATH`, which is defined as a constant value on build-time. Therefore, overwriting `modprobe_

## Source

- Repository: `smallkirby/kernelpwn`
- Path: `technique/modprobe_path.md`
- Commit: `bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9`
- URL: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/technique/modprobe_path.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
