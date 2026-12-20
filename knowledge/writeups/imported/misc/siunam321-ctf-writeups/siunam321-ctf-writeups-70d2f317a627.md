# Chm0d

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C621B625C2FC731E`
> Repository: siunam321/CTF-Writeups
> Original path: HeroCTF-v5/System/Chm0d/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/System/Chm0d/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

227 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

227 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Chm0d and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

file

## Phases

### enumeration: Enumeration

In this challenge, we can SSH into user: In /, we can see there's a flag.txt: However, it's permission is set to nothing (----------). Hmm... Can we use the chmod binary to change it's permission? Uhh... What? We can't use /bin/chmod... Now, I wonder if we can transfer the chmod binary... However, I tried to find a static version of chmod or trying to get busybox to the instance machine, no dice... After fumbling around, I started to search: "linux chmod alternative", and I found this StackExcha

```bash
user@<REDACTED_HASH>:~$ ls -lah /flag.txt
---------- 1 user user 40 May 12 11:43 /flag.txt
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/System/Chm0d)-[2023.05.13|15:31:37(HKT)]
└> ssh user@dyn-01.heroctf.fr -p 10937
[...]
user@dyn-01.heroctf.fr's password: 
<REDACTED_SECRET>
user@abd21caf673f9e58806b515153437124:~$ whoami;hostname;id
user
abd21caf673f9e58806b515153437124
uid=1000(user) gid=1000(user) groups=1000(user)

### enumeration: Enumeration (command 2)

In this challenge, we can SSH into user: In /, we can see there's a flag.txt: However, it's permission is set to nothing (----------). Hmm... Can we use the chmod binary to change it's permission? Uhh... What? We can't use /bin/chmod... Now, I wonder if we can transfer the chmod binary... However, I tried to find a static version of chmod or trying to get busybox to the instance machine, no dice... After fumbling around, I started to search: "linux chmod alternative", and I found this StackExcha

```bash
user@abd21caf673f9e58806b515153437124:~$ ls -lah /bin/chmod
---------- 1 root root 63K Sep 24  2020 /bin/chmod
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/System/Chm0d)-[2023.05.13|15:31:37(HKT)]
└> ssh user@dyn-01.heroctf.fr -p 10937
[...]
user@dyn-01.heroctf.fr's password: 
<REDACTED_SECRET>
user@abd21caf673f9e58806b515153437124:~$ whoami;hostname;id
user
abd21caf673f9e58806b515153437124
uid=1000(user) gid=1000(user) groups=1000(user)

### enumeration: Enumeration (command 3)

In this challenge, we can SSH into user: In /, we can see there's a flag.txt: However, it's permission is set to nothing (----------). Hmm... Can we use the chmod binary to change it's permission? Uhh... What? We can't use /bin/chmod... Now, I wonder if we can transfer the chmod binary... However, I tried to find a static version of chmod or trying to get busybox to the instance machine, no dice... After fumbling around, I started to search: "linux chmod alternative", and I found this StackExcha

```bash
user@66282c22a4a04940a6f4bc1fbf3923e8:~$ which perl
/usr/bin/perl
```

**Expected:** ┌[siunam♥earth]-(~/ctf/HeroCTF-v5/System/Chm0d)-[2023.05.13|15:31:37(HKT)]
└> ssh user@dyn-01.heroctf.fr -p 10937
[...]
user@dyn-01.heroctf.fr's password: 
<REDACTED_SECRET>
user@abd21caf673f9e58806b515153437124:~$ whoami;hostname;id
user
abd21caf673f9e58806b515153437124
uid=1000(user) gid=1000(user) groups=1000(user)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HeroCTF-v5/System/Chm0d/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/System/Chm0d/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
