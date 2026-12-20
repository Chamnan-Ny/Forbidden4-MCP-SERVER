# oemu (1000pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8056437236E3AC7B`
> Repository: pwning/public-writeup
> Original path: codegate2015/pwn1000-oemu/writeup.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/pwn1000-oemu/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Codegate 2015
**Difficulty:** 

## Description

At first glance, this challenge probably implements a VM of some sort due to the string *Initialize virtual memory*. We also see that it reads in a key, does some stuff, prints *[OK]*, and then does int 3. When we connect to the service however, we get a prompt so there is probably a signal handler for the int 3. Looking at the xrefs to *sigaction* and *signal* we find a handler for *SIGTRAP* at 0x401702. The first thing the signal handler does is subtract one from the RIP in context. This effective causes the program is inifinitely loop by executing the int 3. Then based on the return value of 0x401178, it may exit the program. The function at 0x401178 appears to be the main logic for the p

## Concept

At first glance, this challenge probably implements a VM of some sort due to the string *Initialize virtual memory*. We also see that it reads in a key, does some stuff, prints *[OK]*, and then does int 3. When we connect to the service however, we get a prompt so there is probably a signal handler for the int 3. Looking at the xrefs to *sigaction* and *signal* we find a handler for *SIGTRAP* at 0x401702. The first thing the signal handler does is subtract one from the RIP in context. This effective causes the program is inifinitely loop by executing the int 3. Then based on the return value of 0x401178, it may exit the program. The function at 0x401178 appears to be the main logic for the p

## Objective

Reproduce the documented solution for oemu (1000pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

gdb, strings

## Phases

### exploitation: Solution

At first glance, this challenge probably implements a VM of some sort due to the string *Initialize virtual memory*. We also see that it reads in a key, does some stuff, prints *[OK]*, and then does int 3. When we connect to the service however, we get a prompt so there is probably a signal handler for the int 3. Looking at the xrefs to *sigaction* and *signal* we find a handler for *SIGTRAP* at 0x401702. The first thing the signal handler does is subtract one from the RIP in context. This effec

Documented artifact:
v11 = sub_401B6E(&stru_65BC90, var_9C);
    v12 = sub_401B6E(&stru_65BC90, var_98);
    sub_401C28(&stru_65BC90, var_98, v12 - v11, 1);
    if ( (signed int)sub_401B6E(&stru_65BC90, var_98) <= 0 )
        dword_65BCA8 = v20;

**Expected:** [a]=122 [b]=0 
[a]=122 [b]=100 ('d')
[a]=122 [b]=101 ('e')
[a]=122 [b]=103 ('g')
[a]=122 [b]=104 ('h')
[a]=122 [b]=105 ('i')
[a]=122 [b]=112 ('p')
[a]=122 [b]=113 ('q')
[a]=122 [b]=115 ('s')
[a]=122 [b]=122
[a]=122 [b]=200
...
debug#login
...
admin!1234

### exploitation: Solution (command 2)

At first glance, this challenge probably implements a VM of some sort due to the string *Initialize virtual memory*. We also see that it reads in a key, does some stuff, prints *[OK]*, and then does int 3. When we connect to the service however, we get a prompt so there is probably a signal handler for the int 3. Looking at the xrefs to *sigaction* and *signal* we find a handler for *SIGTRAP* at 0x401702. The first thing the signal handler does is subtract one from the RIP in context. This effec

Documented artifact:
de
dm
ex
ge
he
in
pi
qu
se

**Expected:** [a]=122 [b]=0 
[a]=122 [b]=100 ('d')
[a]=122 [b]=101 ('e')
[a]=122 [b]=103 ('g')
[a]=122 [b]=104 ('h')
[a]=122 [b]=105 ('i')
[a]=122 [b]=112 ('p')
[a]=122 [b]=113 ('q')
[a]=122 [b]=115 ('s')
[a]=122 [b]=122
[a]=122 [b]=200
...
debug#login
...
admin!1234

### exploitation: Solution (command 3)

At first glance, this challenge probably implements a VM of some sort due to the string *Initialize virtual memory*. We also see that it reads in a key, does some stuff, prints *[OK]*, and then does int 3. When we connect to the service however, we get a prompt so there is probably a signal handler for the int 3. Looking at the xrefs to *sigaction* and *signal* we find a handler for *SIGTRAP* at 0x401702. The first thing the signal handler does is subtract one from the RIP in context. This effec

Documented artifact:
push 0x00 [x10]
push 0x03
push address of "sh\0"
push 0x3B
syscall

**Expected:** [a]=122 [b]=0 
[a]=122 [b]=100 ('d')
[a]=122 [b]=101 ('e')
[a]=122 [b]=103 ('g')
[a]=122 [b]=104 ('h')
[a]=122 [b]=105 ('i')
[a]=122 [b]=112 ('p')
[a]=122 [b]=113 ('q')
[a]=122 [b]=115 ('s')
[a]=122 [b]=122
[a]=122 [b]=200
...
debug#login
...
admin!1234

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2015/pwn1000-oemu/writeup.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/pwn1000-oemu/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
