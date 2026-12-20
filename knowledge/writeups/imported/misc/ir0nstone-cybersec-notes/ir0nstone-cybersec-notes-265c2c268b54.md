# Compiling, Customising and booting the Kernel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E6A05EF8EF2BF77A`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/kernel/compiling-customising-and-booting-the-kernel.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/kernel/compiling-customising-and-booting-the-kernel.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

{% hint style="info" %} There may be other requirements, I just already had them. Check here for the full list. {% endhint %}

## Concept

{% hint style="info" %} There may be other requirements, I just already had them. Check here for the full list. {% endhint %}

## Objective

Reproduce the documented solution for Compiling, Customising and booting the Kernel and recover the flag.

## Prerequisites

- {% hint style="info" %} There may be other requirements, I just already had them. Check here for the full list. {% endhint %}

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Prerequisites
- Cloning
- Customise
- Customise (command 2)

## Tools

curl, file, git

## Phases

### analysis: Prerequisites

{% hint style="info" %} There may be other requirements, I just already had them. Check here for the full list. {% endhint %}

```bash
apt-get install flex bison libelf-dev
```

### analysis: Cloning

Use --depth 1 to only get the last commit.

```bash
git clone https://github.com/torvalds/linux --depth=1
```

### analysis: Customise

Remove the current compilation configurations, as they are quite complex for our needs Now we can create a minimal configuration, with almost all options disabled. A .config file is generated with the least features and drivers possible. We create a kconfig file with the options we want to enable. An example is the following: Explanation of Options CONFIG_64BIT - compiles the kernel for 64-bit CONFIG_SMP - simultaneous multiprocessing; allows the kernel to run on multiple cores CONFIG_PRINTK, CO

```bash
cd linux
rm -f .config
```

### analysis: Customise (command 2)

Remove the current compilation configurations, as they are quite complex for our needs Now we can create a minimal configuration, with almost all options disabled. A .config file is generated with the least features and drivers possible. We create a kconfig file with the options we want to enable. An example is the following: Explanation of Options CONFIG_64BIT - compiles the kernel for 64-bit CONFIG_SMP - simultaneous multiprocessing; allows the kernel to run on multiple cores CONFIG_PRINTK, CO

```bash
make allnoconfig
  YACC    scripts/kconfig/parser.tab.[ch]
  HOSTCC  scripts/kconfig/lexer.lex.o
  HOSTCC  scripts/kconfig/menu.o
  HOSTCC  scripts/kconfig/parser.tab.o
  HOSTCC  scripts/kconfig/preprocess.o
  HOSTCC  scripts/kconfig/symbol.o
  HOSTCC  scripts/kconfig/util.o
  HOSTLD  scripts/kconfig/conf
#
# configuration written to .config
#
```

### analysis: Customise (command 3)

Remove the current compilation configurations, as they are quite complex for our needs Now we can create a minimal configuration, with almost all options disabled. A .config file is generated with the least features and drivers possible. We create a kconfig file with the options we want to enable. An example is the following: Explanation of Options CONFIG_64BIT - compiles the kernel for 64-bit CONFIG_SMP - simultaneous multiprocessing; allows the kernel to run on multiple cores CONFIG_PRINTK, CO

Documented artifact:
CONFIG_64BIT=y
CONFIG_SMP=y
CONFIG_PRINTK=y
CONFIG_PRINTK_TIME=y

CONFIG_PCI=y

# We use an initramfs for busybox with elf binaries in it.
CONFIG_BLK_DEV_INITRD=y
CONFIG_RD_GZIP=y
CONFIG_BINFMT_ELF=y
CONFIG_BINFMT_SCRIPT=y

# This is for /dev file system.
CONFIG_DEVTMPFS=y

# For the power-down button (triggered by qemu's `system_powerdown` command).
CONFIG_INPUT=y
CONFIG_INPUT_EVDEV=y
CONFIG_INPUT_KEYBOARD=y

CONFIG_MODULES=y

CONFIG_KPROBES=n
CONFIG_LTO_NONE=y
CONFIG_SERIAL_8250=y
CONFIG_SERIAL_8250_CONSOLE=y
CONFIG_EMBEDDED=n
CONFIG_TMPFS=y

CONFIG_RELOCATABLE=y
CONFIG_RANDOMIZE_BASE=y

CONFIG_USERFAULTFD=y

### analysis: Building

That takes a while, but eventually builds a kernel in arch/x86/boot/bzImage. This is the same bzImage that you get in CTF challenges.

```bash
make -j4
```

### analysis: Kernel Modules

When we compile kernel modules for our own kernel, we use the following Makefile structure: To compile it for a different kernel, all we do is change the -C flag to point to the newly-compiled kernel rather than the system's: The module is now compiled for the specific kernel version!

Documented artifact:
all:
    make -C /lib/modules/$(shell uname -r)/build M=$(PWD) modules

### analysis: Kernel Modules (command 2)

When we compile kernel modules for our own kernel, we use the following Makefile structure: To compile it for a different kernel, all we do is change the -C flag to point to the newly-compiled kernel rather than the system's: The module is now compiled for the specific kernel version!

Documented artifact:
all:
    make -C /home/ir0nstone/linux M=$(PWD) modules

### analysis: Creating the File System and Executables

We now have a minimal kernel bzImage and a kernel module that is compiled for it. Now we need to create a minimal VM to run it in. To do this, we use busybox, an executable that contains tiny versions of most Linux executables. This allows us to have all of the required programs, in as little space as possible. We will download and extract busybox; you can find the latest version here. $ curl https://busybox.net/downloads/busybox-1.36.1.tar.bz2 | tar xjf - We also create an output folder for com

```bash
mkdir busybox_compiled
```

**Expected:** output folder for compiled versions.

### analysis: Creating the File System and Executables (command 2)

We now have a minimal kernel bzImage and a kernel module that is compiled for it. Now we need to create a minimal VM to run it in. To do this, we use busybox, an executable that contains tiny versions of most Linux executables. This allows us to have all of the required programs, in as little space as possible. We will download and extract busybox; you can find the latest version here. $ curl https://busybox.net/downloads/busybox-1.36.1.tar.bz2 | tar xjf - We also create an output folder for com

```bash
cd busybox-1.36.1
make O=../busybox_compiled menuconfig
```

**Expected:** output folder for compiled versions.

### analysis: Creating the File System and Executables (command 3)

We now have a minimal kernel bzImage and a kernel module that is compiled for it. Now we need to create a minimal VM to run it in. To do this, we use busybox, an executable that contains tiny versions of most Linux executables. This allows us to have all of the required programs, in as little space as possible. We will download and extract busybox; you can find the latest version here. $ curl https://busybox.net/downloads/busybox-1.36.1.tar.bz2 | tar xjf - We also create an output folder for com

```bash
cd ../busybox_compiled
make -j
make install
```

**Expected:** output folder for compiled versions.

### analysis: Loading it with QEMU

Put bzImage and initramfs.cpio into the same folder. Write a short run.sh script that loads QEMU: Explanation of Flags kernel bzImage - sets the kernel to be our compiled bzImage initrd initramfs.cpio - provide the file system append ... - basic features; in the future, this flag is also used to set protections console=ttyS0 - Directs kernel messages to the first serial port (ttyS0) quiet - Only showing critical messages from the kernel loglevel=3 - Only show error messages and higher-priority m

```bash
#!/bin/sh

qemu-system-x86_64 \
    -kernel bzImage \
    -initrd initramfs.cpio \
    -append "console=ttyS0 quiet loglevel=3 oops=panic" \
    -monitor /dev/null \
    -nographic \
    -no-reboot
```

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/kernel/compiling-customising-and-booting-the-kernel.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/kernel/compiling-customising-and-booting-the-kernel.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
