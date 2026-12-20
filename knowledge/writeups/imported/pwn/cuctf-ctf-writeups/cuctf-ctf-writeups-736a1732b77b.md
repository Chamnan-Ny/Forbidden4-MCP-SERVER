# state-change

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6CEFCC60E516E66F`
> Repository: CUCTF/ctf-writeups
> Original path: lactf-2025/pwn/state-change/README.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/lactf-2025/pwn/state-change/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Lactf 2025
**Difficulty:** 

## Description

This challenge provides a Linux CLI program with a stack buffer overflow vulnerability that allows the user to pivot the stack and execute functions within the program. Artifacts: chall/chall: vulnerable executable program provided by challenge authors chall/chall.c: vulnerable program source code provided by challenge authors solve.py: exploit script that interacts with and exploits the vulnerable executable

## Concept

The chall program contains a stack buffer overflow vulnerability in the vuln function:

## Objective

Reproduce the documented solution for state-change and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Context
- Context (command 2)
- Vulnerability
- Exploitation

## Tools

checksec, file

## Phases

### analysis: Context

The challenge has a provided domain and port, but it can also run locally using the provided chall executable. When the program is run, it prints out a message and prompts the user to enter text then exits after receiving it.

```bash
./chall/chall
Hey there, I'm deaddad, Who are you?
hello
```

### analysis: Context (command 2)

The challenge has a provided domain and port, but it can also run locally using the provided chall executable. When the program is run, it prints out a message and prompts the user to enter text then exits after receiving it.

```bash
file chall/chall
chall/chall: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e97da1b49704007fe128c866fdae32b24b38fefd, for GNU/Linux 3.2.0, not stripped

checksec chall/chall
[*] '/chall/chall'
    Arch:       amd64-64-little
    RELRO:      Full RELRO
    Stack:      No canary found
    NX:         NX enabled
    PIE:        No PIE (0x400000)
    SHSTK:      Enabled
    IBT:        Enabled
    Stripped:   No

cat chall/chall.c

void win() {
    char filebuf[64];
    strcpy(filebuf, "./flag.txt");
    FILE* flagfile = fopen("flag.txt", "r");

    /* ********** ********** */
    // Note this condition in win()
    if(state != 0xf1eeee2d) {
        puts("\ntoo ded to gib you the flag");
        exit(1);
    }
    /* ********** ********** */

    if (flagfile == NULL) {
        puts(errorMsg);
    } else {
        char buf[256];
        fgets(buf, 256, flagfile);
        buf[strcspn(buf, "\n")] = '\0';
        puts("Here's the flag: ");
        puts(buf);
    }
}

...

int main(){

    state = 0xdeaddead;
    strcpy(errorMsg, "Couldn't read flag file. Either create a test flag.txt locally and try connecting to the server to run instead.");

    setbuf(stdin, 0);
        setbuf(stdout, 0);

    vuln();

    return 0;
}
```

### analysis: Vulnerability

The chall program contains a stack buffer overflow vulnerability in the vuln function:

Documented artifact:
void vuln(){
    char local_buf[0x20];
    puts("Hey there, I'm deaddead. Who are you?");
    fgets(local_buf, 0x30, stdin);
}

### exploitation: Exploitation

Exploit overview: the exploit uses a local stack buffer to first pivot the stack to another location and then overwrite the data on the stack. Exploit mitigation considerations: Stack canary disabled: stack canaries being disabled means that we can overwrite the return addresses on the stack and manipulate program execution flow. PIE disabled: the addresses of executable instructions are fixed for every run and can be known before execution which allows the attacker to easily redirect the progra

Documented artifact:

00000000004012b5 :
  4012b5:	f3 0f 1e fa          	endbr64 
  4012b9:	55                   	push   %rbp
  4012ba:	48 89 e5             	mov    %rsp,%rbp
  4012bd:	48 83 ec 20          	sub    $0x20,%rsp
  4012c1:	48 8d 05 80 0d 00 00 	lea    0xd80(%rip),%rax        # 402048 
  4012c8:	48 89 c7             	mov    %rax,%rdi
  4012cb:	e8 c0 fd ff ff       	call   401090 
  4012d0:	48 8b 15 59 2d 00 00 	mov    0x2d59(%rip),%rdx        # 404030 
  4012d7:	48 8d 45 e0          	lea    -0x20(%rbp),%rax
  4012db:	be 30 00 00 00       	mov    $0x30,%esi
  4012e0:	48 89 c7             	mov    %rax,%rdi
  4012e3:	e8 d8 fd ff ff       	call   4010c0 
  4012e8:	90                   	nop
  4012e9:	c9                   	leave  
  4012ea:	c3                   	ret

**Expected:** [A]vuln():	   -> [B]first send: ->  [C]second send: 
+------------+    +------------+     +------------+
| local_buf  |    |    0x20    |     | 0xf1eeee2d |
|  [0x20]    |    |random bytes|     |            |
|            |    |            |     |            |
+------------+    +------------+     +------------+
| saved old  |    |   state    |     |     8      |
|     ebp    |    |  address   |     |random bytes|    
|            |    |   + 0x20   |     |            |
+------------+    +------------+     +------------+
|   return   |    |   vuln()   |     |   win()    |
|  address   |    |  address   |     |  address   |
+------------+    +------------+     +------------+

### analysis: Remediation

To patch the vulnerability, the call to fgets should be called with the correct number of bytes so that only the number of bytes allocated for the buffer are how much is read in. Mitigations such as stack canaries and PIE would make the exploit more challenging. A stack canary would have prevented the overwrite of return addresses and manipulating control flow, and PIE would have made it harder for an attacker to predict the addresses of critical functions.

Documented artifact:
void vuln(){
    char local_buf[0x20];
    puts("Hey there, I'm deaddead. Who are you?");
    fgets(local_buf, 0x20, stdin);
}

**Expected:** return addresses and manipulating control flow, and PIE would have made it harder for an attacker to predict the addresses of critical functions.

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `lactf-2025/pwn/state-change/README.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/lactf-2025/pwn/state-change/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
