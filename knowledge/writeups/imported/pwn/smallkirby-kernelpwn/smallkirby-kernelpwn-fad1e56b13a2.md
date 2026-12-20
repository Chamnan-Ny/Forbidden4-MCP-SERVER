# tty struct

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-622FC2FC6CB8C538`
> Repository: smallkirby/kernelpwn
> Original path: technique/tty_struct.md
> Source: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/technique/tty_struct.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

First, we dig into the source code of tty_struct. Actually, I don't know much about TTY, but knowledge of how the structure is used is enough to pwn. We focus on the initialization and ioctl of /dev/ptmx.

## Concept

First, we dig into the source code of tty_struct. Actually, I don't know much about TTY, but knowledge of how the structure is used is enough to pwn. We focus on the initialization and ioctl of /dev/ptmx.

## Objective

Reproduce the documented solution for tty struct and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- initialization and open
- initialization and open (command 2)
- initialization and open (command 3)
- ioctl

## Tools

file, dig

## Phases

### analysis: initialization and open

/dev/ptmx character device is initialized at /drivers/tty/pty.c: Corresponding struct file_operations shares almost all functions with tty_fops, but .open member becomes ptmx_open. Therefore, when you open() /dev/ptmx, ptmx_open() is called: This is where related structures are initialized. First, tty_alloc_file() kmalloc()s struct tty_file_private, and assigns it to /dev/ptmx's struct file's private_data member: Size of struct tty_file_private is 0x20, so kamalloc-32 is used. Then tty_init_dev(

```c
static void __init unix98_pty_init(void)
{
  ...
  tty_default_fops(&ptmx_fops);
  ptmx_fops.open = ptmx_open;

  cdev_init(&ptmx_cdev, &ptmx_fops);
  if (cdev_add(&ptmx_cdev, MKDEV(TTYAUX_MAJOR, 2), 1) ||
     register_chrdev_region(MKDEV(TTYAUX_MAJOR, 2), 1, "/dev/ptmx") < 0)
  panic("Couldn't register /dev/ptmx driver");
  device_create(tty_class, NULL, MKDEV(TTYAUX_MAJOR, 2), NULL, "ptmx");
}
```

**Expected:** returns it.

### analysis: initialization and open (command 2)

/dev/ptmx character device is initialized at /drivers/tty/pty.c: Corresponding struct file_operations shares almost all functions with tty_fops, but .open member becomes ptmx_open. Therefore, when you open() /dev/ptmx, ptmx_open() is called: This is where related structures are initialized. First, tty_alloc_file() kmalloc()s struct tty_file_private, and assigns it to /dev/ptmx's struct file's private_data member: Size of struct tty_file_private is 0x20, so kamalloc-32 is used. Then tty_init_dev(

```c
static int ptmx_open(struct inode *inode, struct file *filp)
{
  struct tty_struct *tty;
  int retval;
  ...
  retval = tty_alloc_file(filp);
  ...
  tty = tty_init_dev(ptm_driver, index);
  ...
  tty_add_file(tty, filp);
  ...
}
```

**Expected:** returns it.

### analysis: initialization and open (command 3)

/dev/ptmx character device is initialized at /drivers/tty/pty.c: Corresponding struct file_operations shares almost all functions with tty_fops, but .open member becomes ptmx_open. Therefore, when you open() /dev/ptmx, ptmx_open() is called: This is where related structures are initialized. First, tty_alloc_file() kmalloc()s struct tty_file_private, and assigns it to /dev/ptmx's struct file's private_data member: Size of struct tty_file_private is 0x20, so kamalloc-32 is used. Then tty_init_dev(

```c
int tty_alloc_file(struct file *file)
{
  struct tty_file_private *priv;
  priv = kmalloc(sizeof(*priv), GFP_KERNEL);
  ...
  file->private_data = priv;
  return 0;
}
```

**Expected:** returns it.

### analysis: ioctl

When you ioctl() for /dev/ptmx, tty_ioctl() is called. There first, tty_struct object is retrieved from file Right after that, paranoia check is executed toward retrieved tty_struct. There, magic number in tty_struct.magic(0x5401) is checked, and returns immediately if the magic number is detected to be corrupted. After the check, execution continues depending on cmd of ioctl. If there are no much for specified cmd, it reaches below path: It calls tty->ops->ioctl if not NULL. This is where we ca

```c
long tty_ioctl(struct file *file, unsigned int cmd, unsigned long arg)
{
  struct tty_struct *tty = file_tty(file);
  if (tty_paranoia_check(tty, file_inode(file), "tty_ioctl"))
    return -EINVAL;
  ...
}

static inline struct tty_struct *file_tty(struct file *file)
{
  return ((struct tty_file_private *)file->private_data)->tty;
}
```

**Expected:** returns immediately if the magic number is detected to be corrupted.

### analysis: ioctl (command 2)

When you ioctl() for /dev/ptmx, tty_ioctl() is called. There first, tty_struct object is retrieved from file Right after that, paranoia check is executed toward retrieved tty_struct. There, magic number in tty_struct.magic(0x5401) is checked, and returns immediately if the magic number is detected to be corrupted. After the check, execution continues depending on cmd of ioctl. If there are no much for specified cmd, it reaches below path: It calls tty->ops->ioctl if not NULL. This is where we ca

```c
switch (cmd) {
...
default:
  if (tty->ops->ioctl) {
    retval = tty->ops->ioctl(tty, cmd, arg);
    if (retval != -ENOIOCTLCMD)
    return retval;
  }
}
```

**Expected:** returns immediately if the magic number is detected to be corrupted.

### analysis: RIP hijacking by kROP on `tty_struct` itself

This is the main part of this description, and where you can understand how this structure is precious for exploitation. Suppose you have sequential write primitive on tty_struct for at least 0x200 bytes. Basically, you can get RIP by overwriting tty_struct.ops. There, you have to be carefull that you don't corrupt tty_struct.magic, otherwise tty_ioctl() would return immediately without jmp-ing to tty_struct.ops. By the way, jmp-ing to arbitrary addr is not enough to control RIP in many cases. T

**Expected:** struct tty_struct {
  +000: magic, kref : 0x5401
  +008: dev;        : `pop rsp` gadget (return addr of `leave`)
  +010: driver;     : &tty_struct + 0x170 (`pop rsp`ed) (MUST be valid kheap addr)
  +018: ops;        : &tty_struct + 0x50
  +020: index;
  ...
  +050:             : fake vtable (size=0x120) (points to `leave` gadget)
  ...
  +170:             : actual ROP chain
  ...
}

## Source

- Repository: `smallkirby/kernelpwn`
- Path: `technique/tty_struct.md`
- Commit: `bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9`
- URL: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/technique/tty_struct.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
