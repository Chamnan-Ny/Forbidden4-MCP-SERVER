# CONFIG STATIC USERMODEHELPER

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2102918D66E92CC9`
> Repository: smallkirby/kernelpwn
> Original path: important_config/STATIC_USERMODEHELPER.md
> Source: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/important_config/STATIC_USERMODEHELPER.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

If this config is set, call_usermodehelper_setup() uses constant value as a helper binary name. If not set, the function uses 1st argument as a helper binary.

## Concept

If this config is set, call_usermodehelper_setup() uses constant value as a helper binary name. If not set, the function uses 1st argument as a helper binary.

## Objective

Reproduce the documented solution for CONFIG STATIC USERMODEHELPER and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Principle / Code
- Principle / Code (command 2)
- how to check if enabled
- how to check if enabled (command 2)

## Tools

gdb, file

## Phases

### analysis: Principle / Code

This function is called from call_modprobe() at /kernel/kmod.c. In the same file, modprobe_path is defined. The functions calls call_usermodehelper_setup() to make a struct subprocess_info of helper binary. Here, path is set as 1st argument if STATIC_USERMODEHELPER is not set. If set, this function ignore the 1st argument and uses CONFIG_USERMODEHELPER_PATH, which is specified by the user on build-time.

Documented artifact:
char modprobe_path[KMOD_PATH_LEN] = CONFIG_MODPROBE_PATH;

static int call_modprobe(char *module_name, int wait)
{
	struct subprocess_info *info;
  ...
	argv[0] = modprobe_path;
  ...

	info = call_usermodehelper_setup(modprobe_path, argv, envp, GFP_KERNEL,
					 NULL, free_modprobe_argv, NULL);
  ...
	return call_usermodehelper_exec(info, wait | UMH_KILLABLE);
  ...
}

### analysis: Principle / Code (command 2)

This function is called from call_modprobe() at /kernel/kmod.c. In the same file, modprobe_path is defined. The functions calls call_usermodehelper_setup() to make a struct subprocess_info of helper binary. Here, path is set as 1st argument if STATIC_USERMODEHELPER is not set. If set, this function ignore the 1st argument and uses CONFIG_USERMODEHELPER_PATH, which is specified by the user on build-time.

Documented artifact:
struct subprocess_info *call_usermodehelper_setup(const char *path, char **argv,
		char **envp, gfp_t gfp_mask,
		int (*init)(struct subprocess_info *info, struct cred *new),
		void (*cleanup)(struct subprocess_info *info),
		void *data)
{
	struct subprocess_info *sub_info;
	sub_info = kzalloc(sizeof(struct subprocess_info), gfp_mask);
  ...

#ifdef CONFIG_STATIC_USERMODEHELPER
	sub_info->path = CONFIG_STATIC_USERMODEHELPER_PATH;
#else
	sub_info->path = path;
#endif
  ...
	return sub_info;
}
EXPORT_SYMBOL(call_usermodehelper_setup);

### analysis: how to check if enabled

1. Check the addr of call_usermodehelper_setup() from /proc/kallsyms. 2. Go to GDB and set a break at call_usermodehelper_setup(). 3. Invoke it. 4. Go to GDB and disass the function. If the config is NOT set, the function looks like below: If the config is set, it looks like below: You have to focus on how $rdi is used. The important difference is at of the latter. It mov a value without saving original value of $rdi. It ignore the 1st argument. You can easily know that STATIC_USERMODEHELPER is

Documented artifact:
/ # cat /proc/kallsyms | grep call_usermodehelper_setup
ffffffff810c8c80 T call_usermodehelper_setup
ffffffff82458118 r __ksymtab_call_usermodehelper_setup
ffffffff82477e3d r __kstrtab_call_usermodehelper_setup
ffffffff8247c3c4 r __kstrtabns_call_usermodehelper_setup

### analysis: how to check if enabled (command 2)

1. Check the addr of call_usermodehelper_setup() from /proc/kallsyms. 2. Go to GDB and set a break at call_usermodehelper_setup(). 3. Invoke it. 4. Go to GDB and disass the function. If the config is NOT set, the function looks like below: If the config is set, it looks like below: You have to focus on how $rdi is used. The important difference is at of the latter. It mov a value without saving original value of $rdi. It ignore the 1st argument. You can easily know that STATIC_USERMODEHELPER is

Documented artifact:
hb *0xffffffff810c8c80

### analysis: how to check if enabled (command 3)

1. Check the addr of call_usermodehelper_setup() from /proc/kallsyms. 2. Go to GDB and set a break at call_usermodehelper_setup(). 3. Invoke it. 4. Go to GDB and disass the function. If the config is NOT set, the function looks like below: If the config is set, it looks like below: You have to focus on how $rdi is used. The important difference is at of the latter. It mov a value without saving original value of $rdi. It ignore the 1st argument. You can easily know that STATIC_USERMODEHELPER is

```bash
echo -ne "\xff\xff\xff\xff" > /tmp/nirugiri
chmod +x /tmp/nirugiri
/tmp/nirugiri
```

## Source

- Repository: `smallkirby/kernelpwn`
- Path: `important_config/STATIC_USERMODEHELPER.md`
- Commit: `bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9`
- URL: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/important_config/STATIC_USERMODEHELPER.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
