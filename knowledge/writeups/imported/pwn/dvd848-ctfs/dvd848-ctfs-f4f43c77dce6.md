# Guessing Game 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47F8511BC3EB45B8`
> Repository: Dvd848/CTFs
> Original path: 2020_picoCTF_Mini/Guessing_Game_1.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_picoCTF_Mini/Guessing_Game_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** picoCTF
**Difficulty:** 

## Description

I made a simple game to show off my programming skills. See if you can beat it! Makefile: In addition, a binary file was included.

## Concept

I made a simple game to show off my programming skills. See if you can beat it! Makefile: In addition, a binary file was included.

## Objective

Reproduce the documented solution for Guessing Game 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, pwntools, checksec, file, radare2

## Phases

### exploitation: Solution

This is a short program which randomly selects a number, and asks the user to guess it. If successful, the user can enter a name and be congratulated. Actually, did I say "*randomly selects*"? That's a bit of an overstatement. The program uses rand() without even setting a seed via srand, making it pretty easy to "guess". Let's take an example program which calls rand() and see what it outputs if we call the program a few times: Output: So we can see that the first number returned by rand() is f

```c
#include 
#include 

int main ()
{
  printf ("rand() returned: %d\n", rand());
  return 0;
}
```

**Expected:** [0x00400c40]> s sym.win
[0x00400c40]> pdf
/ (fcn) sym.win 76
|   sym.win ();
|           ; var char *s @ rbp-0x70
|           ; CALL XREF from main @ 0x400cfc
|           0x00400c40      55             push rbp
|           0x00400c41      4889e5         mov rbp, rsp
|           0x00400c44      4883ec70       sub rsp, 0x70
|           0x00400c48      488d3d782409.  lea rdi, str.New_winner___Name ; 0x4930c7 ; "New winner!\nName? "
|           0x00400c4f      b800000000     mov eax, 0
|           0x00400c54      e8b7f30000     call sym.__printf
|           0x00400c59      488b15489b2b.  mov rdx, qword [obj.stdin]  ; obj._IO_stdin
|                                                                      ; [0x6ba7a8:8]=0x6ba580 obj._IO_2_1_stdin ; FILE *stream
|           0x00400c60      488d4590       lea rax, [s]
|           0x00400c64      be68010000     mov esi, 0x168              ; 360 ; int size
|           0x00400c69      4889c7         mov rdi, rax                ; char *s
|           
...
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# ldd ./vuln
        not a dynamic executable
...
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# source /hdd2/py3venv/ropper/bin/activate
(ropper) roo

### exploitation: Solution (command 2)

This is a short program which randomly selects a number, and asks the user to guess it. If successful, the user can enter a name and be congratulated. Actually, did I say "*randomly selects*"? That's a bit of an overstatement. The program uses rand() without even setting a seed via srand, making it pretty easy to "guess". Let's take an example program which calls rand() and see what it outputs if we call the program a few times: Output: So we can see that the first number returned by rand() is f

```bash
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# gcc rand.c -o rand
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# ./rand
rand() returned: 1804289383
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# ./rand
rand() returned: 1804289383
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# ./rand
rand() returned: 1804289383
```

**Expected:** [0x00400c40]> s sym.win
[0x00400c40]> pdf
/ (fcn) sym.win 76
|   sym.win ();
|           ; var char *s @ rbp-0x70
|           ; CALL XREF from main @ 0x400cfc
|           0x00400c40      55             push rbp
|           0x00400c41      4889e5         mov rbp, rsp
|           0x00400c44      4883ec70       sub rsp, 0x70
|           0x00400c48      488d3d782409.  lea rdi, str.New_winner___Name ; 0x4930c7 ; "New winner!\nName? "
|           0x00400c4f      b800000000     mov eax, 0
|           0x00400c54      e8b7f30000     call sym.__printf
|           0x00400c59      488b15489b2b.  mov rdx, qword [obj.stdin]  ; obj._IO_stdin
|                                                                      ; [0x6ba7a8:8]=0x6ba580 obj._IO_2_1_stdin ; FILE *stream
|           0x00400c60      488d4590       lea rax, [s]
|           0x00400c64      be68010000     mov esi, 0x168              ; 360 ; int size
|           0x00400c69      4889c7         mov rdi, rax                ; char *s
|           
...
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# ldd ./vuln
        not a dynamic executable
...
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# source /hdd2/py3venv/ropper/bin/activate
(ropper) roo

### exploitation: Solution (command 3)

This is a short program which randomly selects a number, and asks the user to guess it. If successful, the user can enter a name and be congratulated. Actually, did I say "*randomly selects*"? That's a bit of an overstatement. The program uses rand() without even setting a seed via srand, making it pretty easy to "guess". Let's take an example program which calls rand() and see what it outputs if we call the program a few times: Output: So we can see that the first number returned by rand() is f

```c
long ans = get_random(); // This will return 1804289383 % 100 = 83
	ans = increment(ans); // 'ans' will be 83 + 1 = 84
```

**Expected:** [0x00400c40]> s sym.win
[0x00400c40]> pdf
/ (fcn) sym.win 76
|   sym.win ();
|           ; var char *s @ rbp-0x70
|           ; CALL XREF from main @ 0x400cfc
|           0x00400c40      55             push rbp
|           0x00400c41      4889e5         mov rbp, rsp
|           0x00400c44      4883ec70       sub rsp, 0x70
|           0x00400c48      488d3d782409.  lea rdi, str.New_winner___Name ; 0x4930c7 ; "New winner!\nName? "
|           0x00400c4f      b800000000     mov eax, 0
|           0x00400c54      e8b7f30000     call sym.__printf
|           0x00400c59      488b15489b2b.  mov rdx, qword [obj.stdin]  ; obj._IO_stdin
|                                                                      ; [0x6ba7a8:8]=0x6ba580 obj._IO_2_1_stdin ; FILE *stream
|           0x00400c60      488d4590       lea rax, [s]
|           0x00400c64      be68010000     mov esi, 0x168              ; 360 ; int size
|           0x00400c69      4889c7         mov rdi, rax                ; char *s
|           
...
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# ldd ./vuln
        not a dynamic executable
...
root@kali:/media/sf_CTFs/pico/Guessing_Game_1# source /hdd2/py3venv/ropper/bin/activate
(ropper) roo

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_picoCTF_Mini/Guessing_Game_1.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_picoCTF_Mini/Guessing_Game_1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
