# execguard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB5F359D50EA7F1D`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: pwn/execguard/src/execguard.c
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/execguard/src/execguard.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

* execguard.c — CTF challenge source (ORGANIZER ONLY)
 *
 * Seccomp-hardened binary.  The developer blocked execve and execveat
 * to prevent shell spawning, but forgot that read/write/open are still
 * perfectly capable of leaking the flag without ever exec'ing anything.
 *
 * Intended exploit path:
 *   1. Find stack overflow in vuln()  (read 512 → 64-byte buf)
 *   2. NX disabled → shellcode on stack
 *   3. Return to jmp_rsp gadget (fixed address, no PIE) → jmp rsp → shellcode
 *   4. Shellcode writes "flag.txt\0" to bss_shellstr (fixed BSS address)
 *   5. open("flag.txt", O_RDONLY)  — syscall 2, NOT blocked
 *   6. read(fd, buf, 64)           — syscall 0, NOT blocked
 *   7. write(1, buf, n)            — syscall 1, NOT blocked → flag printed!
 *
 * Key insight: blocking exec* doesn't make a binary safe if read/write/open
 * are still permitted and the attacker can run arbitrary she

## Concept

* execguard.c — CTF challenge source (ORGANIZER ONLY)
 *
 * Seccomp-hardened binary.  The developer blocked execve and execveat
 * to prevent shell spawning, but forgot that read/write/open are still
 * perfectly capable of leaking the flag without ever exec'ing anything.
 *
 * Intended exploit path:
 *   1. Find stack overflow in vuln()  (read 512 → 64-byte buf)
 *   2. NX disabled → shellcode on stack
 *   3. Return to jmp_rsp gadget (fixed address, no PIE) → jmp rsp → shellcode
 *   4. Shellcode writes "flag.txt\0" to bss_shellstr (fixed BSS address)
 *   5. open("flag.txt", O_RDONLY)  — syscall 2, NOT blocked
 *   6. read(fd, buf, 64)           — syscall 0, NOT blocked
 *   7. write(1, buf, n)            — syscall 1, NOT blocked → flag printed!
 *
 * Key insight: blocking exec* doesn't make a binary safe if read/write/open
 * are still permitted and the attacker can run arbitrary she

## Objective

Use the documented execguard script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- execguard
- binary_exploitation

## Tools

objdump

## Phases

### analysis: Review the documented script

* execguard.c — CTF challenge source (ORGANIZER ONLY)
 *
 * Seccomp-hardened binary.  The developer blocked execve and execveat
 * to prevent shell spawning, but forgot that read/write/open are still
 * perfectly capable of leaking the flag without ever exec'ing anything.
 *
 * Intended exploit path:
 *   1. Find stack overflow in vuln()  (read 512 → 64-byte buf)
 *   2. NX disabled → shellcode on stack
 *   3. Return to jmp_rsp gadget (fixed address, no PIE) → jmp rsp → shellcode
 *   4. Shellcode writes "flag.txt\0" to bss_shellstr (fixed BSS address)
 *   5. open("flag.txt", O_RDONLY)  — syscall 2, NOT blocked
 *   6. read(fd, buf, 64)           — syscall 0, NOT blocked
 *   7. write(1, buf, n)            — syscall 1, NOT blocked → flag printed!
 *
 * Key insight: blocking exec* doesn't make a binary safe if read/write/open
 * are still permitted and the attacker can run arbitrary she

**Expected:** The script's inputs and assumptions match the target.

### exploitation: execguard

Run the documented execguard script with challenge-specific values.

```c
/*
 * execguard.c — CTF challenge source (ORGANIZER ONLY)
 *
 * Seccomp-hardened binary.  The developer blocked execve and execveat
 * to prevent shell spawning, but forgot that read/write/open are still
 * perfectly capable of leaking the flag without ever exec'ing anything.
 *
 * Intended exploit path:
 *   1. Find stack overflow in vuln()  (read 512 → 64-byte buf)
 *   2. NX disabled → shellcode on stack
 *   3. Return to jmp_rsp gadget (fixed address, no PIE) → jmp rsp → shellcode
 *   4. Shellcode writes "flag.txt\0" to bss_shellstr (fixed BSS address)
 *   5. open("flag.txt", O_RDONLY)  — syscall 2, NOT blocked
 *   6. read(fd, buf, 64)           — syscall 0, NOT blocked
 *   7. write(1, buf, n)            — syscall 1, NOT blocked → flag printed!
 *
 * Key insight: blocking exec* doesn't make a binary safe if read/write/open
 * are still permitted and the attacker can run arbitrary shellcode.
 *
 * Compile:
 *   gcc -fno-stack-protector -no-pie -z execstack -o execguard execguard.c
 *
 * Key addresses after compile:
 *   bss_shellstr   : `nm execguard | grep bss_shellstr`
 *   jmp_rsp_gadget : `objdump -d execguard | grep jmp_rsp`
 */

#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

/* Named BSS symbol at a fixed address (no PIE).
 * Players use it to store "flag.txt\0" for the open() call.
 * 64 bytes total: [0..7] path, [8..63] read buffer.          */
char bss_shellstr[64];

/*
 * Trampoline gadget — intentionally exposed.
 * Jumping here executes `jmp rsp`, transferring control to whatever
 * is on top of the stack (the shellcode placed there by the overflow).
 * Find it via `objdump -d execguard | grep jmp_rsp`.
 */
__attribute__((naked, noinline))
void jmp_rsp_gadget(void) {
    __asm__("jmp *%rsp\n\t"
            "ret\n\t");
}

void setup_seccomp(void) {
    struct sock_filter filter[] = {
        /* load syscall number */
        BPF_STMT(BPF_LD  | BPF_W | BPF_ABS, offsetof(struct seccomp_data, nr)),

        /* block execve (59) */
        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_execve,   0, 1),
        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL_PROCESS),

        /* block execveat (322) */
        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_execveat, 0, 1),
        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL_PROCESS),

        /* allow everything else — open/read/write still work! */
        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_ALLOW),
    };
    struct sock_fprog prog = {
        .len    = (unsigned short)(sizeof filter / sizeof filter[0]),
        .filter = filter,
    };
    prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
    syscall(SYS_seccomp, SECCOMP_SET_MODE_FILTER, 0, &prog);
}

void vuln(void) {
    char buf[64];
    write(1, "Input: ", 7);
    read(0, buf, 512);          /* BUG: 512 bytes → 64-byte buf */
}

int main(void) {
    setvbuf(stdout, NULL, _IONBF, 0);
    write(1, "=== ExecGuard v1 ===\n", 21);
    write(1, "execve: BLOCKED. Nice try.\n", 27);
    setup_seccomp();
    vuln();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `pwn/execguard/src/execguard.c`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/execguard/src/execguard.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
