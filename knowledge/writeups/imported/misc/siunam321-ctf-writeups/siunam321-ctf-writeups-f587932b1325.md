# Welcome to Quals

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-665247E27ECF0FFC`
> Repository: siunam321/CTF-Writeups
> Original path: DEF-CON-CTF-Qualifier-2023/Intro/Welcome-to-Quals/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DEF-CON-CTF-Qualifier-2023/Intro/Welcome-to-Quals/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** DEF CON CTF Qualifier 2023
**Difficulty:** 

## Description

517 solves / 10 points Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

517 solves / 10 points Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Welcome to Quals and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

netcat, cyberchef

## Phases

### flag_recovery: Find the flag

In this challenge, we can nc into the challenge: In here, we can enter a payload... Ah... What payload?? Oh! Looks like it's using sh to execute our input. However, our input is rotated?? Let's rotate it back in CyberChef: Yep! ROT13. So, in order to execute arbitrary shell commands, we can rotate our payload first: Nice! Let's find the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:21:37(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:23(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
jubnzv;vq
user
uid=1000(user) gid=1000(user) groups=1000(user)
...
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:41(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
yf -ynu /
total 68K
drwxr-xr-x   1 root root 4.0K May 27 01:33 .
drwxr-xr-x   1 root root 4.0K May 27 01:33 ..
-rwxr-xr-x   1 root root    0 May 27 01:33 .dockerenv
lrwxrwxrwx   1 root root    7 Apr 25 14:03 bin -> usr/bin
drwxr-xr-x   2 root root 4.0K Apr 18  2022 boot
drwxr-xr-x   5 root root  340 May 27 01:33 dev
drwxr-xr-x   1 root root 4.0K May 27 01:33 etc
drwxr-xr-x   2 root root 4.0K Apr 18  2022 home
lrwxrwxrwx   1 root root    7 Apr 25 14:03 lib -> usr/lib
lrwxrwxrwx   1 root root    9 Apr 25 14:03 lib32 -> usr/lib32
lrwxrwxrwx   1 root root    9

### flag_recovery: Find the flag (command 2)

In this challenge, we can nc into the challenge: In here, we can enter a payload... Ah... What payload?? Oh! Looks like it's using sh to execute our input. However, our input is rotated?? Let's rotate it back in CyberChef: Yep! ROT13. So, in order to execute arbitrary shell commands, we can rotate our payload first: Nice! Let's find the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:23:08(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
flagplzzzzz
sh: 1: syntcymmmmm: not found
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:23(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
jubnzv;vq
user
uid=1000(user) gid=1000(user) groups=1000(user)
...
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:41(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
yf -ynu /
total 68K
drwxr-xr-x   1 root root 4.0K May 27 01:33 .
drwxr-xr-x   1 root root 4.0K May 27 01:33 ..
-rwxr-xr-x   1 root root    0 May 27 01:33 .dockerenv
lrwxrwxrwx   1 root root    7 Apr 25 14:03 bin -> usr/bin
drwxr-xr-x   2 root root 4.0K Apr 18  2022 boot
drwxr-xr-x   5 root root  340 May 27 01:33 dev
drwxr-xr-x   1 root root 4.0K May 27 01:33 etc
drwxr-xr-x   2 root root 4.0K Apr 18  2022 home
lrwxrwxrwx   1 root root    7 Apr 25 14:03 lib -> usr/lib
lrwxrwxrwx   1 root root    9 Apr 25 14:03 lib32 -> usr/lib32
lrwxrwxrwx   1 root root    9

### flag_recovery: Find the flag (command 3)

In this challenge, we can nc into the challenge: In here, we can enter a payload... Ah... What payload?? Oh! Looks like it's using sh to execute our input. However, our input is rotated?? Let's rotate it back in CyberChef: Yep! ROT13. So, in order to execute arbitrary shell commands, we can rotate our payload first: Nice! Let's find the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:33:36(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
png /jrypbzr_synt.gkg
<REDACTED_FLAG>
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:23(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
jubnzv;vq
user
uid=1000(user) gid=1000(user) groups=1000(user)
...
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:41(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
yf -ynu /
total 68K
drwxr-xr-x   1 root root 4.0K May 27 01:33 .
drwxr-xr-x   1 root root 4.0K May 27 01:33 ..
-rwxr-xr-x   1 root root    0 May 27 01:33 .dockerenv
lrwxrwxrwx   1 root root    7 Apr 25 14:03 bin -> usr/bin
drwxr-xr-x   2 root root 4.0K Apr 18  2022 boot
drwxr-xr-x   5 root root  340 May 27 01:33 dev
drwxr-xr-x   1 root root 4.0K May 27 01:33 etc
drwxr-xr-x   2 root root 4.0K Apr 18  2022 home
lrwxrwxrwx   1 root root    7 Apr 25 14:03 lib -> usr/lib
lrwxrwxrwx   1 root root    9 Apr 25 14:03 lib32 -> usr/lib32
lrwxrwxrwx   1 root root    9

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DEF-CON-CTF-Qualifier-2023/Intro/Welcome-to-Quals/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DEF-CON-CTF-Qualifier-2023/Intro/Welcome-to-Quals/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
