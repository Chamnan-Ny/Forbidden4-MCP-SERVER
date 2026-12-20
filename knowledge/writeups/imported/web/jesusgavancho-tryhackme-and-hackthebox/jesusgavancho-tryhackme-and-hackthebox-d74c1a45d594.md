# MAL Strings

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9FE6DE7A916C9FD`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: MAL Strings.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/MAL%20Strings.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You are here amongst the Malware series: 3. MP: Strings ﻿What are "strings"?﻿ From a programming perspective, "strings" is the term given for data handled by an application. At a broader view, these pieces of data are used to store information such as text to numerical values. For example, let's say we have an application such as a calculator. A user will have to input two numerical values (e.g. 1 and 5) combined with an operator (e.g. + or plus) addition in this case. These values will be stored as "strings". However "strings" can be stored within the application itself - where no input is necessary from the user. For example, using the example of usernames and passwords is a great represen

## Concept

You are here amongst the Malware series: 3. MP: Strings ﻿What are "strings"?﻿ From a programming perspective, "strings" is the term given for data handled by an application. At a broader view, these pieces of data are used to store information such as text to numerical values. For example, let's say we have an application such as a calculator. A user will have to input two numerical values (e.g. 1 and 5) combined with an operator (e.g. + or plus) addition in this case. These values will be stored as "strings". However "strings" can be stored within the application itself - where no input is necessary from the user. For example, using the example of usernames and passwords is a great represen

## Objective

Reproduce the documented solution for MAL Strings and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Practical: Extracting "strings" From an Application

## Tools

strings, file

## Phases

### exfiltration: Practical: Extracting "strings" From an Application

Download the material attached to the task. It is a little console program I have written in c++ for this example that replicates a login prompt. We will be using Kali Linux. You can use the one provided by TryHackMe for this task or your own. As displayed above, if you were to execute this on Windows you'd be greeted with a prompt asking for a Username and password. The problem is, we don't know what the credentials are but we want to get in! Let's have a look into how the application understan

Documented artifact:
┌──(kali㉿kali)-[~/Downloads/mal_strings]
└─$ strings LoginForm.exe > loginform.txt
                                                                          
┌──(kali㉿kali)-[~/Downloads/mal_strings]
└─$ ls
LoginForm.exe  loginform.txt
                                                                          
┌──(kali㉿kali)-[~/Downloads/mal_strings]
└─$ mousepad loginform.txt

**Expected:** output to the terminal, perhaps we should save it to a file? You can "pipe" (or direct) the output to a file.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `MAL Strings.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/MAL%20Strings.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
