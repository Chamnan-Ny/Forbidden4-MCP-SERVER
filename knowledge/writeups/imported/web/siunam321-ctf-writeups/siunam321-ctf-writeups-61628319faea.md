# Developing a custom gadget chain for Java deserialization

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E3E4F0CAB3383BC`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Insecure-Deserialization/Deserial-8/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Insecure-Deserialization/Deserial-8/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Developing a custom gadget chain for Java deserialization! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Developing a custom gadget chain for Java deserialization! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Objective

Reproduce the documented solution for Developing a custom gadget chain for Java deserialization and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, wget, python, file

## Phases

### exploitation: Exploitation

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, it'll set a new session cookie: It has = in the last 2 characters of the cookie, which means it's encoded in base64. Let's decode that: As you can see, the first 2 bytes are ac ed, which is a serialized Java objects. View source page: In here, we see there is an element, which points to /backup/AccessTokenUser.java. Let's download that Java source file via wget: AccessTokenUser.java: Let's break it down: There is a cl

Documented artifact:
rO0ABXNyAC9sYWIuYWN0aW9ucy5jb21tb24uc2VyaWFsaXphYmxlLkFjY2Vzc1Rva2VuVXNlchlR/OUSJ6mBAgACTAALYWNjZXNzVG9rZW50ABJMamF2YS9sYW5nL1N0cmluZztMAAh1c2VybmFtZXEAfgABeHB0ACBiemhpYTZ6NDNxNHR2YXc1NGJzdnFkb2N4czg2YjFrdHQABndpZW5lcg==

**Expected:** we see there is an element, which points to /backup/AccessTokenUser.

### exploitation: Exploitation (command 2)

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, it'll set a new session cookie: It has = in the last 2 characters of the cookie, which means it's encoded in base64. Let's decode that: As you can see, the first 2 bytes are ac ed, which is a serialized Java objects. View source page: In here, we see there is an element, which points to /backup/AccessTokenUser.java. Let's download that Java source file via wget: AccessTokenUser.java: Let's break it down: There is a cl

```bash
╭─root at siunam in ~/ctf/Portswigger-Labs/Insecure-Deserialization 2023-01-12 - 16:57:04
╰─○ echo 'rO0ABXNyAC9sYWIuYWN0aW9ucy5jb21tb24uc2VyaWFsaXphYmxlLkFjY2Vzc1Rva2VuVXNlchlR/OUSJ6mBAgACTAALYWNjZXNzVG9rZW50ABJMamF2YS9sYW5nL1N0cmluZztMAAh1c2VybmFtZXEAfgABeHB0ACBiemhpYTZ6NDNxNHR2YXc1NGJzdnFkb2N4czg2YjFrdHQABndpZW5lcg==' | base64 -d | xxd
00000000: aced 0005 7372 002f 6c61 622e 6163 7469  ....sr./lab.acti
00000010: 6f6e 732e 636f 6d6d 6f6e 2e73 6572 6961  ons.common.seria
00000020: 6c69 7a61 626c 652e 4163 6365 7373 546f  lizable.AccessTo
00000030: 6b65 6e55 7365 7219 51fc e512 27a9 8102  kenUser.Q...'...
00000040: 0002 4c00 0b61 6363 6573 7354 6f6b 656e  ..L..accessToken
00000050: 7400 124c 6a61 7661 2f6c 616e 672f 5374  t..Ljava/lang/St
00000060: 7269 6e67 3b4c 0008 7573 6572 6e61 6d65  ring;L..username
00000070: 7100 7e00 0178 7074 0020 627a 6869 6136  q.~..xpt. bzhia6
00000080: 7a34 3371 3474 7661 7735 3462 7376 7164  z43q4tvaw54bsvqd
00000090: 6f63 7873 3836 6231 6b74 7400 0677 6965  ocxs86b1ktt..wie
000000a0: 6e65 72                                  ner
```

**Expected:** we see there is an element, which points to /backup/AccessTokenUser.

### exploitation: Exploitation (command 3)

Login as user wiener: Burp Suite HTTP history: When we successfully logged in, it'll set a new session cookie: It has = in the last 2 characters of the cookie, which means it's encoded in base64. Let's decode that: As you can see, the first 2 bytes are ac ed, which is a serialized Java objects. View source page: In here, we see there is an element, which points to /backup/AccessTokenUser.java. Let's download that Java source file via wget: AccessTokenUser.java: Let's break it down: There is a cl

Documented artifact:
Example user -->

**Expected:** we see there is an element, which points to /backup/AccessTokenUser.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Insecure-Deserialization/Deserial-8/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Insecure-Deserialization/Deserial-8/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
