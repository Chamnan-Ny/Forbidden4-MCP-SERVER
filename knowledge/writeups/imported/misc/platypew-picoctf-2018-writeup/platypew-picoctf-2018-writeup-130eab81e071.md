# learn gdb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-343B0BCDE38D2424`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/learn gdb/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/learn%20gdb/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Using a debugging tool will be extremely useful on your missions. Can you run this program in gdb and find the flag? You can find the file in /problems/learn-gdb_0_716957192e537ac769f0975c74b34194 on the shell server.

## Concept

Using a debugging tool will be extremely useful on your missions. Can you run this program in gdb and find the flag? You can find the file in /problems/learn-gdb_0_716957192e537ac769f0975c74b34194 on the shell server.

## Objective

Reproduce the documented solution for learn gdb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

gdb, file

## Phases

### exploitation: Solution

Opening the binary and studying it, we can see that there is the _decrypt_flag_ function. Disassemble it and break just before it prints the break-line. After it decrypts, print the flag as string. We can use printf and cast the _flag_buf_ variable into _char *_ by doing printf "%s", (char *) flag_buf.

```asm
(gdb) disas decrypt_flag
...
...
0x0000000000400878 :
0x0000000000400896 :	mov    rdx,QWORD PTR [rip+0x200b4b]        # 0x6013e8 
0x000000000040089d :	mov    eax,DWORD PTR [rbp-0x20]
0x00000000004008a0 :	cdqe
0x00000000004008a2 :	add    rax,rdx
0x00000000004008a5 :	mov    BYTE PTR [rax],0x0
0x00000000004008a8 :	mov    edi,0xa
0x00000000004008ad :	call   0x4005f0  ; Prints break-line
...
...
(gdb) b *0x00000000004008a8
Breakpoint 1 at 0x4008a8
(gdb) r
Starting program: run 
Decrypting the Flag into global variable 'flag_buf'
.....................................
(gdb) printf "%s", (char*) flag_buf
<REDACTED_FLAG>
```

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/learn gdb/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/learn%20gdb/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
