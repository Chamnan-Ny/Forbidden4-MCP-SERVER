# Useless returnz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05A26BBC4C535245`
> Repository: pwning/public-writeup
> Original path: codegate2018/Useless returnz/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/Useless%20returnz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

We are provided with the following hint: The previous challenge, Useless, provided us with a python script that used a fixed key and IV to encrypt a string. If we encrypt the string admin127.0.0.1, we can send it as our session id and get a flag. For this challenge, we no longer assume the key is fixed. So we need to find a way to use the python script and the server to encrypt the admin session string. A quick read of the python script reveals a block cipher with CBC. While the block cipher may be broken in some way, we instead focus on CBC and finding ways to use the server as an encryption oracle. One thing that we noticed is that the server respects the X-Forwarded-For header. This allows us to inject arbitrary text into the session during login, which will get encrypted and sent back to us as a cookie. We used this to generate a valid admin cookie by creating the user admin127 and s

## Concept

We are provided with the following hint: The previous challenge, Useless, provided us with a python script that used a fixed key and IV to encrypt a string. If we encrypt the string admin127.0.0.1, we can send it as our session id and get a flag. For this challenge, we no longer assume the key is fixed. So we need to find a way to use the python script and the server to encrypt the admin session string. A quick read of the python script reveals a block cipher with CBC. While the block cipher may be broken in some way, we instead focus on CBC and finding ways to use the server as an encryption oracle. One thing that we noticed is that the server respects the X-Forwarded-For header. This allows us to inject arbitrary text into the session during login, which will get encrypted and sent back to us as a cookie. We used this to generate a valid admin cookie by creating the user admin127 and s

## Objective

Reproduce the documented solution for Useless returnz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Useless returnz - Misc Challenge
- Useless returnz - Misc Challenge (command 2)
- Useless returnz - Misc Challenge (command 3)

## Tools

curl, python

## Phases

### analysis: Useless returnz - Misc Challenge

We are provided with the following hint: The previous challenge, Useless, provided us with a python script that used a fixed key and IV to encrypt a string. If we encrypt the string admin127.0.0.1, we can send it as our session id and get a flag. For this challenge, we no longer assume the key is fixed. So we need to find a way to use the python script and the server to encrypt the admin session string. A quick read of the python script reveals a block cipher with CBC. While the block cipher may

```bash
curl -v http://{target_ip}/login -d username=admin127 -d password=<REDACTED_SECRET> -H ‘X-Forwarded-For: .0.0.1xxxxxxxxxxxx’
< Set-Cookie: useless_session_id=5e0a4973106c3f776b1877611a222b5e350a22730e18774a2f5567701e262f4c220a7c734a52600a; Path=/
```

**Expected:** I don't know the cipher Key, but I can login as admin using "Useless" challenge!
http://{target_ip}
...
160a6373116a7f131d314e6a102821457f0a2373554550303b53573a1a222b22

### analysis: Useless returnz - Misc Challenge (command 2)

We are provided with the following hint: The previous challenge, Useless, provided us with a python script that used a fixed key and IV to encrypt a string. If we encrypt the string admin127.0.0.1, we can send it as our session id and get a flag. For this challenge, we no longer assume the key is fixed. So we need to find a way to use the python script and the server to encrypt the admin session string. A quick read of the python script reveals a block cipher with CBC. While the block cipher may

Documented artifact:
Encrypt the below plain text in { } with key, and Auth IT!
<REDACTED_FLAG>

**Expected:** I don't know the cipher Key, but I can login as admin using "Useless" challenge!
http://{target_ip}
...
160a6373116a7f131d314e6a102821457f0a2373554550303b53573a1a222b22

### analysis: Useless returnz - Misc Challenge (command 3)

We are provided with the following hint: The previous challenge, Useless, provided us with a python script that used a fixed key and IV to encrypt a string. If we encrypt the string admin127.0.0.1, we can send it as our session id and get a flag. For this challenge, we no longer assume the key is fixed. So we need to find a way to use the python script and the server to encrypt the admin session string. A quick read of the python script reveals a block cipher with CBC. While the block cipher may

```bash
curl -v http://{target_ip}/login -d username=a723 -d password=<REDACTED_SECRET> -H ‘X-Forwarded-For: 0xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx’
< Set-Cookie: useless_session_id=080a40731d732f6e764035725169605a210a69731d5a2f47764035725169605a210a69731d5a2f4772532c7f576f66472d0a6e730a487204; Path=/
```

**Expected:** I don't know the cipher Key, but I can login as admin using "Useless" challenge!
http://{target_ip}
...
160a6373116a7f131d314e6a102821457f0a2373554550303b53573a1a222b22

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/Useless returnz/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/Useless%20returnz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
