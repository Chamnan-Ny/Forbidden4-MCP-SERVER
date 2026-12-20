# assembly-2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-938B2E2F6EB02A8B`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Reversing/assembly-2/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/assembly-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

What does asm2(0x7,0x28) return? Submit the flag as a hexadecimal value (starting with '0x'). NOTE: Your submission for this question will NOT be in the normal flag format. Source located in the directory at /problems/assembly-2_4_f8bfecf223768f4cac035751390ea590.

## Concept

What does asm2(0x7,0x28) return? Submit the flag as a hexadecimal value (starting with '0x'). NOTE: Your submission for this question will NOT be in the normal flag format. Source located in the directory at /problems/assembly-2_4_f8bfecf223768f4cac035751390ea590.

## Objective

Reproduce the documented solution for assembly-2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Compile the asm together with another function that calls the _asm2_ function and prints it out Working solution solve.sh Thanks to @LFlare for basically solving this.

```bash
make all
gcc -m32 -c loop.s -o loop.o
gcc -m32 -c solve.c -o solve.o
solve.c: In function ‘main’:
solve.c:4:28: warning: implicit declaration of function ‘asm2’ [-Wimplicit-function-declaration]
     printf("Flag: 0x%x\n", asm2(0x7, 0x28));
                            ^~~~
gcc -m32 -o a.out solve.o loop.o
./a.out
Flag: 0x188
```

**Expected:** [0x000011f4]> pdf
/ (fcn) loc.asm2 44
|   loc.asm2 (int arg_8h, int arg_ch);
|           ; var int local_8h @ ebp-0x8
|           ; var int local_4h @ ebp-0x4
|           ; arg int arg_8h @ ebp+0x8
|           ; arg int arg_ch @ ebp+0xc
|           ; CALL XREF from sym.main (0x11ca)
|           0x000011f4      55             push ebp
|           0x000011f5      89e5           mov ebp, esp
|           0x000011f7      83ec10         sub esp, 0x10
|           0x000011fa      8b450c         mov eax, dword [arg_ch]     ; [0xc:4]=0
|           0x000011fd      8945fc         mov dword [local_4h], eax
|           0x00001200      8b4508         mov eax, dword [arg_8h]     ; [0x8:4]=0
|           0x00001203      8945f8         mov dword [local_8h], eax
|       ,= 0x00001208      8345fc01       add dword [local_4h], 1
|      :|   0x0000120c      83450876       add dword [arg_8h], 0x76    ; 'v'
|      :|   ;-- part_

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Reversing/assembly-2/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Reversing/assembly-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
