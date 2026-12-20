# open mind

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB304CAA6250AEEB`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: pwn/open_mind/open_mind.c
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/open_mind/open_mind.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

gcc -m32 -nostdlib -fno-stack-protector -fno-pie -no-pie -s -Wl,--strip-all -o open_mind open_mind.c

## Concept

gcc -m32 -nostdlib -fno-stack-protector -fno-pie -no-pie -s -Wl,--strip-all -o open_mind open_mind.c

## Objective

Use the documented open mind script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- open mind
- binary_exploitation

## Phases

### analysis: Review the documented script

gcc -m32 -nostdlib -fno-stack-protector -fno-pie -no-pie -s -Wl,--strip-all -o open_mind open_mind.c

**Expected:** The script's inputs and assumptions match the target.

### exploitation: open mind

Run the documented open mind script with challenge-specific values.

```c
/* gcc -m32 -nostdlib -fno-stack-protector -fno-pie -no-pie -s -Wl,--strip-all -o open_mind open_mind.c */

void *__rt_sig_handler = (void *)0;

void main_entry(unsigned int *sp);

void __attribute__((naked)) _start() {
    asm volatile (
        "movl %esp, %eax\n"
        "pushl %eax\n"
        "call main_entry\n"
    );
}

asm(".intel_syntax noprefix\n"
    "custom_gadget:\n"
    "xor ebx, ebx\n"      
    "add edi, 0x104a\n"   
    "inc eax\n"           
    "test eax, eax\n"     
    "mov edx, edx\n"      
    "ret\n"
    ".att_syntax prefix");

static inline int get_code(int code) {
    volatile int a = 0xDE;
    volatile int b = 0xAD;
    return code + (a - b) - 0x31; 
}

static inline int sys_read(int fd, void *buf, unsigned int count) {
    int ret;
    asm volatile ("call *%1" : "=a"(ret) : "m"(__rt_sig_handler), "0"(get_code(3)), "b"(fd), "c"(buf), "d"(count) : "memory");
    return ret;
}

static inline void sys_exit(int status) {
    asm volatile ("call *%1" : : "m"(__rt_sig_handler), "a"(get_code(1)), "b"(status) : "memory");
    while(1);
}

void main_entry(unsigned int *sp) {
    int argc = sp[0];
    char **argv = (char **)(sp + 1);
    char **envp = argv + argc + 1;
    char **ep = envp;
    
    while (*ep) ep++;
    
    unsigned int *auxv = (unsigned int *)(ep + 1);
    while (*auxv != 0) {
        if (*auxv == 0x20) { 
            __rt_sig_handler = (void *)auxv[1];
            break;
        }
        auxv += 2;
    }

    char pid_buf[32];
    sys_read(0, pid_buf, 320);
    
    
    return;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `pwn/open_mind/open_mind.c`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/open_mind/open_mind.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
