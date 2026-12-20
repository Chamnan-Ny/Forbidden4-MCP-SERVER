# filter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A1896C967CD0466`
> Repository: acisoru/GoCTF2026-TaskBased
> Original path: pwn/elbabuinus/src/filter.c
> Source: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/pwn/elbabuinus/src/filter.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** GoCTF 2026 TaskBased
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  define E2K_NR_EXECVE 11 define E2K_NR_EXECVEAT 388

## Concept

define _GNU_SOURCE include  include  include  define E2K_NR_EXECVE 11 define E2K_NR_EXECVEAT 388

## Objective

Use the documented filter script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- filter
- binary_exploitation

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  define E2K_NR_EXECVE 11 define E2K_NR_EXECVEAT 388

**Expected:** The script's inputs and assumptions match the target.

### exploitation: filter

Run the documented filter script with challenge-specific values.

```c
// gcc -Iqemu-e2k/include/ -I/usr/include/glib-2.0 -I/usr/lib/x86_64-linux-gnu/glib-2.0/include -shared -o filter.so filter.c

#define _GNU_SOURCE

#include 
#include 

#include 

QEMU_PLUGIN_EXPORT int qemu_plugin_version = QEMU_PLUGIN_VERSION;

#define E2K_NR_EXECVE 11
#define E2K_NR_EXECVEAT 388

static void filter_syscall_cb(qemu_plugin_id_t id, unsigned int vcpu_index,
                               int64_t num, uint64_t a1, uint64_t a2,
                               uint64_t a3, uint64_t a4, uint64_t a5,
                               uint64_t a6, uint64_t a7, uint64_t a8)
{
    if (num != E2K_NR_EXECVE && num != E2K_NR_EXECVEAT)
        return;
    dprintf(STDOUT_FILENO, "No one will leave without a close encounter with Elbrus.\n");
    _exit(0x69);
}

QEMU_PLUGIN_EXPORT int qemu_plugin_install(qemu_plugin_id_t id,
                                           const qemu_info_t *info,
                                           int argc, char **argv)
{
    qemu_plugin_register_vcpu_syscall_cb(id, filter_syscall_cb);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/GoCTF2026-TaskBased`
- Path: `pwn/elbabuinus/src/filter.c`
- Commit: `c9086f7e926761c9576436b6ec667acb38d60515`
- URL: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/pwn/elbabuinus/src/filter.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
