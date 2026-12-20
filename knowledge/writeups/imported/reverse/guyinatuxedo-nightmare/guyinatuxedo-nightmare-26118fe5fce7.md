# Assembly Reversing Problems

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F482717B0FFED54`
> Repository: guyinatuxedo/nightmare
> Original path: modules/01-intro_assembly/reversing_assembly/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/01-intro_assembly/reversing_assembly/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

First let's take a look at the assembly code: After searching through for the string main to find the main function, we see this: Looking at the code, we see a function call to puts: Looking through the rest of the code, we really don't see much else that is interesting for our perspective. So this code probably just prints a string. When we run the binary, we see that is correct:

## Concept

First let's take a look at the assembly code: After searching through for the string main to find the main function, we see this: Looking at the code, we see a function call to puts: Looking through the rest of the code, we really don't see much else that is interesting for our perspective. So this code probably just prints a string. When we run the binary, we see that is correct:

## Objective

Reproduce the documented solution for Assembly Reversing Problems and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hello World
- Hello World (command 2)
- Hello World (command 3)
- If then

## Tools

objdump

## Phases

### analysis: Hello World

First let's take a look at the assembly code: After searching through for the string main to find the main function, we see this: Looking at the code, we see a function call to puts: Looking through the rest of the code, we really don't see much else that is interesting for our perspective. So this code probably just prints a string. When we run the binary, we see that is correct:

```bash
objdump -D hello_world -M intel | less
```

**Expected:** we see this: Looking at the code, we see a function call to puts: Looking through the rest of the code, we really don't see much else that is interesting for our perspective.

### analysis: Hello World (command 2)

First let's take a look at the assembly code: After searching through for the string main to find the main function, we see this: Looking at the code, we see a function call to puts: Looking through the rest of the code, we really don't see much else that is interesting for our perspective. So this code probably just prints a string. When we run the binary, we see that is correct:

Documented artifact:
080483fb :
 80483fb:       8d 4c 24 04             lea    ecx,[esp+0x4]
 80483ff:       83 e4 f0                and    esp,0xfffffff0
 8048402:       ff 71 fc                push   DWORD PTR [ecx-0x4]
 8048405:       55                      push   ebp
 8048406:       89 e5                   mov    ebp,esp
 8048408:       51                      push   ecx
 8048409:       83 ec 04                sub    esp,0x4
 804840c:       83 ec 0c                sub    esp,0xc
 804840f:       68 b0 84 04 08          push   0x80484b0
 8048414:       e8 b7 fe ff ff          call   80482d0 
 8048419:       83 c4 10                add    esp,0x10
 804841c:       b8 00 00 00 00          mov    eax,0x0
 8048421:       8b 4d fc                mov    ecx,DWORD PTR [ebp-0x4]
 8048424:       c9                      leave  
 8048425:       8d 61 fc                lea    esp,[ecx-0x4]
 8048428:       c3                      ret    
 8048429:       66 90                   xchg   ax,ax
 804842b:       66 90                   xchg   ax,ax
 804842d:       66 90                   xchg   ax,ax
 804842f:

**Expected:** we see this: Looking at the code, we see a function call to puts: Looking through the rest of the code, we really don't see much else that is interesting for our perspective.

### analysis: Hello World (command 3)

First let's take a look at the assembly code: After searching through for the string main to find the main function, we see this: Looking at the code, we see a function call to puts: Looking through the rest of the code, we really don't see much else that is interesting for our perspective. So this code probably just prints a string. When we run the binary, we see that is correct:

Documented artifact:
push   0x80484b0
call   80482d0

**Expected:** we see this: Looking at the code, we see a function call to puts: Looking through the rest of the code, we really don't see much else that is interesting for our perspective.

### analysis: If then

We start off by viewing the assembly code with objdump: After parsing through for the main function, we see this. We can see that it loads the value 0xa into ebp-0xc: Immediately proceeding that, we see that it runs a cmp instruction on it to check if it is equal. If they are not equal it will jump to main+0x2e. Since it was just loaded with the value 0xa, it should not make the jump: proceeding that it should make a call to puts: So after looking at this code, we see that it should make that pu

```bash
objdump -D if_then -M intel | less
```

**Expected:** mov    DWORD PTR [ebp-0xc],0xa

### analysis: If then (command 2)

We start off by viewing the assembly code with objdump: After parsing through for the main function, we see this. We can see that it loads the value 0xa into ebp-0xc: Immediately proceeding that, we see that it runs a cmp instruction on it to check if it is equal. If they are not equal it will jump to main+0x2e. Since it was just loaded with the value 0xa, it should not make the jump: proceeding that it should make a call to puts: So after looking at this code, we see that it should make that pu

Documented artifact:
080483fb :
 80483fb:       8d 4c 24 04             lea    ecx,[esp+0x4]
 80483ff:       83 e4 f0                and    esp,0xfffffff0
 8048402:       ff 71 fc                push   DWORD PTR [ecx-0x4]
 8048405:       55                      push   ebp
 8048406:       89 e5                   mov    ebp,esp
 8048408:       51                      push   ecx
 8048409:       83 ec 14                sub    esp,0x14
 804840c:       c7 45 f4 0a 00 00 00    mov    DWORD PTR [ebp-0xc],0xa
 8048413:       83 7d f4 0a             cmp    DWORD PTR [ebp-0xc],0xa
 8048417:       75 10                   jne    8048429 
 8048419:       83 ec 0c                sub    esp,0xc
 804841c:       68 c0 84 04 08          push   0x80484c0
 8048421:       e8 aa fe ff ff          call   80482d0 
 8048426:       83 c4 10                add    esp,0x10
 8048429:       b8 00 00 00 00          mov    eax,0x0
 804842e:       8b 4d fc                mov    ecx,DWORD PTR [ebp-0x4]
 8048431:

**Expected:** mov    DWORD PTR [ebp-0xc],0xa

### analysis: If then (command 3)

We start off by viewing the assembly code with objdump: After parsing through for the main function, we see this. We can see that it loads the value 0xa into ebp-0xc: Immediately proceeding that, we see that it runs a cmp instruction on it to check if it is equal. If they are not equal it will jump to main+0x2e. Since it was just loaded with the value 0xa, it should not make the jump: proceeding that it should make a call to puts: So after looking at this code, we see that it should make that pu

Documented artifact:
cmp    DWORD PTR [ebp-0xc],0xa
jne    8048429

**Expected:** mov    DWORD PTR [ebp-0xc],0xa

### analysis: Loop

Let's take a look at the assembly code: Quickly searching for the main function, we find it: In this function, we can see that it will initialize a stack variable at ebp-0xc to 0, then jump to 0x804842c (main+0x31): Looking at the instructions at 0x804842c we see this: We see that it compares the stack value at ebp-0xc against 0x13, and if it is less than or equal then it will jump to 0x8048415 (0x80483fb + 0x1a). That brings us to a printf call: It looks like it is printing out the contents of

```bash
objdump -D loop -M intel | less
```

**Expected:** add    DWORD PTR [ebp-0xc],0x1

### analysis: Loop (command 2)

Let's take a look at the assembly code: Quickly searching for the main function, we find it: In this function, we can see that it will initialize a stack variable at ebp-0xc to 0, then jump to 0x804842c (main+0x31): Looking at the instructions at 0x804842c we see this: We see that it compares the stack value at ebp-0xc against 0x13, and if it is less than or equal then it will jump to 0x8048415 (0x80483fb + 0x1a). That brings us to a printf call: It looks like it is printing out the contents of

Documented artifact:
080483fb :
 80483fb:       8d 4c 24 04             lea    ecx,[esp+0x4]
 80483ff:       83 e4 f0                and    esp,0xfffffff0
 8048402:       ff 71 fc                push   DWORD PTR [ecx-0x4]
 8048405:       55                      push   ebp
 8048406:       89 e5                   mov    ebp,esp
 8048408:       51                      push   ecx
 8048409:       83 ec 14                sub    esp,0x14
 804840c:       c7 45 f4 00 00 00 00    mov    DWORD PTR [ebp-0xc],0x0
 8048413:       eb 17                   jmp    804842c 
 8048415:       83 ec 08                sub    esp,0x8
 8048418:       ff 75 f4                push   DWORD PTR [ebp-0xc]
 804841b:       68 c0 84 04 08          push   0x80484c0
 8048420:       e8 ab fe ff ff          call   80482d0 
 8048425:       83 c4 10                add    esp,0x10
 8048428:       83 45 f4 01             add    DWORD PTR [ebp-0xc],0x1
 804842c:       83 7d f4 13             cmp    DWORD PTR [ebp-0xc],0x13
 80

**Expected:** add    DWORD PTR [ebp-0xc],0x1

### analysis: Loop (command 3)

Let's take a look at the assembly code: Quickly searching for the main function, we find it: In this function, we can see that it will initialize a stack variable at ebp-0xc to 0, then jump to 0x804842c (main+0x31): Looking at the instructions at 0x804842c we see this: We see that it compares the stack value at ebp-0xc against 0x13, and if it is less than or equal then it will jump to 0x8048415 (0x80483fb + 0x1a). That brings us to a printf call: It looks like it is printing out the contents of

Documented artifact:
mov    DWORD PTR [ebp-0xc],0x0
jmp    804842c

**Expected:** add    DWORD PTR [ebp-0xc],0x1

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/01-intro_assembly/reversing_assembly/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/01-intro_assembly/reversing_assembly/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
