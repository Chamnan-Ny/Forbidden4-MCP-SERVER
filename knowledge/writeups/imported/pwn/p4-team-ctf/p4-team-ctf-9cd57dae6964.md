# pwn01 (pwn, 34 solved, 160p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-886D56BEDC804CF3`
> Repository: p4-team/ctf
> Original path: 2018-08-18-whitehat/pwn1/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/pwn1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2018 08 18 Whitehat
**Difficulty:** 

## Description

In this task we have a binary to pwn but this task differs slightly from other pwns i a way that it runs under sandbox. You can download all sources for this task here. For sandbox is providen binary and also sources.

## Concept

I didn't reverse full binary because simple vulnerability could be found at the beginning of execution process. in main(): We can bypass their "stack canary" by sending null byte at the posion max small or lower. This is not the first vulnerability that can be triggered when binary runs, but the first one makes some ascii checks - there is a blacklist of bad letters so I choose this vulnerability to exploit because of the convenience. So it's a simple buffer overflow on the stack, also there are no problems with gadgets as long as we want calling syscalls with maximum number of 3 arguments. We have following set of gadgets: This set of gadgets allows us to write ROP without any effort.

## Objective

Reproduce the documented solution for pwn01 (pwn, 34 solved, 160p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerability and exploitation
- Vulnerability and exploitation (command 2)
- Vulnerability and exploitation (command 3)
- Sandbox bypass

## Tools

strings, file

## Phases

### exploitation: Vulnerability and exploitation

I didn't reverse full binary because simple vulnerability could be found at the beginning of execution process. in main(): We can bypass their "stack canary" by sending null byte at the posion max small or lower. This is not the first vulnerability that can be triggered when binary runs, but the first one makes some ascii checks - there is a blacklist of bad letters so I choose this vulnerability to exploit because of the convenience. So it's a simple buffer overflow on the stack, also there are

```c
printf("Oh Hi what do you want %s?? \n\n", my_name);
  while ( 1 )
  {
    show_menu();
    v3 = get_int_from_user();
```

### exploitation: Vulnerability and exploitation (command 2)

I didn't reverse full binary because simple vulnerability could be found at the beginning of execution process. in main(): We can bypass their "stack canary" by sending null byte at the posion max small or lower. This is not the first vulnerability that can be triggered when binary runs, but the first one makes some ascii checks - there is a blacklist of bad letters so I choose this vulnerability to exploit because of the convenience. So it's a simple buffer overflow on the stack, also there are

```c
__int64 get_int_from_user()
{
  char nptr; // [rsp+0h] [rbp-10h]
  int v2; // [rsp+Ch] [rbp-4h]

  big_buffer_overflow(&nptr, 4);
  v2 = atoi(&nptr);
  if ( v2  256 )
    you_touched_rule_exit();
  return (unsigned int)v2;
}
```

### exploitation: Vulnerability and exploitation (command 3)

I didn't reverse full binary because simple vulnerability could be found at the beginning of execution process. in main(): We can bypass their "stack canary" by sending null byte at the posion max small or lower. This is not the first vulnerability that can be triggered when binary runs, but the first one makes some ascii checks - there is a blacklist of bad letters so I choose this vulnerability to exploit because of the convenience. So it's a simple buffer overflow on the stack, also there are

Documented artifact:
__int64 __fastcall big_buffer_overflow(const char *buf, int max_size)
{
  size_t buflen; // rdx
  __int64 result; // rax

  __isoc99_scanf("%s", buf);
  buf[strlen(buf)] = 0;                         // this doesn't make any sense, it changes nothing
  buflen = strlen(buf);
  result = max_size;
  if ( buflen > max_size )                      // Their own stack canary that was written at the source level - not added by the compiler.
    you_touched_rule_exit();
  return result;
}

### exploitation: Sandbox bypass

This sandbox i based on ptrace linux's API. It "hooks" syscalls and checks if its blaclisted. We can get acquainted with the list of syscalls not permitted by reading a file named blacklist.conf We know at this point that flag is placed at /home/gift/flag.txt . It means that the following list of syscalls is blacklisted without any exceptions: It's not all, when you get acquainted with the source code of the sandbox you can see that open and openat are disallowed when their arguments match the c

Documented artifact:
7
56
57
58
59
62
200
234
1
/home/gift/flag.txt

**Expected:** realpath() expands all symbolic links and resolves references to /./,
       /../ and extra '/' characters
...
a@x:/home/gift$ ./test
/home/gift/flag.txt
...
a@x:/home/gift$ rm -f link
a@x:/home/gift$ ./test
/home/gift/link

### exploitation: Sandbox bypass (command 2)

This sandbox i based on ptrace linux's API. It "hooks" syscalls and checks if its blaclisted. We can get acquainted with the list of syscalls not permitted by reading a file named blacklist.conf We know at this point that flag is placed at /home/gift/flag.txt . It means that the following list of syscalls is blacklisted without any exceptions: It's not all, when you get acquainted with the source code of the sandbox you can see that open and openat are disallowed when their arguments match the c

Documented artifact:
poll
fork
vfork
execve
kill
tkill
tgkill

**Expected:** realpath() expands all symbolic links and resolves references to /./,
       /../ and extra '/' characters
...
a@x:/home/gift$ ./test
/home/gift/flag.txt
...
a@x:/home/gift$ rm -f link
a@x:/home/gift$ ./test
/home/gift/link

### exploitation: Sandbox bypass (command 3)

This sandbox i based on ptrace linux's API. It "hooks" syscalls and checks if its blaclisted. We can get acquainted with the list of syscalls not permitted by reading a file named blacklist.conf We know at this point that flag is placed at /home/gift/flag.txt . It means that the following list of syscalls is blacklisted without any exceptions: It's not all, when you get acquainted with the source code of the sandbox you can see that open and openat are disallowed when their arguments match the c

```c
bool fileInBlackList(const string& fname) 
{
    // Simple regular expression matching
	char actualpath[PATH_MAX+1];
	if(realpath(fname.c_str(), actualpath)) {
		gLog.log("Open file: ", false); gLog.log(actualpath);
		for(int i = 0; i < global_black_files.size(); ++i) {
			regex txt_regex(global_black_files[i], regex_constants::basic);
			if(regex_match(actualpath, txt_regex)) {
				return true;
			}
		}
	}
	return false;
}

...

if (sysCall == SYSCALL_OPEN) { // open
	string filePath = getCString(global_child_id, regs.rdi);
	if (fileInBlackList(filePath)) {
		gLog.log("Violation detected: opening file ", false); gLog.log(filePath);
		mKillChild();
		exitCode = EXIT_CODE_VIOLATION;
		break; // do not allow syscall to finish
	}
} else if (sysCall == SYSCALL_OPENAT) { // openat
	int dfd = regs.rdi;
	char actualpath[PATH_MAX+1];
	string fdPath = "/proc/";
	fdPath += to_string(global_child_id);
	fdPath += "/fd/";
	fdPath += to_string(dfd);
	memset(actualpath, 0, sizeof(actualpath));
	if (-1 != readlink(fdPath.c_str(), actualpath, sizeof(actualpath))) {
		string path = actualpath;
		path += "/";
		path += getCString(global_child_id, regs.rsi);
		if (fileInBlackList(path)) {
			gLog.log("Violation detected: opening file ", false); gLog.log(path);
			mKillChild();
			exitCode = EXIT_CODE_VIOLATION;
			break; // do not allow syscall to finish
		}
	} else {
		// false dfd
	}
}
```

**Expected:** realpath() expands all symbolic links and resolves references to /./,
       /../ and extra '/' characters
...
a@x:/home/gift$ ./test
/home/gift/flag.txt
...
a@x:/home/gift$ rm -f link
a@x:/home/gift$ ./test
/home/gift/link

## Source

- Repository: `p4-team/ctf`
- Path: `2018-08-18-whitehat/pwn1/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/pwn1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
