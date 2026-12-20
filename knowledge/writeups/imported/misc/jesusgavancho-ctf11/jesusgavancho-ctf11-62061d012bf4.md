# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD157EF72C3A1F25`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/BountyHunter/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/BountyHunter/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

1, enumerate the ports and services 22/tcp ssh 80/tcp http 2,check the web pages and enumerate the web contents /log_submit.php : In this page, we can get some information : there is no database and the output was on the screen. So let's try some SSTI vulners. Then we can get an important hint: [ ] Disable 'test' account Disable nopass That means there would be a test account and no-password!!!! So let's try to find them! But we did not find ant portal, so we guess would be a sub-domain as a portal. unlucky, it would be a rabbit hole. This is a message in XML format So let's try some XXE File Read vulners and just try these blocks. The first line is very similar to what is sent in the POST for BountyHunter, and the last line is the XML data itself. The middle lines are defining an entity which includes the variable &file which is the contents of the /etc/passwd file. This allows the user

## Concept

1, enumerate the ports and services 22/tcp ssh 80/tcp http 2,check the web pages and enumerate the web contents /log_submit.php : In this page, we can get some information : there is no database and the output was on the screen. So let's try some SSTI vulners. Then we can get an important hint: [ ] Disable 'test' account Disable nopass That means there would be a test account and no-password!!!! So let's try to find them! But we did not find ant portal, so we guess would be a sub-domain as a portal. unlucky, it would be a rabbit hole. This is a message in XML format So let's try some XXE File Read vulners and just try these blocks. The first line is very similar to what is sent in the POST for BountyHunter, and the last line is the XML data itself. The middle lines are defining an entity which includes the variable &file which is the contents of the /etc/passwd file. This allows the user

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** resources               [Status: 301, Size: 316, Words: 20, Lines: 10, Duration: 18ms]

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Tasks:

[ ] Disable 'test' account on portal and switch to hashed password. Disable nopass.
[X] Write tracker submit script
[ ] Connect tracker submit script to the database
[X] Fix developer group permissions

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
data=PD94bWwgIHZlcnNpb249IjEuMCIgZW5jb2Rpbmc9IklTTy04ODU5LTEiPz4KCQk8YnVncmVwb3J0PgoJCTx0aXRsZT4xMTwvdGl0bGU%2BCgkJPGN3ZT4xMTwvY3dlPgoJCTxjdnNzPjExPC9jdnNzPgoJCTxyZXdhcmQ%2BMTE8L3Jld2FyZD4KCQk8L2J1Z3JlcG9ydD4%3D

url decode
base64 decode

		
		11
		11
		11
		11

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:

  
  ]>
&xxe;

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:

  
  ]>
		
		&xxe;
		CWE
		9.8
		1,000,000
		

We need to base64 encode and then url encode.

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
sshd:x:111:65534::/run/sshd:/usr/sbin/nologin
systemd-coredump:x:999:999:systemd Core Dumper:/:/usr/sbin/nologin
development:x:1000:1000:Development:/home/development:/bin/bash
lxd:x:998:100::/var/snap/lxd/common/lxd:/bin/false
usbmux:x:112:46:usbmux daemon,,,:/var/lib/usbmux:/usr/sbin/nologin

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/BountyHunter/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/BountyHunter/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
