# kfunc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DEF9D5279ECCDE9E`
> Repository: dicegang/dicectf-quals-2025-challenges
> Original path: pwn/bassoon/kfunc.c
> Source: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/pwn/bassoon/kfunc.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2025 Challenges
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented kfunc script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- kfunc
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: kfunc

Run the documented kfunc script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

MODULE_LICENSE("GPL");

static long my_ioctl(struct file *filp, unsigned int cmd, unsigned long arg);
static struct miscdevice my_dev;
static struct file_operations my_fops = {
	.unlocked_ioctl = my_ioctl,
};

struct task_struct *reaper;

static long my_ioctl(struct file *filp, unsigned int cmd, unsigned long arg)
{
	if (cmd == 0x1337) {
		((void (*)(void))arg)();
		return 0;
	}
	return -EINVAL;
}

static int __init my_init(void)
{
	my_dev.minor = MISC_DYNAMIC_MINOR;
	my_dev.name = "kfunc";
	my_dev.fops = &my_fops;
	return misc_register(&my_dev);
}
module_init(my_init);

static void __exit my_exit(void)
{
	misc_deregister(&my_dev);
}
module_exit(my_exit);
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2025-challenges`
- Path: `pwn/bassoon/kfunc.c`
- Commit: `0dc2f550a9c7666f11c4fa85efb313292dd518df`
- URL: https://github.com/dicegang/dicectf-quals-2025-challenges/blob/0dc2f550a9c7666f11c4fa85efb313292dd518df/pwn/bassoon/kfunc.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
