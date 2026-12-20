# Sandbox Compat (pwn 420p, 5 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49FA539BF697DE26`
> Repository: p4-team/ctf
> Original path: 2018-06-23-google-ctf/sandbox_compat/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/sandbox_compat/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** 2018 06 23 Google CTF
**Difficulty:** 

## Description

We start by inspecting main function from the provided source code that nicely represents overall structure of the application: Now, we can examine each of the steps.

## Concept

We start by inspecting main function from the provided source code that nicely represents overall structure of the application: Now, we can examine each of the steps.

## Objective

Reproduce the documented solution for Sandbox Compat (pwn 420p, 5 solved) and recover the flag.

## Prerequisites

- The subroutine setup_userland starts by configuring the local descriptor table (LDT): The local descriptor table is a data structure used by x86-family to define memory areas available for the program. When modify_ldt is called, the Linux kernel validates the passed structure and creates new descriptor table for our process. By loading the corresponding segment selector into CS segment register, t

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sandbox Details
- Userland Setup
- Userland Setup (command 2)
- Userland Setup (command 3)

## Tools

netcat, file

## Phases

### analysis: Sandbox Details

We start by inspecting main function from the provided source code that nicely represents overall structure of the application: Now, we can examine each of the steps.

Documented artifact:
int main(void)
{
  ...

  setup_userland();
  setup_kernelland();
  check_proc_maps(1);
  install_seccomp();

  go();

  return 0;
}

### analysis: Userland Setup

The subroutine setup_userland starts by configuring the local descriptor table (LDT): The local descriptor table is a data structure used by x86-family to define memory areas available for the program. When modify_ldt is called, the Linux kernel validates the passed structure and creates new descriptor table for our process. By loading the corresponding segment selector into CS segment register, the processor is be able to execute 32-bit code within our 64-bit process. The value of segment selec

Documented artifact:
struct user_desc desc;
  ...

  memset(&desc, 0, sizeof(desc));
  desc.entry_number = 1;
  desc.base_addr = 0;
  desc.limit = (1L << 32) - 1;
  desc.seg_32bit = 1;
  desc.contents = 2;                            /* MODIFY_LDT_CONTENTS_CODE */
  desc.read_exec_only = 0;
  desc.limit_in_pages = 1;
  desc.seg_not_present = 0;
  desc.useable = 1;

### analysis: Userland Setup (command 2)

The subroutine setup_userland starts by configuring the local descriptor table (LDT): The local descriptor table is a data structure used by x86-family to define memory areas available for the program. When modify_ldt is called, the Linux kernel validates the passed structure and creates new descriptor table for our process. By loading the corresponding segment selector into CS segment register, the processor is be able to execute 32-bit code within our 64-bit process. The value of segment selec

Documented artifact:
if (modify_ldt(1, &desc, sizeof(desc)) != 0)
    err(1, "failed to setup 32-bit segment");

### analysis: Userland Setup (command 3)

The subroutine setup_userland starts by configuring the local descriptor table (LDT): The local descriptor table is a data structure used by x86-family to define memory areas available for the program. When modify_ldt is called, the Linux kernel validates the passed structure and creates new descriptor table for our process. By loading the corresponding segment selector into CS segment register, the processor is be able to execute 32-bit code within our 64-bit process. The value of segment selec

Documented artifact:
struct selector {
    unsinged int  requested_privilege_level:2;  /* 3 is used by used mode in Linux */
    unsinged int  table:1;                      /* 1 for LDT, 0 for GDT */
    unsinged int  entry_number:13;
};

### analysis: Kernelland Setup

The subroutine setup_kernelland allocates single page to store kernelland entry code directly following user-mode trampoline. It also allocates single page for kernel stack at non-fixed address: However this issue is not explotaible: I'm pretty sure that Linux kernel would not allocate such page in low memory at this point of process execution, Even if such allocation would happen, the application will detect it later in check_proc_maps as will be describe bellow. The kernel code directly follow

Documented artifact:
flags = MAP_PRIVATE | MAP_ANONYMOUS;
  stack = mmap(NULL, STACK_SIZE, PROT_READ | PROT_WRITE, flags, -1, 0);
  if (stack == MAP_FAILED)
    err(1, "mmap");

### analysis: Kernelland Setup (command 2)

The subroutine setup_kernelland allocates single page to store kernelland entry code directly following user-mode trampoline. It also allocates single page for kernel stack at non-fixed address: However this issue is not explotaible: I'm pretty sure that Linux kernel would not allocate such page in low memory at this point of process execution, Even if such allocation would happen, the application will detect it later in check_proc_maps as will be describe bellow. The kernel code directly follow

Documented artifact:
BITS    64

        ...

        mov     rax, fs
        test    rax, rax
        jnz     bad
        mov     rax, gs
        test    rax, rax
        jnz     bad

        ;; save rsp into rbx
        mov     rbx, rsp

        ;; setup stack
        mov     rsp, 0xdeadbeefdeaddead         /* replaced with top of the stack */
        push    rbx

        ;; call kernel function
        mov     rax, 0xdeadbeefdeadc0de         /* replaced with address of `kernel` subroutine */
        call    rax

        ;; restore rsp back to rbx
        pop     rbx
        mov     rsp, rbx

        ;; trampoline to 32-bit code (segment selector 0xf)
        ;; 0xfffffff5: ret gadget
        mov     rcx, 0xffffffff5
        push    rcx
        retf

bad:
        ud2

### analysis: SECCOMP Installation

The subroutine install_seccomp configures limit for creation of new processes: Next, it installs SECCOMP filter: To examine actual SECCOMP rules, I simply run the provided binary with seccomp analysis tool by david942j as follows: The important observation here is that instruction_pointer reliably prevents any syscalls from code executing in low 4 GBytes.

Documented artifact:
struct rlimit limit;
  if (getrlimit(RLIMIT_NPROC, &limit) != 0)
    err(1, "getrlimit");

  limit.rlim_cur = 0;
  if (setrlimit(RLIMIT_NPROC, &limit) != 0)
    err(1, "setrlimit");

### analysis: SECCOMP Installation (command 2)

The subroutine install_seccomp configures limit for creation of new processes: Next, it installs SECCOMP filter: To examine actual SECCOMP rules, I simply run the provided binary with seccomp analysis tool by david942j as follows: The important observation here is that instruction_pointer reliably prevents any syscalls from code executing in low 4 GBytes.

Documented artifact:
if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) != 0)
    err(1, "prctl(NO_NEW_PRIVS)");

  if (prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, &prog) != 0)
    err(1, "prctl(SECCOMP)");

### analysis: SECCOMP Installation (command 3)

The subroutine install_seccomp configures limit for creation of new processes: Next, it installs SECCOMP filter: To examine actual SECCOMP rules, I simply run the provided binary with seccomp analysis tool by david942j as follows: The important observation here is that instruction_pointer reliably prevents any syscalls from code executing in low 4 GBytes.

Documented artifact:
$ seccomp-tools dump ./sandbox
beef0000-bef00000 rw-p 00000000 00:00 0
dead0000-dead1000 r-xp 00000000 00:00 0
fffff000-100001000 r-xp 00000000 00:00 0
 line  CODE  JT   JF      K
=================================
 0000: 0x20 0x00 0x00 0x0000000c  A = instruction_pointer >> 32
 0001: 0x15 0x00 0x01 0x00000000  if (A != 0x0) goto 0003
 0002: 0x06 0x00 0x00 0x00000000  return KILL
 0003: 0x20 0x00 0x00 0x00000000  A = sys_number
 0004: 0x15 0x00 0x01 0x00000000  if (A != read) goto 0006
 0005: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0006: 0x15 0x00 0x01 0x00000001  if (A != write) goto 0008
 0007: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0008: 0x15 0x00 0x01 0x00000002  if (A != open) goto 0010
 0009: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0010: 0x15 0x00 0x01 0x00000003  if (A != close) goto 0012
 0011: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0012: 0x15 0x00 0x01 0x0000000a  if (A != mprotect) goto 0014
 0013: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0014: 0x15 0x00 0x01 0x000000e7  if (A != exit_group) goto 0016
 0015: 0x06 0x00 0x00 0x7fff0000  return ALLOW
 0016: 0x06 0x00 0x00 0x00000000  return

### analysis: Starting User Code

The subroutine go reads up to 4 KBytes of input into temporary buffer. Next it calls copy_user_code subrountine and finally transfers control to userland: The called copy_user_code ensures that userland code cannot contain any of the following bytes: In case CS segment register could be somehow loaded by user code, e.g. due to potential validation bugs, by using less-known or undocumented instructions or via self-modifying code, we could bypass restrictions on NR_open and NR_mprotect that are im

Documented artifact:
asm volatile (
      "movq     %0, %%rax\n"
      "shlq     $32, %%rax\n"
      "movq     %1, %%rbx\n"
      "orq      %%rbx, %%rax\n"
      "push     %%rax\n"
      "retf\n"
      /* never reached */
      "int $3\n"

      :: "i"(0xf), /* ldt code segment selector. index: 1, table: 1, rpl: 3 */
         "i"(USER_CODE)
      : "rax", "rbx"
                );

**Expected:** static struct opcode { char *name; char opcode; } opcodes[] = {
  { "iret",          0xcf },
  { "far jmp",       0xea },
  { "far call",      0x9a },
  { "far ret",       0xca },
  { "far ret",       0xcb },
  { "far jmp/call",  0xff },
  { NULL,            0x00 },
};

### analysis: Starting User Code (command 2)

The subroutine go reads up to 4 KBytes of input into temporary buffer. Next it calls copy_user_code subrountine and finally transfers control to userland: The called copy_user_code ensures that userland code cannot contain any of the following bytes: In case CS segment register could be somehow loaded by user code, e.g. due to potential validation bugs, by using less-known or undocumented instructions or via self-modifying code, we could bypass restrictions on NR_open and NR_mprotect that are im

Documented artifact:
if (mprotect(USER_CODE, PAGE_SIZE, PROT_READ | PROT_EXEC) != 0)
    err(1, "mprotect");

**Expected:** static struct opcode { char *name; char opcode; } opcodes[] = {
  { "iret",          0xcf },
  { "far jmp",       0xea },
  { "far call",      0x9a },
  { "far ret",       0xca },
  { "far ret",       0xcb },
  { "far jmp/call",  0xff },
  { NULL,            0x00 },
};

### exploitation: Exploitation

I identified only one issue during code review, where the flags register is not sanitized during transistion from userland to kernelland. The potential exploitation scenario is setting direction flag (DF) in order to change semantics of some *string instructions* during kernelland execution. Searching for rep prefix in provided binary gives interesting fragment from path_ok subroutine: The passed pathname buffer is allocated on op_open stack frame. With direction flag set, the rep movs code decr

Documented artifact:
0000000000001340 :
    ...
    1376:       f3 48 a5                rep movs QWORD PTR es:[rdi],QWORD PTR ds:[rsi]

**Expected:** return address.

## Source

- Repository: `p4-team/ctf`
- Path: `2018-06-23-google-ctf/sandbox_compat/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/sandbox_compat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
