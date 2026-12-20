# Useless

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49832CE154280A55`
> Repository: pwning/public-writeup
> Original path: codegate2018/Useless/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/Useless/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

We were given a URL that didn't seem to do anything other than just a login. We checked the common directories that are mistakenly pushed, such as .git. Once we found that there was a .git directory, we used the tool named GitTools to download and extract the contents of the repository. There was a readme file that explains how the session cookie is made, along with the enc.py that generated the encrypted contents. When we encrypted admin127.0.0.1 string and set the cookie, we were able to retrieve the flag page. We, then, were told to encrypt the following string and the result was the flag.

## Concept

We were given a URL that didn't seem to do anything other than just a login. We checked the common directories that are mistakenly pushed, such as .git. Once we found that there was a .git directory, we used the tool named GitTools to download and extract the contents of the repository. There was a readme file that explains how the session cookie is made, along with the enc.py that generated the encrypted contents. When we encrypted admin127.0.0.1 string and set the cookie, we were able to retrieve the flag page. We, then, were told to encrypt the following string and the result was the flag.

## Objective

Reproduce the documented solution for Useless and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Useless - Misc Challenge
- Useless - Misc Challenge (command 2)

## Tools

file, git

## Phases

### analysis: Useless - Misc Challenge

We were given a URL that didn't seem to do anything other than just a login. We checked the common directories that are mistakenly pushed, such as .git. Once we found that there was a .git directory, we used the tool named GitTools to download and extract the contents of the repository. There was a readme file that explains how the session cookie is made, along with the enc.py that generated the encrypted contents. When we encrypted admin127.0.0.1 string and set the cookie, we were able to retri

Documented artifact:
## algorithm for session cookie  

### Basic
- general user >> username + user IP  
- **admin**        >> admin + 127.0.0.1

### example
- username : `codegate`, IP : `{target_ip}`
- `codegate211.224.255.84` >> (encrypt) >> setting cookie

**Expected:** 7e787c68293431367f6d63236f36694a

### analysis: Useless - Misc Challenge (command 2)

We were given a URL that didn't seem to do anything other than just a login. We checked the common directories that are mistakenly pushed, such as .git. Once we found that there was a .git directory, we used the tool named GitTools to download and extract the contents of the repository. There was a readme file that explains how the session cookie is made, along with the enc.py that generated the encrypted contents. When we encrypted admin127.0.0.1 string and set the cookie, we were able to retri

Documented artifact:
It's_reaLLy_n0nsen5_th4t_I_5p3nt_M0ney_more_7h4n_My_6udg3t.
=> 1678766808377c204d4a062d550c536f3d783868306d262550154b6129702f485378396821494c52171e695d4f16493c79783f681f4e1c411b045e0b227b2443

**Expected:** 7e787c68293431367f6d63236f36694a

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/Useless/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/Useless/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
