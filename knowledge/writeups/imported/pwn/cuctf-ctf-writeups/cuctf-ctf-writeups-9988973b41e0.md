# buffer overflow 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FB62C1A5A8A0743`
> Repository: CUCTF/ctf-writeups
> Original path: picoctf/pwn/bufferoverflow3/README.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/pwn/bufferoverflow3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** picoCTF
**Difficulty:** 

## Description

This challenge provides a Linux CLI program with a stack buffer overflow vulnerability that allows the user to execute functions within the program. The premise of this challenge is to brute force a manually placed stack canary placed before the return address in order to make the buffer overflow attack harder. Artifacts: chall/vuln: vulnerable executable program provided by challenge authors chall/vuln.c: vulnerable program source code provided by challenge authors solve.py: exploit script that interacts with and exploits the vulnerable executable

## Concept

The chall program contains a stack buffer overflow vulnerability in the vuln function:

## Objective

Reproduce the documented solution for buffer overflow 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Context
- Context (command 2)
- Context (command 3)
- Vulnerability

## Tools

checksec, objdump, file

## Phases

### analysis: Context

The challenge has a provided domain and port, but it can also run locally using the provided vuln executable. When running locally, a canary.txt file should be provided with your own canary value. The program reads a "canary" value from a file named canary.txt; in order to execute the program, you must create a file named canary.txt that contains a 4 byte string, where the program will then place this value before the return address. When the program is run, it prints out a message and prompts t

```bash
./chall/vuln
How Many Bytes will You Write Into the Buffer?
3
Input> 123
Ok... Now Where's the Flag?
```

**Expected:** return address.

### analysis: Context (command 2)

The challenge has a provided domain and port, but it can also run locally using the provided vuln executable. When running locally, a canary.txt file should be provided with your own canary value. The program reads a "canary" value from a file named canary.txt; in order to execute the program, you must create a file named canary.txt that contains a 4 byte string, where the program will then place this value before the return address. When the program is run, it prints out a message and prompts t

```bash
file chall/vuln
chall/vuln: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e97da1b49704007fe128c866fdae32b24b38fefd, for GNU/Linux 3.2.0, not stripped

checksec chall/vuln
[*] '/chall/vuln'
    Arch:       i386-32-little
    RELRO:      Partial RELRO
    Stack:      No canary found
    NX:         NX enabled
    PIE:        No PIE (0x8048000)
    SHSTK:      Enabled
    IBT:        Enabled
    Stripped:   No

cat chall/vuln.c

#define BUFSIZE 64
#define FLAGSIZE 64
#define CANARY_SIZE 4

void win() {
  char buf[FLAGSIZE];
  FILE *f = fopen("flag.txt","r");
  if (f == NULL) {
    printf("%s %s", "Please create 'flag.txt' in this directory with your",
                    "own debugging flag.\n");
    fflush(stdout);
    exit(0);
  }

  fgets(buf,FLAGSIZE,f); // size bound read
  puts(buf);
  fflush(stdout);
}

...

void vuln(){
   char canary[CANARY_SIZE];
   char buf[BUFSIZE];
   char length[BUFSIZE];
   int count;
   int x = 0;
   memcpy(canary,global_canary,CANARY_SIZE);
   printf("How Many Bytes will You Write Into the Buffer?\n> ");
   while (x ");
   read(0,buf,count);

   if (memcmp(canary,global_canary,CANARY_SIZE)) {
      printf("***** Stack Smashing Detected ***** : Canary Value Corrupt!\n"); // crash immediately
      fflush(stdout);
      exit(0);
   }
   printf("Ok... Now Where's the Flag?\n");
   fflush(stdout);
}

int main(int argc, char **argv){

  setvbuf(stdout, NULL, _IONBF, 0);

  // Set the gid to the effective gid
  // this prevents /bin/sh from dropping the privileges
  gid_t gid = getegid();
  setresgid(gid, gid, gid);
  read_canary();
  vuln();
  return 0;
}
```

**Expected:** return address.

### analysis: Context (command 3)

The challenge has a provided domain and port, but it can also run locally using the provided vuln executable. When running locally, a canary.txt file should be provided with your own canary value. The program reads a "canary" value from a file named canary.txt; in order to execute the program, you must create a file named canary.txt that contains a 4 byte string, where the program will then place this value before the return address. When the program is run, it prints out a message and prompts t

Documented artifact:
$ chall/vuln.c
How Many Bytes will You Write Into the Buffer?
> 64
Input> AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
Ok... Now Where's the Flag?

$ chall/vuln.c
How Many Bytes will You Write Into the Buffer?
> 65
Input> AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
***** Stack Smashing Detected ***** : Canary Value Corrupt!

**Expected:** return address.

### analysis: Vulnerability

The chall program contains a stack buffer overflow vulnerability in the vuln function:

Documented artifact:
void vuln(){
    ...
    
    printf("Input> ");
    read(0,buf,count);
    
    ...
}

### exploitation: Exploitation

Exploit overview: The exploit uses a local stack buffer overflow to overwrite the saved return address on the stack to call a win function. The exploit overcomes a custom implementation of a stack canary check through leaking the canary by byte-by-byte brute force. Exploit mitigation considerations: Manual Stack Canary: the program has a manually inserted stack canary. While this does provide some protection, it differs from a compiler generated stack canary in that its value stays the same acro

Documented artifact:
vuln() stack layout:
low address     +------------+  <--- ebp - 0x50
                |   buf[64]  |    
                |            |      
                +------------+  
                |  canary[4] |    
                +------------+  
                |   padding  |    
                +------------+  <--- current ebp 
                | saved old  |   
                |     ebp    |      
                +------------+  
                |   return   |    
                |   address  |    
high address    +------------+

**Expected:** return address on the stack to call a win function.

### exploitation: Exploitation (command 2)

Exploit overview: The exploit uses a local stack buffer overflow to overwrite the saved return address on the stack to call a win function. The exploit overcomes a custom implementation of a stack canary check through leaking the canary by byte-by-byte brute force. Exploit mitigation considerations: Manual Stack Canary: the program has a manually inserted stack canary. While this does provide some protection, it differs from a compiler generated stack canary in that its value stays the same acro

Documented artifact:

08049336 :
...

08049489 :
...
804953e:       8d 45 b0                lea    -0x50(%ebp),%eax
 8049541:       50                      push   %eax
 8049542:       6a 00                   push   $0x0
 8049544:       e8 e7 fb ff ff          call   8049130

**Expected:** return address on the stack to call a win function.

### analysis: Remediation

To patch the vulnerability, the call to read() should be called with the correct number of bytes so that only the number of bytes allocated for the buffer are how much can be read in. Mitigations such as compiler generated stack canaries and PIE would make the exploit more challenging. A stack canary would have made the overwrite of return addresses and manipulating control flow harder with value that changes between each run, and PIE would have made it harder for an attacker to predict the addr

Documented artifact:
void vuln(){
    ...
    char buf[BUFSIZE];
    ...
    printf("Input> ");
    read(0,buf,BUFSIZE);
}

**Expected:** return addresses and manipulating control flow harder with value that changes between each run, and PIE would have made it harder for an attacker to predict the addresses of critical functions.

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `picoctf/pwn/bufferoverflow3/README.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/pwn/bufferoverflow3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
