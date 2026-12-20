# Baby's First Heartbleed

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F98A040E5496BC8E`
> Repository: siunam321/CTF-Writeups
> Original path: NahamCon-EU-CTF-2022/Warmups/Babys-First-Heartbleed/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-EU-CTF-2022/Warmups/Babys-First-Heartbleed/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** NahamCon EU CTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ Challenge difficulty: Easy

## Objective

Reproduce the documented solution for Baby's First Heartbleed and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find The Flag
- Find The Flag (command 2)
- Find The Flag (command 3)

## Tools

netcat, python, docker

## Phases

### flag_recovery: Find The Flag

Let's use nc(Netcat) to connect to the docker instance! Hmm... Let's type apple: The length of '5' is 1, we can use python3 to verify that: Wait what?? Umm... What if I typed the length more than 5? Let's try again: Hmm... Looks like the STRING ['apple'] is useless, and we can leak something interesting in LENGTH ['x']! How about we type 1337 in the length? Oh!! We leaked the flag! Flag: <REDACTED_FLAG>

Documented artifact:
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Baby's-First-Heartbleed]
└─# nc challenge.nahamcon.com 31305

===============================================================================
     _   _ _____    _    ____ _____ ____  _     _____ _____ ____  
    | | | | ____|  / \  |  _ \_   _| __ )| |   | ____| ____|  _ \ 
    | |_| |  _|   / _ \ | |_) || | |  _ \| |   |  _| |  _| | | | |
    |  _  | |___ / ___ \|  _ < | | | |_) | |___| |___| |___| |_| |
    |_| |_|_____/_/   \_\_| \_\|_| |____/|_____|_____|_____|____/ 
                                                                      
===============================================================================

THANK YOU FOR CONNECTING TO THE SERVER. . .

TO VERIFY IF THE SERVER IS STILL THERE, PLEASE SUPPLY A STRING.

STRING ['apple']:

**Expected:** STRING ['apple']: apple
LENGTH ['5']:
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Baby's-First-Heartbleed]
└─# python3
[...]
>>> len('5')
1

### flag_recovery: Find The Flag (command 2)

Let's use nc(Netcat) to connect to the docker instance! Hmm... Let's type apple: The length of '5' is 1, we can use python3 to verify that: Wait what?? Umm... What if I typed the length more than 5? Let's try again: Hmm... Looks like the STRING ['apple'] is useless, and we can leak something interesting in LENGTH ['x']! How about we type 1337 in the length? Oh!! We leaked the flag! Flag: <REDACTED_FLAG>

Documented artifact:
LENGTH ['5']: 1

... THE SERVER RETURNED:

a

TO VERIFY IF THE SERVER IS STILL THERE, PLEASE SUPPLY A STRING.

STRING ['apple']:

**Expected:** STRING ['apple']: apple
LENGTH ['5']:
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Baby's-First-Heartbleed]
└─# python3
[...]
>>> len('5')
1

### flag_recovery: Find The Flag (command 3)

Let's use nc(Netcat) to connect to the docker instance! Hmm... Let's type apple: The length of '5' is 1, we can use python3 to verify that: Wait what?? Umm... What if I typed the length more than 5? Let's try again: Hmm... Looks like the STRING ['apple'] is useless, and we can leak something interesting in LENGTH ['x']! How about we type 1337 in the length? Oh!! We leaked the flag! Flag: <REDACTED_FLAG>

Documented artifact:
STRING ['apple']: apple
LENGTH ['5']: 10

... THE SERVER RETURNED:

apple@appl

**Expected:** STRING ['apple']: apple
LENGTH ['5']:
...
┌──(root🌸siunam)-[~/ctf/NahamCon-EU-CTF-2022/Warmups/Baby's-First-Heartbleed]
└─# python3
[...]
>>> len('5')
1

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `NahamCon-EU-CTF-2022/Warmups/Babys-First-Heartbleed/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/NahamCon-EU-CTF-2022/Warmups/Babys-First-Heartbleed/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
