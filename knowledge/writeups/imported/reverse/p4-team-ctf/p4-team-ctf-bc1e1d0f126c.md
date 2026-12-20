# Binary (RE)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45F107C958FB9045`
> Repository: p4-team/ctf
> Original path: 2018-09-13_scs-ctf/re_binary/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-13_scs-ctf/re_binary/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2018 09 13 Scs CTF
**Difficulty:** 

## Description

Public 2018 09 13 scs ctf write-up for Binary (RE).

## Concept

Public 2018 09 13 scs ctf write-up for Binary (RE).

## Objective

Reproduce the documented solution for Binary (RE) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ╭─msm@europa /home/msm/p4/binary
╰─$ ./main
Podaj hasło, żeby przejść dalej:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
╭─msm@europa /home/msm/p4/binary
╰─$ ./main
Podaj hasło, żeby przejść dalej:
password123
password123 pmelabkzsdtłk?yż - 0
Hasło błędne. Spróbuj ponownie.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
╭─msm@europa /home/msm/p4/binary
╰─$ ./main
Podaj hasło, żeby przejść dalej:
pmelabkzsdtłk?yż
pmelabkzsdtłk?yż pmelabkzsdtłk?yż - 1
Hasło poprawne. Przechodzisz dalej.

## Source

- Repository: `p4-team/ctf`
- Path: `2018-09-13_scs-ctf/re_binary/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-13_scs-ctf/re_binary/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
