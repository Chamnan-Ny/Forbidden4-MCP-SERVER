# sandbox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63C8B8100619CF3B`
> Repository: p4-team/ctf
> Original path: 2016-03-12-0ctf/sandbox/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/sandbox/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** 2016 03 12 0 CTF
**Difficulty:** 

## Description

Escape from this broken sandbox notice: You have to solve the warmup task first. And try to get the flag at /home/sandbox/flag We were given small Linux binary: Based on task title and description we suspect that Warmup challenge solved previously may be part of this tasks. We verify this by run Warmup exploit against new server. As expected, exploit successfully retrieved flag from */home/warmup/flag* file. The same exploit however fails to retrieve */root/home/sandbox/flag*. We suspect that in order to solve the tasks, we need to bypass sandbox implemented by the provided binary.

## Concept

We used Radare2 to disassemble the binary. The binary implements simple sandbox that inspects syscalls from monitored binary using ptrace. This functionality is implemented by subroutine 0x00400b50. Syscall inspection is as follows: The monitored process is allowed to execute: SYS32_open, with additional check described below SYS32_exit SYS32_read SYS32_write SYS32_close SYS32_alarm SYS32_mmap SYS32_mprotect The additional check for *SYS32_open* is implemented by subroutine 0x00400aa0: We discovered potential issue with the above, where results of *realpath* subroutine may change depending on process. Typical example is accessing /proc/self that links to different location depending on PID o

## Objective

Reproduce the documented solution for sandbox and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sandbox (pwn, 5p)
- Sandbox Analysis
- Sandbox Analysis (command 2)
- Bypass Approach

## Tools

file, radare2

## Phases

### analysis: Sandbox (pwn, 5p)

Escape from this broken sandbox notice: You have to solve the warmup task first. And try to get the flag at /home/sandbox/flag We were given small Linux binary: Based on task title and description we suspect that Warmup challenge solved previously may be part of this tasks. We verify this by run Warmup exploit against new server. As expected, exploit successfully retrieved flag from */home/warmup/flag* file. The same exploit however fails to retrieve */root/home/sandbox/flag*. We suspect that in

Documented artifact:
sandbox: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.24, BuildID[sha1]=d833f31d8d8592636906d44b40da9bcdbc0d686b, stripped

### analysis: Sandbox Analysis

We used Radare2 to disassemble the binary. The binary implements simple sandbox that inspects syscalls from monitored binary using ptrace. This functionality is implemented by subroutine 0x00400b50. Syscall inspection is as follows: The monitored process is allowed to execute: SYS32_open, with additional check described below SYS32_exit SYS32_read SYS32_write SYS32_close SYS32_alarm SYS32_mmap SYS32_mprotect The additional check for *SYS32_open* is implemented by subroutine 0x00400aa0: We discov

Documented artifact:
|           0x00400c3e      488d742410     lea rsi, [rsp + 0x10]       ; struct user ctx
|           0x00400c43      89df           mov edi, ebx
|           0x00400c45      e876010000     call fcn.ptrace_getregs
|           0x00400c4a      488b84248800.  mov rax, qword [rsp + 0x88] ; ctx.regs.orig_rax
|           0x00400c52      4883f805       cmp rax, 5                  ; = SYS32_open
|       ,=< 0x00400c56      7466           je 0x400cbe                 ; additional logic
|       |   0x00400c58      4883f801       cmp rax, 1                  ; = SYS32_exit
|      ,==< 0x00400c5c      7467           je 0x400cc5                 ; allow
|      ||   0x00400c5e      488d50fd       lea rdx, [rax - 3]
|      ||   0x00400c62      4883fa01       cmp rdx, 1                  ; in (SYS32_read, SYS32_write)
|     ,===< 0x00400c66      765d           jbe 0x400cc5                ; allow
|     |||   0x00400c68      4883f806       cmp rax, 6                  ; = SYS32_close
|

### analysis: Sandbox Analysis (command 2)

We used Radare2 to disassemble the binary. The binary implements simple sandbox that inspects syscalls from monitored binary using ptrace. This functionality is implemented by subroutine 0x00400b50. Syscall inspection is as follows: The monitored process is allowed to execute: SYS32_open, with additional check described below SYS32_exit SYS32_read SYS32_write SYS32_close SYS32_alarm SYS32_mmap SYS32_mprotect The additional check for *SYS32_open* is implemented by subroutine 0x00400aa0: We discov

Documented artifact:
/ (fcn) fcn.sandbox_inspect_open 176
|           ; CALL XREF from 0x00400cc0 (fcn.sandbox_inspect_open)
|           0x00400aa0      53             push rbx
|           0x00400aa1      89fb           mov ebx, edi
|           0x00400aa3      4881ec001100.  sub rsp, 0x1100
|           0x00400aaa      488d742410     lea rsi, [rsp + 0x10]       ; struct user ctx
|           0x00400aaf      64488b042528.  mov rax, qword fs:[0x28]
|           0x00400ab8      48898424f810.  mov qword [rsp + 0x10f8], rax
|           0x00400ac0      31c0           xor eax, eax
|           0x00400ac2      e8f9020000     call fcn.ptrace_getregs
|           0x00400ac7      488b742438     mov rsi, qword [rsp + 0x38] ; ctx.regs.rbx
|           0x00400acc      488d9424f000.  lea rdx, [rsp + 0xf0]
|           0x00400ad4      4531c0         xor r8d, r8d
|           0x00400ad7      b900100000     mov ecx, 0x1000
|           0x00400adc      89df           mov edi, ebx
|           0x00400ade      e88

### exploitation: Bypass Approach

We spent some time experimenting with different pathnames that may be interpreted differently for different processes. Finally we decided to use following pathname: The above pathname: points to root directory when referred by monitored process and does not exists when referred by sandbox process, allowing for syscall to continue without modification. As we don't know PID of monitored process, we will attempt to bruteforce this PID from within our exploit.

```bash
/proc/self/task/[MONITORED_PROCESS_PID]/root
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-12-0ctf/sandbox/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/sandbox/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
