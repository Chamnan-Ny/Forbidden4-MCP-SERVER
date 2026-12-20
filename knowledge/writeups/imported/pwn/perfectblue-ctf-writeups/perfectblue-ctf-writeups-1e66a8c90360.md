# QLaaS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70DE1E55853D5A0C`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/realworld-ctf-2022/qlaas/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/qlaas/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** 2022
**Difficulty:** 

## Description

Qiling as a Service. nc {target_ip} 7600 QLaaS_61a8e641694e10ce360554241bdda977.tar.gz Note: read flag using /readflag Qiling Framework is a binary emulation framework based on unicorn engine with some level of OS emulation support e.g. system calls, Windows APIs. Example from the official GitHub repository: When a file access happens inside the loaded programs, it tries to translate the path into a path inside the root filesystem, so open("/", O_RDONLY) becomes open("/tmp/...random rootfs path", O_RDONLY). However, this is skipped on openat calls. The file path is passed to open_cl_file, which also skips the path translation when dir_fd is given. ql_file.open does os.open without further conversion of the given path. As a result, attackers can escape the root filesystem path like this: This challenge runs in Linux, and /proc/self/mem, /proc/self/maps is available for read/writing. Si

## Concept

Qiling as a Service. nc {target_ip} 7600 QLaaS_61a8e641694e10ce360554241bdda977.tar.gz Note: read flag using /readflag Qiling Framework is a binary emulation framework based on unicorn engine with some level of OS emulation support e.g. system calls, Windows APIs. Example from the official GitHub repository: When a file access happens inside the loaded programs, it tries to translate the path into a path inside the root filesystem, so open("/", O_RDONLY) becomes open("/tmp/...random rootfs path", O_RDONLY). However, this is skipped on openat calls. The file path is passed to open_cl_file, which also skips the path translation when dir_fd is given. ql_file.open does os.open without further conversion of the given path. As a result, attackers can escape the root filesystem path like this: This challenge runs in Linux, and /proc/self/mem, /proc/self/maps is available for read/writing. Si

## Objective

Reproduce the documented solution for QLaaS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
from qiling import *

# sandbox to emulate the EXE
def my_sandbox(path, rootfs):
    # setup Qiling engine
    ql = Qiling(path, rootfs)
    # now emulate the EXE
    ql.run()

if __name__ == "__main__":
    # execute Windows EXE under our rootfs
    my_sandbox(["examples/rootfs/x86_windows/bin/x86_hello.exe"], "examples/rootfs/x86_windows")
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def ql_syscall_open(ql: Qiling, filename: int, flags: int, mode: int):
    path = ql.os.utils.read_cstring(filename)
    real_path = ql.os.path.transform_to_real_path(path)
    relative_path = ql.os.path.transform_to_relative_path(path)

...

def ql_syscall_openat(ql: Qiling, fd: int, path: int, flags: int, mode: int):
    file_path = ql.os.utils.read_cstring(path)
    # real_path = ql.os.path.transform_to_real_path(path)
    # relative_path = ql.os.path.transform_to_relative_path(path)

...
            ql.os.fd[idx] = ql.os.fs_mapper.open_ql_file(file_path, flags, mode, dir_fd)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def open_ql_file(self, path, openflags, openmode, dir_fd=None):
    ...
            if dir_fd:
                return ql_file.open(path, openflags, openmode, dir_fd=dir_fd)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
int dirfd = open("/", O_RDONLY);
int fd = openat(dirfd, "../../../proc/self/mem", O_RDWR);
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/realworld-ctf-2022/qlaas/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/qlaas/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
