# quackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0124C31A86BC2F8C`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Reversing/quackme/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/quackme/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Can you deal with the Duck Web? Get us the flag from this program. You can also find the program in /problems/quackme_4_0e48834ea71b521b9f35d29dc7be974e.

## Concept

Can you deal with the Duck Web? Get us the flag from this program. You can also find the program in /problems/quackme_4_0e48834ea71b521b9f35d29dc7be974e.

## Objective

Reproduce the documented solution for quackme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, objdump

## Phases

### exploitation: Solution

Upon listing all the functions, there are multiple written functions. We can analyse and print the function do_magic() Let's take a look what is necessary to get to puts("You are winner!"); address. We see that we need to pass this test where _ebp + 0x1c_ must be equals to _0x19_. Looking around the assembly, we can see that there is an instruction that adds _1_ to _ebp + 0x1c_. We also notice that there is a loop at the bottom of the assembly. Debugging the program, we can see that the number o

```asm
0x080486ef      837de419       cmp dword [local_1ch], 0x19 ; [0x19:4]=-1 ; 25
...
0x080486f8      68ab880408     push str.You_are_winner     ; 0x80488ab ; "You are winner!"
0x080486fd      e86efdffff     call sym.imp.puts           ; int puts(const char *s)
```

**Expected:** [0x08048642]> pdf
/ (fcn) sym.do_magic 211
|   sym.do_magic ();
|           ; var int local_1dh @ ebp-0x1d
|           ; var int local_1ch @ ebp-0x1c
|           ; var int local_18h @ ebp-0x18
|           ; var int local_14h @ ebp-0x14
|           ; var int local_10h @ ebp-0x10
|           ; var int local_ch @ ebp-0xc
|           ; CALL XREF from sym.main (0x804874a)
|           0x08048642      55             push ebp
|           0x08048643      89e5           mov ebp, esp
|           0x08048645      83ec28         sub esp, 0x28               ; '('
|           0x08048648      e88effffff     call sym.read_input
|           0x0804864d      8945ec         mov dword [local_14h], eax
|           0x08048650      83ec0c         sub esp, 0xc
|           0x08048653      ff75ec         push dword [local_14h]
|           0x08048656      e835feffff     call sym.imp.strlen         ; size_t strlen(const char *s)
|           0x0804865b      83c410         add esp, 0x10
|           0x0804865e      894
...
[0x08048642]> px @ obj.sekrutBuffer
- offset -   0 1  2 3  4 5  6 7  8 9  A B  C D  E F  0123456789ABCDEF
0x08048858  2906 164f 2b35 301e 511b 5b14 4b08 5d2b  )..O+50.Q.[.K.]+
0x08048868  5014 5d

### exploitation: Solution (command 2)

Upon listing all the functions, there are multiple written functions. We can analyse and print the function do_magic() Let's take a look what is necessary to get to puts("You are winner!"); address. We see that we need to pass this test where _ebp + 0x1c_ must be equals to _0x19_. Looking around the assembly, we can see that there is an instruction that adds _1_ to _ebp + 0x1c_. We also notice that there is a loop at the bottom of the assembly. Debugging the program, we can see that the number o

```asm
0x080486eb      8345e401       add dword [local_1ch], 1
```

**Expected:** [0x08048642]> pdf
/ (fcn) sym.do_magic 211
|   sym.do_magic ();
|           ; var int local_1dh @ ebp-0x1d
|           ; var int local_1ch @ ebp-0x1c
|           ; var int local_18h @ ebp-0x18
|           ; var int local_14h @ ebp-0x14
|           ; var int local_10h @ ebp-0x10
|           ; var int local_ch @ ebp-0xc
|           ; CALL XREF from sym.main (0x804874a)
|           0x08048642      55             push ebp
|           0x08048643      89e5           mov ebp, esp
|           0x08048645      83ec28         sub esp, 0x28               ; '('
|           0x08048648      e88effffff     call sym.read_input
|           0x0804864d      8945ec         mov dword [local_14h], eax
|           0x08048650      83ec0c         sub esp, 0xc
|           0x08048653      ff75ec         push dword [local_14h]
|           0x08048656      e835feffff     call sym.imp.strlen         ; size_t strlen(const char *s)
|           0x0804865b      83c410         add esp, 0x10
|           0x0804865e      894
...
[0x08048642]> px @ obj.sekrutBuffer
- offset -   0 1  2 3  4 5  6 7  8 9  A B  C D  E F  0123456789ABCDEF
0x08048858  2906 164f 2b35 301e 511b 5b14 4b08 5d2b  )..O+50.Q.[.K.]+
0x08048868  5014 5d

### exploitation: Solution (command 3)

Upon listing all the functions, there are multiple written functions. We can analyse and print the function do_magic() Let's take a look what is necessary to get to puts("You are winner!"); address. We see that we need to pass this test where _ebp + 0x1c_ must be equals to _0x19_. Looking around the assembly, we can see that there is an instruction that adds _1_ to _ebp + 0x1c_. We also notice that there is a loop at the bottom of the assembly. Debugging the program, we can see that the number o

```asm
; CODE XREF from sym.do_magic (0x80486f3)
0x08048707      8345e801       add dword [local_18h], 1
; CODE XREF from sym.do_magic (0x80486bb)
0x0804870b      8b45e8         mov eax, dword [local_18h]
0x0804870e      3b45f0         cmp eax, dword [local_10h]
0x08048711      7caa           jl 0x80486bd
```

**Expected:** [0x08048642]> pdf
/ (fcn) sym.do_magic 211
|   sym.do_magic ();
|           ; var int local_1dh @ ebp-0x1d
|           ; var int local_1ch @ ebp-0x1c
|           ; var int local_18h @ ebp-0x18
|           ; var int local_14h @ ebp-0x14
|           ; var int local_10h @ ebp-0x10
|           ; var int local_ch @ ebp-0xc
|           ; CALL XREF from sym.main (0x804874a)
|           0x08048642      55             push ebp
|           0x08048643      89e5           mov ebp, esp
|           0x08048645      83ec28         sub esp, 0x28               ; '('
|           0x08048648      e88effffff     call sym.read_input
|           0x0804864d      8945ec         mov dword [local_14h], eax
|           0x08048650      83ec0c         sub esp, 0xc
|           0x08048653      ff75ec         push dword [local_14h]
|           0x08048656      e835feffff     call sym.imp.strlen         ; size_t strlen(const char *s)
|           0x0804865b      83c410         add esp, 0x10
|           0x0804865e      894
...
[0x08048642]> px @ obj.sekrutBuffer
- offset -   0 1  2 3  4 5  6 7  8 9  A B  C D  E F  0123456789ABCDEF
0x08048858  2906 164f 2b35 301e 511b 5b14 4b08 5d2b  )..O+50.Q.[.K.]+
0x08048868  5014 5d

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Reversing/quackme/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/quackme/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
