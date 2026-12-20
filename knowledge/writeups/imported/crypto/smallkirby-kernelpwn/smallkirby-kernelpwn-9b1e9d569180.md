# CONFIG KALLSYMS ALL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A710FD43BCEDDB6`
> Repository: smallkirby/kernelpwn
> Original path: important_config/KALLSYMS_ALL.md
> Source: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/important_config/KALLSYMS_ALL.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

When you want to know the addr/offset of specific kernel symbol, you would check /proc/kallsyms. This pseudo file reveals you addrs of kernel symbols. This file is originally for pretty print of OOPS message of kernel. To use /proc/kallsyms, kernel config CONFIG_KALLSYMS must be set. However, this file contains only .text symbols (T for global functions, t for internal functions). To make /proc/kallsyms contain all the symbols such as in .data section, you must set CONFIG_KALLSYMS_ALL. CONFIG_KALLSYMS_ALL doesn't have default value, so defaults to N. In short, you can't know the address of symbols in .data section from /proc/kallsyms.

## Concept

When you want to know the addr/offset of specific kernel symbol, you would check /proc/kallsyms. This pseudo file reveals you addrs of kernel symbols. This file is originally for pretty print of OOPS message of kernel. To use /proc/kallsyms, kernel config CONFIG_KALLSYMS must be set. However, this file contains only .text symbols (T for global functions, t for internal functions). To make /proc/kallsyms contain all the symbols such as in .data section, you must set CONFIG_KALLSYMS_ALL. CONFIG_KALLSYMS_ALL doesn't have default value, so defaults to N. In short, you can't know the address of symbols in .data section from /proc/kallsyms.

## Objective

Reproduce the documented solution for CONFIG KALLSYMS ALL and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- example
- example (command 2)
- in case of `modprobe_path
- in case of `modprobe_path` (command 2)

## Tools

gdb, file

## Phases

### analysis: example

When the config is set to y, it looks like below: When the config is not set and defaults to n, it looks like below:

Documented artifact:
/ # cat /proc/kallsyms | grep modprobe
ffffffff810d6d00 t free_modprobe_argv
ffffffff8265ff00 D modprobe_path

### analysis: example (command 2)

When the config is set to y, it looks like below: When the config is not set and defaults to n, it looks like below:

Documented artifact:
/ # cat /proc/kallsyms | grep modprobe
ffffffff8106f3f0 t free_modprobe_argv

### analysis: in case of `modprobe_path`

1. Check the addr of call_usermodehleper_setup() from /proc/kallsyms. CONFIG_KALLSYMS is default to y, so you can get it in most cases. 2. Attach GDB and set a break at call_usemodehelper_setup(). This functions's 1st argument is modprobe_path. 3. Just invoke call_modprobe(). In practice, below command achieves it. 4. Go to GDB and check the 1st argument. In this case, the target address is 0xffffffff81e33b60.

Documented artifact:
/ # cat /proc/kallsyms | grep call_usermodehelper_setup
ffffffff81061cf0 T call_usermodehelper_setup

### analysis: in case of `modprobe_path` (command 2)

1. Check the addr of call_usermodehleper_setup() from /proc/kallsyms. CONFIG_KALLSYMS is default to y, so you can get it in most cases. 2. Attach GDB and set a break at call_usemodehelper_setup(). This functions's 1st argument is modprobe_path. 3. Just invoke call_modprobe(). In practice, below command achieves it. 4. Go to GDB and check the 1st argument. In this case, the target address is 0xffffffff81e33b60.

Documented artifact:
static int call_modprobe(char *module_name, int wait)
{
	struct subprocess_info *info;
	static char *envp[] = {
		"HOME=/",
		"TERM=linux",
		"PATH=/sbin:/usr/sbin:/bin:/usr/bin",
		NULL
	};

	char **argv = kmalloc(sizeof(char *[5]), GFP_KERNEL);
	if (!argv)
		goto out;

	module_name = kstrdup(module_name, GFP_KERNEL);
	if (!module_name)
		goto free_argv;

	argv[0] = modprobe_path;
	argv[1] = "-q";
	argv[2] = "--";
	argv[3] = module_name;	/* check free_modprobe_argv() */
	argv[4] = NULL;

	info = call_usermodehelper_setup(modprobe_path, argv, envp, GFP_KERNEL,
					 NULL, free_modprobe_argv, NULL);
	if (!info)
		goto free_module_name;

	return call_usermodehelper_exec(info, wait | UMH_KILLABLE);

free_module_name:
	kfree(module_name);
free_argv:
	kfree(argv);
out:
	return -ENOMEM;
}

### analysis: in case of `modprobe_path` (command 3)

1. Check the addr of call_usermodehleper_setup() from /proc/kallsyms. CONFIG_KALLSYMS is default to y, so you can get it in most cases. 2. Attach GDB and set a break at call_usemodehelper_setup(). This functions's 1st argument is modprobe_path. 3. Just invoke call_modprobe(). In practice, below command achieves it. 4. Go to GDB and check the 1st argument. In this case, the target address is 0xffffffff81e33b60.

```bash
echo -ne "\xff\xff\xff\xff" > /tmp/nirugiri
chmod +x /tmp/nirugiri
/tmp/nirugiri
```

### analysis: in case of `core_pattern`

1. Check for the address of override_creds() in /proc/kallsyms 2. Set a breakpoint on override_creds function and resume 3. Write a program that crashes and run it 4. Go to GDB and follow the following steps Our GDB should have hit our override_creds breakpoint. We will now run until we exit this function with finish command We will then disassemble at our instruction pointer to look for our pointer to core_pattern

```c
void do_coredump(const kernel_siginfo_t *siginfo) {
	// ...
	old_cred = override_creds(cred);
	ispipe = format_corename(&cn, &cprm, &argv, &argc);
	// ...
}

// NOTE: this function cannot be found in /proc/kallsyms
static int format_corename(struct core_name *cn, struct coredump_params *cprm,
			   size_t **argv, int *argc)
{
	const struct cred *cred = current_cred();
	const char *pat_ptr = core_pattern;
	// ...
}
```

### analysis: in case of `core_pattern` (command 2)

1. Check for the address of override_creds() in /proc/kallsyms 2. Set a breakpoint on override_creds function and resume 3. Write a program that crashes and run it 4. Go to GDB and follow the following steps Our GDB should have hit our override_creds breakpoint. We will now run until we exit this function with finish command We will then disassemble at our instruction pointer to look for our pointer to core_pattern

```bash
/ # grep override_creds /proc/kallsyms
ffffffff81074250 T override_creds
```

### analysis: in case of `core_pattern` (command 3)

1. Check for the address of override_creds() in /proc/kallsyms 2. Set a breakpoint on override_creds function and resume 3. Write a program that crashes and run it 4. Go to GDB and follow the following steps Our GDB should have hit our override_creds breakpoint. We will now run until we exit this function with finish command We will then disassemble at our instruction pointer to look for our pointer to core_pattern

```bash
(gdb) break *0xffffffff81074250
breakpoint 1 also set at pc 0xffffffff81074250.
(gdb) continue
Continuing.
```

## Source

- Repository: `smallkirby/kernelpwn`
- Path: `important_config/KALLSYMS_ALL.md`
- Commit: `bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9`
- URL: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/important_config/KALLSYMS_ALL.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
