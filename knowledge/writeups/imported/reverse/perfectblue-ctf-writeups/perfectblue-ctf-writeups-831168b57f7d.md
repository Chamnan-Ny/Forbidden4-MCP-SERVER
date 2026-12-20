# Echo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F5529A3F513F839`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/asis-ctf-2018-quals/echo/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/asis-ctf-2018-quals/echo/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for Echo.

## Concept

Reproduce the documented solution for Echo and recover the flag.

## Objective

Reproduce the documented solution for Echo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
The simplest echo in the world.

Note: <REDACTED_FLAG>, submit <REDACTED_FLAG>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** >>
[>-]
>+
[>>>>>+>>
[>>-]
>>+
[>>>>>>+>>>
[>>>-]
>>>+
[>>>>>>>+>>>>
[>>>>-]
>>>>+
[>>>>>>>>+>
[>-]
>+
[>>>>>>>>>+>>
[>>-]
>>+
[>>>>>>>>>>+>>>
[>>>-]
>>>+
[>>>>>>>>>>>+>>>>
[>>>>-]
>>>>+
[>>>>>>>>>>>>+>
[>-]
>+
[>>>>>>>>>>>>>+>>
[>>-]
>>+
[>>>>>>>>>>>>>>+>>>
[>>>-]
>>>+
[>>>>>>>>>>>>>>>+>>>>
[>>>>-]
>>>>+
[>>>>>>>>>>>>>>>>+>
[>-]
>+
[>>>>>>>>>>>>>>>>>+>>
[>>-]
>>+
[>>>>>>>>>>>>>>>>>>+>>>
[>>>-]
>>>+
[>>>>>>>>>>>>>>>>>>>+>>>>
[>>>>-]
>>>>+
[>>>>>>>>>>>>>>>>>>>>+>
[>-]
>+
[>>>>>>>>>>>>>>>>>>>>>+>>
[>>-]
>>+
[>>>>>>>>>>>>>>>>>>>

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
memset(mem, 0, sizeof(mem));
mem[6] = 0x15;
mem[7] = 0xF3u;
mem[8] = 1;
mem[9] = 0xEBu;
mem[10] = 0xCEu;
mem[11] = 0xC5u;
mem[12] = 0xD;
mem[13] = 0xC6u;
mem[14] = 0xC7u;
mem[15] = 0xC1u;
mem[16] = 0xCBu;
mem[17] = 0xF4u;
mem[18] = 0xD8u;
mem[19] = 0xC2u;
mem[20] = 0xDBu;
mem[21] = 0xF6u;
mem[22] = 0xC6u;
mem[23] = 0xBFu;
mem[24] = 0xFEu;
mem[25] = 0xFFu;
mem[26] = 0x12;
mem[27] = 0xC;
mem[28] = 0xEAu;
mem[29] = 0xF8u;
mem[30] = 0xF9u;
mem[31] = 0x11;
mem[2] = 'f';
mem[3] = 'l';
mem[4] = 'a';
mem[5] = 'g';
char* p = mem;

p[0] += p[2];
p[1] += p[2];
p[2] = p[0];
p[0] = 0;
p[6] += p[1];
p[1] = 0;
p[0] += p[3];
p[1] += p[3];
p[3] = p[0];
p[0] = 0;
p[7] += p[1];
p[1] = 0;
p[0] += p[4];
p[1] += p[4];
p[4] = p[0];
p[0] = 0;
p[8] += p[1];
p[1] = 0;
p[0] += p[5];
p[1] += p[5];
p[5] = p[0];
p[0] = 0;
p[9] += p[1];
p[1] = 0;
p[0] += p[2];
p[1] += p[2];
p[2] = p[0];
p[0] = 0;
p[10] += p[1];
p[1] = 0;
p[0] += p[3];
p[1] += p[3];
p[3] = p[0];
p[0] = 0;
p[11] += p[1];
p[1] = 0;
p[0] += p[4];
p[1] += p[4];
p[4] = p[0];
p[0] = 0;
p[12] += p[1];
p[1] = 0;
p[0] += p[5];
p[1] += p[5];
p[5] = p[0];
p[0] = 0;
p[13] += p[1];
p[1] = 0;
p[0] += p[2];
p[1] += p[2];
p[2] = p[0];
p[0] = 0;
p[14] += p[1];
p[1] = 0;
p[0] += p[3];
p[1] += p[3];
p[3] = p[0];
p[0] = 0;
p[15] += p[1];
p[1] = 0;
p[0] += p[4];
p[1] += p[4];
p[4] = p[0];
p[0] = 0;
p[16] += p[1];
p[1] = 0;
p[0] += p[5];
p[1] += p[5];
p[5] = p[0];
p[0] = 0;
p[17] += p[1];
p[1] = 0;
p[0] += p[2];
p[1] += p[2];
p[2] = p[0];
p[0] = 0;
p[18] += p[1];
p[1] = 0;
p[0] += p[3];
p[1] += p[3];
p[3] = p[0];
p[0] = 0;
p[19] += p[1];
p[1] = 0;
p[0] += p[4];
p[1] += p[4];
p[4] = p[0];
p[0] = 0;
p[20] += p[1];
p[1] = 0;
p[0] += p[5];
p[1] += p[5];
p[5] = p[0];
p[0] = 0;
p[21] += p[1];
p[1] = 0;
p[0] += p[2];
p[1] += p[2];
p[2] = p[0];
p[0] = 0;
p[22] += p[1];
p[1] = 0;
p[0] += p[3];
p[1] += p[3];
p[3] = p[0];
p[0] = 0;
p[23] += p[1];
p[1] = 0;
p[0] += p[4];
p[1] += p[4];
p[4] = p[0];
p[0] = 0;
p[24] += p[1];
p[1] = 0;
p[0] += p[5];
p[1] += p[5];
p[5] = p[0];
p[0] = 0;
p[25] += p[1];
p[1] = 0;
p[0] += p[2];
p[1] += p[2];
p[2] = p[0];
p[0] = 0;
p[26] += p[1];
p[1] = 0;
p[0] += p[3];
p[1] += p[3];
p[3] = p[0];
p[0] = 0;
p[27] += p[1];
p[1] = 0;
p[0] += p[4];
p[1] += p[4];
p[4] = p[0];
p[0] = 0;
p[28] += p[1];
p[1] = 0;
p[0] += p[5];
p[1] += p[5];
p[5] = p[0];
p[0] = 0;
p[29] += p[1];
p[1] = 0;
p[0] += p[2];
p[1] += p[2];
p[2] = p[0];
p[0] = 0;
p[30] += p[1];
p[1] = 0;
p[0] += p[3];
p[1] += p[3];
p[3] = p[0];
p[0] = 0;
p[31] += p[1];
p[1] = 0;
p[7] = 0;
p[8] = 0;
p[9] = 0;
p[10] = 0;
p[11] = 0;
p[12] = 0;
p[13] = 0;
p[14] = 0;
p[15] = 0;
p[16] = 0;
p[17] = 0;
p[18] = 0;
p[19] = 0;
p[20] = 0;
p[21] = 0;
p[22] = 0;
p[23] = 0;
p[24] = 0;
p[25] = 0;
p[26] = 0;
p[27] = 0;
p[28] = 0;
p[29] = 0;
p[30] = 0;
p[31] = 0;
p[7] = read();
p += 7;
while (*p != 0) {
    putchar(p[0]);
    p[0] = read();
}
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/asis-ctf-2018-quals/echo/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/asis-ctf-2018-quals/echo/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
