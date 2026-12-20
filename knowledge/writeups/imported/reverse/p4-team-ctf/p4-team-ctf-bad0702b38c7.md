# Russian threesome, re, 5 solves, 500p

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F773412C007120EC`
> Repository: p4-team/ctf
> Original path: 2020-10-23-hacklu/russian_threesome/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-10-23-hacklu/russian_threesome/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2020 10 23 Hacklu
**Difficulty:** 

## Description

Public 2020 10 23 hacklu write-up for Russian threesome, re, 5 solves, 500p.

## Concept

Public 2020 10 23 hacklu write-up for Russian threesome, re, 5 solves, 500p.

## Objective

Reproduce the documented solution for Russian threesome, re, 5 solves, 500p and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
X/Y/Z = drumsector n
audio X/Y/Z
puts X/Y/Z
gets X/Y/Z
drumsector n = X/Y/Z
shift A, Tn
mov Tn, A
add V, Tn
mov V, Tn
mov V, pc+Tn
mov Tn, V
jmp Tn
mov Tn, pc
jneg Tn
jzer Tn
jpos Tn
halt
and A, Tn
mov B, Tn
sub A, Tn
mov A, Tn
add A, Tn
mov A, Tn + A * B
mul A, Tn
add A, Tn * B

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
ak@ak-VirtualBox:~$ ./emulator magnetic_drum.img 
Добро пожаловать!

Меню:
1. Коробейники
2. Сведения
3. Админка
4. Остановить
3
Введите пароль: Кто хочет много знать, тому мало спать.
<REDACTED_FLAG>

## Source

- Repository: `p4-team/ctf`
- Path: `2020-10-23-hacklu/russian_threesome/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-10-23-hacklu/russian_threesome/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
