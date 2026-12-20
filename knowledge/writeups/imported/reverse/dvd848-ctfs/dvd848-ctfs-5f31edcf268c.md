# KeyGenMe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-696A761F1F14E0B1`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/KeyGenMe.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/KeyGenMe.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

A binary file was attached, in addition to an address and port.

## Concept

A binary file was attached, in addition to an address and port.

## Objective

Reproduce the documented solution for KeyGenMe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

netcat, file, radare2, ltrace

## Phases

### exploitation: Solution:

Let's run the binary: So we'll need a valid product key in order to proceed. Let's open in a disassembler: An overview of main is: So the interesting part looks like verify_key: This function verifies that the string length is between some legal values (9 and 0x40 to be precise), calls enc() to encrypt the string and compares it to some known result: So we need to make sure that our input, after passing through enc, will be equal to [OIonU2_<nK<KsK. What does enc do? We can see that it allocates

Documented artifact:
.---------------------------------------------------------.
                                                                | [0xa46]                                                 |
                                                                | 0x00000a67 size_t size                                  |
                                                                | 0x00000a6c int mode                                     |
                                                                | 0x00000a71 char *buf                                    |
                                                                | 0x00000a76 FILE*stream                                  |
                                                                | 0x00000a79 call sym.imp.setvbuf                         |
                                                                | 0x00000000 [28] ---- section size 254 named .shstrtab   |

**Expected:** root@kali:/media/sf_CTFs/tamu/KeyGenMe# ./keygenme

Please Enter a product key to continue:
...
root@kali:/media/sf_CTFs/tamu/KeyGenMe# r2 keygenme
 -- Finnished a beer
[0x00000820]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x00000820]> afl
0x00000000   10 459  -> 461  sym.imp.__libc_start_main
0x00000750    3 23           sym._init
0x00000780    1 6            sym.imp.puts
0x00000790    1 6            sym.imp.strlen
0x000007a0    1 6            sym.imp.__stack_chk_fail
0x000007b0    1 6            sym.imp.printf
0x000007c0    1 6            sym.imp.fgets
0x000007d0    1 6            sym.imp.strcmp
0x000007e0    1 6            sym.imp.malloc
0x000007f0    1 6            sym.imp.setvbuf
0x00000800    1 6            sym.imp.fopen
0x00000810    1 6            sub.__cxa_finalize_810
0x
...
[0x000009da]> psz @ str.OIonU2____nK_KsK
[OIonU2_<__nK<KsK

### exploitation: Solution: (command 2)

Let's run the binary: So we'll need a valid product key in order to proceed. Let's open in a disassembler: An overview of main is: So the interesting part looks like verify_key: This function verifies that the string length is between some legal values (9 and 0x40 to be precise), calls enc() to encrypt the string and compares it to some known result: So we need to make sure that our input, after passing through enc, will be equal to [OIonU2_<nK<KsK. What does enc do? We can see that it allocates

Documented artifact:
.---------------------------------.
                                                                               | [0x9da]                         |
                                                                               | 0x000009e2 arg1                 |
                                                                               | 0x000009ea const char *s        |
                                                                               | 0x000009ed call sym.imp.strlen  |
                                                                               `---------------------------------'
                                                                                       f t
                                                                                       | |
                                                                                       | '-----------------.
                                                                         .-

**Expected:** root@kali:/media/sf_CTFs/tamu/KeyGenMe# ./keygenme

Please Enter a product key to continue:
...
root@kali:/media/sf_CTFs/tamu/KeyGenMe# r2 keygenme
 -- Finnished a beer
[0x00000820]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x00000820]> afl
0x00000000   10 459  -> 461  sym.imp.__libc_start_main
0x00000750    3 23           sym._init
0x00000780    1 6            sym.imp.puts
0x00000790    1 6            sym.imp.strlen
0x000007a0    1 6            sym.imp.__stack_chk_fail
0x000007b0    1 6            sym.imp.printf
0x000007c0    1 6            sym.imp.fgets
0x000007d0    1 6            sym.imp.strcmp
0x000007e0    1 6            sym.imp.malloc
0x000007f0    1 6            sym.imp.setvbuf
0x00000800    1 6            sym.imp.fopen
0x00000810    1 6            sub.__cxa_finalize_810
0x
...
[0x000009da]> psz @ str.OIonU2____nK_KsK
[OIonU2_<__nK<KsK

### exploitation: Solution: (command 3)

Let's run the binary: So we'll need a valid product key in order to proceed. Let's open in a disassembler: An overview of main is: So the interesting part looks like verify_key: This function verifies that the string length is between some legal values (9 and 0x40 to be precise), calls enc() to encrypt the string and compares it to some known result: So we need to make sure that our input, after passing through enc, will be equal to [OIonU2_<nK<KsK. What does enc do? We can see that it allocates

Documented artifact:
.------------------------------------------.
            | [0x92a]                                  |
            | (fcn) sym.enc 176                        |
            |   sym.enc (char *arg1);                  |
            | ; var char *s @ rbp-0x28                 |
            | ; var int last_char @ rbp-0x11           |
            | ; var int i @ rbp-0x10                   |
            | ; var size_t input_len @ rbp-0xc         |
            | ; var void *p_output @ rbp-0x8           |
            | ; arg char *arg1 @ rdi                   |
            | ; CALL XREF from sym.verify_key (0xa18)  |
            | push rbp                                 |
            | mov rbp, rsp                             |
            | ; '0'                                    |
            | sub rsp, 0x30                            |
            | ; arg1                                   |
            | mov qword [s], rdi                       |
            | ; size

**Expected:** root@kali:/media/sf_CTFs/tamu/KeyGenMe# ./keygenme

Please Enter a product key to continue:
...
root@kali:/media/sf_CTFs/tamu/KeyGenMe# r2 keygenme
 -- Finnished a beer
[0x00000820]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x00000820]> afl
0x00000000   10 459  -> 461  sym.imp.__libc_start_main
0x00000750    3 23           sym._init
0x00000780    1 6            sym.imp.puts
0x00000790    1 6            sym.imp.strlen
0x000007a0    1 6            sym.imp.__stack_chk_fail
0x000007b0    1 6            sym.imp.printf
0x000007c0    1 6            sym.imp.fgets
0x000007d0    1 6            sym.imp.strcmp
0x000007e0    1 6            sym.imp.malloc
0x000007f0    1 6            sym.imp.setvbuf
0x00000800    1 6            sym.imp.fopen
0x00000810    1 6            sub.__cxa_finalize_810
0x
...
[0x000009da]> psz @ str.OIonU2____nK_KsK
[OIonU2_<__nK<KsK

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/KeyGenMe.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/KeyGenMe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
