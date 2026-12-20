# Revenge of Pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C64301848DC4BC2`
> Repository: david942j/ctf-writeups
> Original path: hitcon-2020/revenge_of_pwn/release/README.md
> Source: https://github.com/david942j/ctf-writeups/blob/a4d086684a939000286d0876dd29463ccdceea2e/hitcon-2020/revenge_of_pwn/release/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Hitcon 2020
**Difficulty:** 

## Description

exploit.py is able to exploit chal/vuln. Now you have the chance to *replace* the binary listening on 1337 port, and you need to pwn the script who is pwning your binary! The flag is located at /home/deploy/flag, which is readable by exploit.py.

## Concept

exploit.py is able to exploit chal/vuln. Now you have the chance to *replace* the binary listening on 1337 port, and you need to pwn the script who is pwning your binary! The flag is located at /home/deploy/flag, which is readable by exploit.py.

## Objective

Reproduce the documented solution for Revenge of Pwn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How This Challenge Work
- How This Challenge Work (command 2)

## Tools

file

## Phases

### analysis: How This Challenge Work

exploit.py is able to exploit chal/vuln. Now you have the chance to *replace* the binary listening on 1337 port, and you need to pwn the script who is pwning your binary! The flag is located at /home/deploy/flag, which is readable by exploit.py.

Documented artifact:
exploit.py --- pwn --->   chal/vuln
                       127.0.0.1:1337

### analysis: How This Challenge Work (command 2)

exploit.py is able to exploit chal/vuln. Now you have the chance to *replace* the binary listening on 1337 port, and you need to pwn the script who is pwning your binary! The flag is located at /home/deploy/flag, which is readable by exploit.py.

Documented artifact:
exploit.py --- (will try to) pwn --->  
    ^                                     127.0.0.1:1337
    |
    |
you need to pwn this

## Source

- Repository: `david942j/ctf-writeups`
- Path: `hitcon-2020/revenge_of_pwn/release/README.md`
- Commit: `a4d086684a939000286d0876dd29463ccdceea2e`
- URL: https://github.com/david942j/ctf-writeups/blob/a4d086684a939000286d0876dd29463ccdceea2e/hitcon-2020/revenge_of_pwn/release/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
