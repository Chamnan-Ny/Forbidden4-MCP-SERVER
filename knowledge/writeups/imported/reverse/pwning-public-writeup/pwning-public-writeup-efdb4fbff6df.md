# knote

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-728F1C49C89C9106`
> Repository: pwning/public-writeup
> Original path: 0ctf2017/knote/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/knote/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 0 CTF 2017
**Difficulty:** 

## Description

We are given a 64-bit qemu image running a recent version of Linux with SMEP and kASLR enabled. The machine is setup with a kernel module that supports various actions on "notes" via ioctls on /dev/knote. Reversing the kernel module, we see that it supports the following actions: 1) Add note 2) Delete note 3) Read note 4) Edit note buffer 5) Edit note time Where a note is represented by the following structure: Notes are stored in a hash table keyed by the epoch (in addition, each bucket is sorted by epoch). In addition, the buffers for notes, which are always exactly 1024 bytes large, are also stored in a separate red black tree. The note reading/editing function only operate on buffers that are in this red black tree. In addition, they calls check_object_size on a buffer before using it. These two checks mean that overwriting the buf field in a struct note does not immediately give arb

## Concept

We are given a 64-bit qemu image running a recent version of Linux with SMEP and kASLR enabled. The machine is setup with a kernel module that supports various actions on "notes" via ioctls on /dev/knote. Reversing the kernel module, we see that it supports the following actions: 1) Add note 2) Delete note 3) Read note 4) Edit note buffer 5) Edit note time Where a note is represented by the following structure: Notes are stored in a hash table keyed by the epoch (in addition, each bucket is sorted by epoch). In addition, the buffers for notes, which are always exactly 1024 bytes large, are also stored in a separate red black tree. The note reading/editing function only operate on buffers that are in this red black tree. In addition, they calls check_object_size on a buffer before using it. These two checks mean that overwriting the buf field in a struct note does not immediately give arb

## Objective

Reproduce the documented solution for knote and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- knote - Pwnable Challenge
- knote - Pwnable Challenge (command 2)
- knote - Pwnable Challenge (command 3)

## Phases

### analysis: knote - Pwnable Challenge

We are given a 64-bit qemu image running a recent version of Linux with SMEP and kASLR enabled. The machine is setup with a kernel module that supports various actions on "notes" via ioctls on /dev/knote. Reversing the kernel module, we see that it supports the following actions: 1) Add note 2) Delete note 3) Read note 4) Edit note buffer 5) Edit note time Where a note is represented by the following structure: Notes are stored in a hash table keyed by the epoch (in addition, each bucket is sort

```c
struct note_time {
  unsigned long year;
  unsigned long month;
  unsigned long day;
  unsigned long hour;
  unsigned long minute;
  unsigned long second;
};

struct note {
  struct note_time time;
  uint64_t epoch;
  uint64_t id;
  char *buf;
  struct hlist_node hlist_node;
};
```

### analysis: knote - Pwnable Challenge (command 2)

We are given a 64-bit qemu image running a recent version of Linux with SMEP and kASLR enabled. The machine is setup with a kernel module that supports various actions on "notes" via ioctls on /dev/knote. Reversing the kernel module, we see that it supports the following actions: 1) Add note 2) Delete note 3) Read note 4) Edit note buffer 5) Edit note time Where a note is represented by the following structure: Notes are stored in a hash table keyed by the epoch (in addition, each bucket is sort

```c
old_epoch = get_epoch(old_time);  // old_time provided by caller
new_epoch = get_epoch(new_time);  // new_time provided by caller
new_node = kmalloc(sizeof(struct note));
new_note->epoch = new_epoch;

old_node = find_node(g_hlist, old_epoch)
insert_node(g_hlist, new_node)
new_note->id = old_note->id;
new_note->time = new_time;
new_note->buf = old_note->buf;
old_note->buf = NULL;
// removes node from hash table, removes note->buf from rb tree if not null
put_note(old_node);
```

### analysis: knote - Pwnable Challenge (command 3)

We are given a 64-bit qemu image running a recent version of Linux with SMEP and kASLR enabled. The machine is setup with a kernel module that supports various actions on "notes" via ioctls on /dev/knote. Reversing the kernel module, we see that it supports the following actions: 1) Add note 2) Delete note 3) Read note 4) Edit note buffer 5) Edit note time Where a note is represented by the following structure: Notes are stored in a hash table keyed by the epoch (in addition, each bucket is sort

```c
mutex_lock(&g_note_mutex);
old_node = find_node(g_hlist, old_epoch)
put_note(old_node);
mutex_unlock(&g_note_mutex);
```

## Source

- Repository: `pwning/public-writeup`
- Path: `0ctf2017/knote/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/knote/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
