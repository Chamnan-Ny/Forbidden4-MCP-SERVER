# Writing a Char Module

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5CC671EF4FF17B0`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/kernel/writing-a-char-module/README.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/kernel/writing-a-char-module/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Writing a Char Module is suprisingly simple. First, we specify what happens on init (loading of the module) and exit (unloading of the module). We need some special headers for this. It looks simple, because it _is_ simple. For now, anyway. First we set the license, because otherwise we get a warning, and I hate warnings. Next we tell the module what to do on load (intro_init()) and unload (intro_exit()). Note we put parameters as void, this is because kernel modules are very picky about requiring parameters (even if just void). We then register the purposes of the functions using module_init() and module_exit(). Note that we use printk rather than printf. GLIBC doesn't exist in kernel mode,

## Concept

Writing a Char Module is suprisingly simple. First, we specify what happens on init (loading of the module) and exit (unloading of the module). We need some special headers for this. It looks simple, because it _is_ simple. For now, anyway. First we set the license, because otherwise we get a warning, and I hate warnings. Next we tell the module what to do on load (intro_init()) and unload (intro_exit()). Note we put parameters as void, this is because kernel modules are very picky about requiring parameters (even if just void). We then register the purposes of the functions using module_init() and module_exit(). Note that we use printk rather than printf. GLIBC doesn't exist in kernel mode,

## Objective

Reproduce the documented solution for Writing a Char Module and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Code
- Compiling
- Compiling (command 2)
- Using the Kernel Module

## Tools

file

## Phases

### analysis: The Code

Writing a Char Module is suprisingly simple. First, we specify what happens on init (loading of the module) and exit (unloading of the module). We need some special headers for this. It looks simple, because it _is_ simple. For now, anyway. First we set the license, because otherwise we get a warning, and I hate warnings. Next we tell the module what to do on load (intro_init()) and unload (intro_exit()). Note we put parameters as void, this is because kernel modules are very picky about requiri

```c
#include 
#include 

MODULE_LICENSE("Mine!");

static int intro_init(void) {
    printk(KERN_ALERT "Custom Module Started!\n");
    return 0;
}

static void intro_exit(void) {
    printk(KERN_ALERT "Custom Module Stopped :(\n");
}

module_init(intro_init);
module_exit(intro_exit);
```

### analysis: Compiling

Compiling a Kernel Object can seem a little more complex as we use a Makefile, but it's surprisingly simple: $(MAKE) is a special flag that effectively calls make, but it propagate all same flags that _our_ Makefile was called with. So, for example, if we call Then $(MAKE) will become make -j 8. Essentially, $(MAKE) is make, which compiles the module. The files produced are defined at the top as obj-m. Note that compilation is unique per kernel, which is why the compiling process uses your uniqu

Documented artifact:
obj-m += intro.o
 
all:
	$(MAKE) -C /lib/modules/$(shell uname -r)/build M=$(PWD) modules

### analysis: Compiling (command 2)

Compiling a Kernel Object can seem a little more complex as we use a Makefile, but it's surprisingly simple: $(MAKE) is a special flag that effectively calls make, but it propagate all same flags that _our_ Makefile was called with. So, for example, if we call Then $(MAKE) will become make -j 8. Essentially, $(MAKE) is make, which compiles the module. The files produced are defined at the top as obj-m. Note that compilation is unique per kernel, which is why the compiling process uses your uniqu

```bash
make -j 8
```

### analysis: Using the Kernel Module

Now we've got a ko file compiled, we can add it to the list of active modules: If it's successful, there will be no response. But where did it print to? Remember, the kernel program has no concept of userspace; it does not know you ran it, nor does it bother communicating with userspace. Instead, this code runs in the kernel, and we can check the output using sudo dmesg. Here we grab the last line using tail - as you can see, our printk is called! Now let's unload the module: And there our intro

**Expected:** $ sudo insmod test.ko
...
$ sudo dmesg | tail -n 1
[ 3645.657331] Custom Module Started!
...
$ sudo rmmod test
$ sudo dmesg | tail -n 1
[ 4046.904898] Custom Module Stopped :(

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/kernel/writing-a-char-module/README.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/kernel/writing-a-char-module/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
