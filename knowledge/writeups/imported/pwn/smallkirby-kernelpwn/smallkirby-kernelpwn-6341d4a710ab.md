# Useful kernel structures

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F7D0C7F3452F1DF`
> Repository: smallkirby/kernelpwn
> Original path: structs.md
> Source: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/structs.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Unknown
**Difficulty:** 

## Description

Alloced when open("/dev/ptmx") from kmalloc-1024, freed when close("/dev/ptmx"). You can leak kbase by reading tty_struct.ops, which points to ptmx_fops. You can control RIP by overwriting tty_struct.ops.

## Concept

Alloced when open("/dev/ptmx") from kmalloc-1024, freed when close("/dev/ptmx"). You can leak kbase by reading tty_struct.ops, which points to ptmx_fops. You can control RIP by overwriting tty_struct.ops.

## Objective

Reproduce the documented solution for Useful kernel structures and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
struct poll_list *         next;                 /*     0     8 */
int                        len;                  /*     8     4 */
struct pollfd              entries[];            /*    12     0 */
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
struct callback_head       rcu;                  /*     0    16 */
short unsigned int         datalen;              /*    16     2 */
char                       data[];               /*    24     0 */
```

## Source

- Repository: `smallkirby/kernelpwn`
- Path: `structs.md`
- Commit: `bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9`
- URL: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/structs.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
