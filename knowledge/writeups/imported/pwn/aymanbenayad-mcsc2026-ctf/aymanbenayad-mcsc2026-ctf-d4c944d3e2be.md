# real confession

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1403E72FECFACD5`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: pwn/RealConfession/real_confession.c
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/RealConfession/real_confession.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

* real_confession.c
 *
 * Force vuln() stack frame to reserve exactly 0x60 bytes so:
 * forbidden bytes at rbp - 0x60
 * buf at rbp - 0x40 (64 bytes below rbp)
 *
 * Compile:
 * gcc real_confession.c -o real_confession -fno-stack-protector -no-pie -O0 -fno-omit-frame-pointer && strip real_confession

## Concept

* real_confession.c
 *
 * Force vuln() stack frame to reserve exactly 0x60 bytes so:
 * forbidden bytes at rbp - 0x60
 * buf at rbp - 0x40 (64 bytes below rbp)
 *
 * Compile:
 * gcc real_confession.c -o real_confession -fno-stack-protector -no-pie -O0 -fno-omit-frame-pointer && strip real_confession

## Objective

Use the documented real confession script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- real confession
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

* real_confession.c
 *
 * Force vuln() stack frame to reserve exactly 0x60 bytes so:
 * forbidden bytes at rbp - 0x60
 * buf at rbp - 0x40 (64 bytes below rbp)
 *
 * Compile:
 * gcc real_confession.c -o real_confession -fno-stack-protector -no-pie -O0 -fno-omit-frame-pointer && strip real_confession

**Expected:** The script's inputs and assumptions match the target.

### exploitation: real confession

Run the documented real confession script with challenge-specific values.

```c
/*
 * real_confession.c
 *
 * Force vuln() stack frame to reserve exactly 0x60 bytes so:
 * forbidden bytes at rbp - 0x60
 * buf at rbp - 0x40 (64 bytes below rbp)
 *
 * Compile:
 * gcc real_confession.c -o real_confession -fno-stack-protector -no-pie -O0 -fno-omit-frame-pointer && strip real_confession
 */

#include 
#include 
#include 
#include 
#include 

asm(
".global pop_rdi_rsi_gadget\n"
"pop_rdi_rsi_gadget:\n"
"    pop %rdi\n"
"    pop %rsi\n"
"    ret\n"
);

asm(
".global pop_rsi_gadget\n"
"pop_rsi_gadget:\n"
"    pop %rsi\n"
"    ret\n"
);
asm(
".global pop_rdi_gadget\n"
"pop_rdi_gadget:\n"
"    pop %rdi\n"
"    ret\n"
);

/* xchg rsp, rbp; ret - useful to swap stack and base pointers */
asm(
".global xchg_rsp_rbp_gadget\n"
"xchg_rsp_rbp_gadget:\n"
"    xchg %rsp, %rbp\n"
"    ret\n"
);

asm(
".global pop_rcx_add_rcx_ebp\n"
"pop_rcx_add_rcx_ebp:\n"
"    pop %rcx\n"
"    addb %bpl, (%rcx)\n"
"    ret\n"
);

/* forbidden bytes in file-scope so they do NOT affect stack layout */
const unsigned char forbidden_global[1] = {0xca};

/* forward declarations (so asm can call these symbols) */
void debug_print(void *buf_addr);
void check_forbidden(ssize_t n, char *buf);
void winner(int a, int b);

void test_function() {
    write(1, "Test function called.\n", 22);
}
/* debug printer called from vuln (we pass values from vuln) */
void debug_print(void *buf_addr) {
        
    write(1, "We tried to patch the things but l34ks n3v3r li3s : 0x", 54);
    fflush(stdout);
    unsigned long val = (unsigned long)(buf_addr + 88);
    char hex_buf[17];
    hex_buf[16] = '\n';
    for (int i = 15; i >= 0; i--) {
        int nibble = val & 0xf;
        hex_buf[i] = (nibble >= 4;
    }
    write(1, hex_buf, 17);
}

/* check_forbidden: runs in normal C frame, checks bytes */
void check_forbidden(ssize_t n, char *buf) {
    size_t i, j;
    for (i = 0; i  0) {
                        idx_str[k--] = '0' + (temp_i % 10);
                        temp_i /= 10;
                    }
                }
                write(1, &idx_str[k + 1], 19 - k);
                write(1, ": 0x", 4);
                char hex_char[3];
                int b = (unsigned char)buf[i];
                int n1 = (b >> 4) & 0xf;
                int n2 = b & 0xf;
                hex_char[0] = (n1  0) {
            write(1, buffer, bytes_read);
        }
        close(fd);
        
    } else {
        write(1, "Incorrect parameters. Try again.\n", 33);
    }
    return;
    
}

/* vuln in assembly: explicit prologue that reserves exactly 0x60 bytes.
 *
 * Prologue (forced):
 * push rbp
 * mov  rbp, rsp
 * sub  rsp, 0x60
 *
 * Stores forbidden bytes at rbp-0x60
 * buf at rbp-0x40 (64 bytes)
 * read(0, buf, 80)
 * calls debug_print(buf, forbidden, rbp, rsp)
 * calls check_forbidden(n, buf)
 */
asm(
".text\n"
".global vuln\n"
"vuln:\n"
"    pushq %rbp\n"
"    movq  %rsp, %rbp\n"
"    subq  $0x70, %rsp\n"            /* reserve 112 bytes */ "\n"

"    movabsq $0x000041afbeadde78, %rax\n"  /* forbidden bytes */ "\n"
"    movq %rax, -0x70(%rbp)\n" 

"    leaq -0x58(%rbp), %rdi\n"       /* buf (1st arg) */ "\n"
"    callq debug_print\n"

"    /* write syscall to print a message before reading */\n"
"    movq $1, %rdi\n"               /* fd = stdout (1) */ "\n"
"    leaq message(%rip), %rsi\n"    /* buf = address of message */ "\n"
"    movq $len_message, %rdx\n"     /* count = length of message */ "\n"
"    callq write\n"

"    /* read syscall */\n"
"    xorq %rdi, %rdi\n"             /* fd = 0 */ "\n"
"    leaq -0x58(%rbp), %rsi\n"        /* buf pointer */ "\n"
"    movq $100, %rdx\n" 
"    callq read\n"

"    movq %rax, %rdi\n"              /* n (bytes read) */ "\n"
"    leaq -0x58(%rbp), %rsi\n"       /* buf pointer */ "\n"
"    callq check_forbidden\n"

"    addq $0x70, %rsp\n"
"    popq %rbp\n"
"    retq\n"

"message:\n"
"    .ascii \"Enter Your feeling, dont panic, no one will see what you wrote : \\n\"\n"
"len_message = . - message\n"
);

/* forward declaration for vuln */
void vuln(void);

/* main simply calls vuln */
int main(void) {
    vuln();
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `pwn/RealConfession/real_confession.c`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/pwn/RealConfession/real_confession.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
