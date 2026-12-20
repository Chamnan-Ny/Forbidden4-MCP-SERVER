# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2904E4CF6C9BECAC`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: kreap/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/kreap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

Description: One day I woke up and wanted to create a _kreap_... So I created a _kreap_. It just happens I didn't know about DAX back then...

## Concept

Description: One day I woke up and wanted to create a _kreap_... So I created a _kreap_. It just happens I didn't know about DAX back then...

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- chall
- chall (command 2)
- chall (command 3)
- kreap.ko

## Tools

python, pwntools, file, dig

## Phases

### analysis: chall

We start by decompiling the chall binary. Checking the .init_array section, we can see that the binary is calling sub_13C8+1. After analyzing the function, we can see that it opens /dev/kreapctl: And writes 12 bytes (3 integers) to the device, of which the first 4 bytes are set at 0. It then reads 8 bytes (2 integers) from the device. It then checks if the first integer is nonzero (error checking) and opens /dev/kreapmem%d where %d is the second integer. Also, there is a fini function that close

```c
kreapctl = open("/dev/kreapctl", O_RDWR);
```

**Expected:** we see that is it redefined, as well as free, calloc, realloc and reallocarray functions.

### analysis: chall (command 2)

We start by decompiling the chall binary. Checking the .init_array section, we can see that the binary is calling sub_13C8+1. After analyzing the function, we can see that it opens /dev/kreapctl: And writes 12 bytes (3 integers) to the device, of which the first 4 bytes are set at 0. It then reads 8 bytes (2 integers) from the device. It then checks if the first integer is nonzero (error checking) and opens /dev/kreapmem%d where %d is the second integer. Also, there is a fini function that close

```c
kreapmem = open(s, O_RDWR | O_DSYNC);
```

**Expected:** we see that is it redefined, as well as free, calloc, realloc and reallocarray functions.

### analysis: chall (command 3)

We start by decompiling the chall binary. Checking the .init_array section, we can see that the binary is calling sub_13C8+1. After analyzing the function, we can see that it opens /dev/kreapctl: And writes 12 bytes (3 integers) to the device, of which the first 4 bytes are set at 0. It then reads 8 bytes (2 integers) from the device. It then checks if the first integer is nonzero (error checking) and opens /dev/kreapmem%d where %d is the second integer. Also, there is a fini function that close

```c
int kreap_fini()
{
  close(kreapmem);
  return close(kreapctl);
}
```

**Expected:** we see that is it redefined, as well as free, calloc, realloc and reallocarray functions.

### analysis: kreap.ko

Next, we analyze the kreap.ko binary: running modinfo kreap.ko we get some initial informations: Along with the description, which hints in some other way that this challenge could involve the heap. struct kreap_pdata There is an array of structs of type kreap_pdata defined in the module: This structure is referenced in various places in the code, such as kreapctl_open. The cmd and ans fields are used to store the last command and answer issued to the kreapctl device, while the ready field is us

```bash
❯ modinfo kreap.ko
filename:       /app/kreap.ko
license:        GPL
author:         collodel
description:    kreap > heap
srcversion:     3347C950E699B39CFCAEB46
depends:
retpoline:      Y
name:           kreap
vermagic:       5.15.0-47-generic SMP mod_unload
```

### analysis: kreap.ko (command 2)

Next, we analyze the kreap.ko binary: running modinfo kreap.ko we get some initial informations: Along with the description, which hints in some other way that this challenge could involve the heap. struct kreap_pdata There is an array of structs of type kreap_pdata defined in the module: This structure is referenced in various places in the code, such as kreapctl_open. The cmd and ans fields are used to store the last command and answer issued to the kreapctl device, while the ready field is us

```c
/* Data exclusive to a process using the kreap module */
struct kreap_pdata {
	/* used in kreapctl.c */
	struct kreap_cmd	cmd;		/* last command issued to the ctl device */
	struct kreap_ans	ans;		/* last answer calculated by the ctl device */
	bool			ready;		/* the ctl device is ready to answer */
	wait_queue_head_t	wait_queue;	/* wait queue for the ctl device to answer */
	/* used in kreapmem.c */
	struct gendisk		*disk;		/* disk device */
	treap_ptr		treap;		/* the treap */
	u32			next_sector;	/* the next sector that will be allocated */
	u32			free_sectors;	/* the number of free sectors */

	/* used to create a node in /dev */
	struct device		*device;
};

static struct kreap_pdata kreap_pdata_arr[KREAP_MAX_PROCESSES];
```

### analysis: kreap.ko (command 3)

Next, we analyze the kreap.ko binary: running modinfo kreap.ko we get some initial informations: Along with the description, which hints in some other way that this challenge could involve the heap. struct kreap_pdata There is an array of structs of type kreap_pdata defined in the module: This structure is referenced in various places in the code, such as kreapctl_open. The cmd and ans fields are used to store the last command and answer issued to the kreapctl device, while the ready field is us

```c
static const struct file_operations kreap_file_operations = {
    .owner     = THIS_MODULE,
    .open     = kreapctl_open,
    .release = kreapctl_release,
    .read     = kreapctl_read,
    .write     = kreapctl_write
};
```

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `kreap/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/kreap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
