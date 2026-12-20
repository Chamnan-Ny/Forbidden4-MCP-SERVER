# Bugger re task

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5790E26A9A7F5A9D`
> Repository: justcatthefish/ctf-writeups
> Original path: 2019-04-25-Angstrom2019/re/bugger/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2019-04-25-Angstrom2019/re/bugger/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** 2019 04 25 Angstrom 2019
**Difficulty:** 

## Description

Task description: An anti-debugger... isn't that really just a bugger? Task author: kmh11 Solved in jCTF by disconnect3d & Altair Solved by 32 teams rated as 200 points We started with some static analysis but as the task description suggested it didn't go well, so we went into a more dynamic approach. The bugger binary has some anti-debugging protection. This can be see e.g. via strace (output truncated at // (...)): Later on, it checks for input and when we provide it, it validates the flag: To overcome the ptrace we change its result with a simple gdbscript: And we stopped on read syscall and then dumped the binary via gdb's dump memory command. Then we iterated/improved the gdbscript to get further and further and to understand the binary more and more. Our final gdbscript can be found in the repo. Note that we used pwndbg so it uses some of its commands. It turned out that the logic

## Concept

Task description: An anti-debugger... isn't that really just a bugger? Task author: kmh11 Solved in jCTF by disconnect3d & Altair Solved by 32 teams rated as 200 points We started with some static analysis but as the task description suggested it didn't go well, so we went into a more dynamic approach. The bugger binary has some anti-debugging protection. This can be see e.g. via strace (output truncated at // (...)): Later on, it checks for input and when we provide it, it validates the flag: To overcome the ptrace we change its result with a simple gdbscript: And we stopped on read syscall and then dumped the binary via gdb's dump memory command. Then we iterated/improved the gdbscript to get further and further and to understand the binary more and more. Our final gdbscript can be found in the repo. Note that we used pwndbg so it uses some of its commands. It turned out that the logic

## Objective

Reproduce the documented solution for Bugger re task and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

gdb, strace

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
strace ./bugger
execve("./bugger", ["./bugger"], 0x7fffffffe3d0 /* 28 vars */) = 0
open("/proc/self/exe", O_RDONLY)        = 3
// (...)
ptrace(PTRACE_TRACEME)                  = -1 EPERM (Operation not permitted)
fstat(1, {st_mode=S_IFCHR|0620, st_rdev=makedev(136, 0), ...}) = 0
brk(NULL)                               = 0x7ffff7fff000
brk(0x7ffff8020000)                     = 0x7ffff8020000
write(1, "No debuggers. Idiot.\n", 21No debuggers. Idiot.
)  = 21
--- SIGSEGV {si_signo=SIGSEGV, si_code=SEGV_MAPERR, si_addr=NULL} ---
+++ killed by SIGSEGV (core dumped) +++
Segmentation fault (core dumped)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./bugger
Hey, dude! Please enter the flag: asd
Idiot.
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
catch syscall ptrace
run
# continue to the end of ptrace
continue
set $rax = 0

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
catch syscall ptrace
r
c
set $rax = 0
d 1 2
catch syscall write
d 1 2 3
catch syscall read
# this will stop before the read syscall
c
# this will stop after the read syscall
c
d 1 2 3 4
# here we are in fgets in some IO_getline func from libc
# in the end it is fgets
# we do stepret to come back to the program
stepret
stepret
stepret
stepret
stepret
si
nextcall

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
fd = fopen("/proc/self/exe", "rb)
fseek(fp, 0, SEEK_END)
size = ftell(fp)
fseek(fp, 0, SEEK_SET)
fclose(fp)
some_weird_call_probably_decrypt()

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
define hook-stop
printf "i=%d, success=%d\n", *(int*)($rbp-0x6c), *(int*)($rbp-0x70)
end

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2019-04-25-Angstrom2019/re/bugger/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2019-04-25-Angstrom2019/re/bugger/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
