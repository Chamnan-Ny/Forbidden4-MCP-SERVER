# ASIS Cyber Security Contest Finals 2014: Secure hobby

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE9E406D40E5F982`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/secure-hobby/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/secure-hobby/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let's connect to the service to see what we're dealing with So we cannot register the username admin. Registering other usernames does work, in which case we are given a key. This key can then be given as input to option two or three: From the output of option two we notice that the key somehow encodes the username (and probably some secret authentication code). It's likely that the secret associated with the admin username contains the flag. Let's load the binary in IDA to see whether we can calculate the key for admin ourselves. We notice that the code appears obfuscated and/or that the executable is packed (IDA detected few functions and the executable is not importing many API functions). Running strings on the executable reveals that it's packed with UPX. We can easily unpack this using public UPX tools. Now we get a normal looking executable in IDA. After some reversing, we have th

## Concept

Let's connect to the service to see what we're dealing with So we cannot register the username admin. Registering other usernames does work, in which case we are given a key. This key can then be given as input to option two or three: From the output of option two we notice that the key somehow encodes the username (and probably some secret authentication code). It's likely that the secret associated with the admin username contains the flag. Let's load the binary in IDA to see whether we can calculate the key for admin ourselves. We notice that the code appears obfuscated and/or that the executable is packed (IDA detected few functions and the executable is not importing many API functions). Running strings on the executable reveals that it's packed with UPX. We can easily unpack this using public UPX tools. Now we get a normal looking executable in IDA. After some reversing, we have th

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Secure hobby and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)
- The Challenge

## Tools

netcat, python, strings, file

## Phases

### analysis: Write-up

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc hobby unxz hobby Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
file hobby_8524ad2ae5fde9a43d7e6b1956c8099b
hobby_8524ad2ae5fde9a43d7e6b1956c8099b: xz compressed data
```

### analysis: Write-up (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc hobby unxz hobby Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
7z x hobby_8524ad2ae5fde9a43d7e6b1956c8099b
```

### analysis: Write-up (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc hobby unxz hobby Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
file hobby
hobby: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, stripped
```

### analysis: The Challenge

Let's connect to the service to see what we're dealing with So we cannot register the username admin. Registering other usernames does work, in which case we are given a key. This key can then be given as input to option two or three: From the output of option two we notice that the key somehow encodes the username (and probably some secret authentication code). It's likely that the secret associated with the admin username contains the flag. Let's load the binary in IDA to see whether we can ca

```bash
nc asis-ctf.ir 12439
-------------------------------------------------
| 	Welcome to Super Secure Auth Engine	|
-------------------------------------------------

1) Register
2) Login check
3) Show my secret

Enjoy ;)
1
Enter username: admin
Kidding Me? :(
```

**Expected:** 2
Enter key: 6147466a6132356862584e306557786c95a6d58cd2be3f87ff4a27e51afaff87
OK
User hacknamstyle authenticated

[..]

3
Enter key: 6147466a6132356862584e306557786c95a6d58cd2be3f87ff4a27e51afaff87
You don't have any secret! :(
...
[+] Key for admin is 4147466b62576c7503812bbd45e23c059a0eab18e936b7ed
[+] Secret of admin: ASIS_65cc76f02093977bfd7629086e813666

### analysis: The Challenge (command 2)

Let's connect to the service to see what we're dealing with So we cannot register the username admin. Registering other usernames does work, in which case we are given a key. This key can then be given as input to option two or three: From the output of option two we notice that the key somehow encodes the username (and probably some secret authentication code). It's likely that the secret associated with the admin username contains the flag. Let's load the binary in IDA to see whether we can ca

```bash
Enter username: hacknamstyle
Your key for login is: 6147466a6132356862584e306557786c95a6d58cd2be3f87ff4a27e51afaff87
```

**Expected:** 2
Enter key: 6147466a6132356862584e306557786c95a6d58cd2be3f87ff4a27e51afaff87
OK
User hacknamstyle authenticated

[..]

3
Enter key: 6147466a6132356862584e306557786c95a6d58cd2be3f87ff4a27e51afaff87
You don't have any secret! :(
...
[+] Key for admin is 4147466b62576c7503812bbd45e23c059a0eab18e936b7ed
[+] Secret of admin: ASIS_65cc76f02093977bfd7629086e813666

### analysis: The Challenge (command 3)

Let's connect to the service to see what we're dealing with So we cannot register the username admin. Registering other usernames does work, in which case we are given a key. This key can then be given as input to option two or three: From the output of option two we notice that the key somehow encodes the username (and probably some secret authentication code). It's likely that the secret associated with the admin username contains the flag. Let's load the binary in IDA to see whether we can ca

```bash
strings hobby | grep -i upx
UPX!
$Info: This file is packed with the UPX executable packer http://upx.sf.net $
$Id: UPX 3.08 Copyright (C) 1996-2011 the UPX Team. All Rights Reserved. $
UPX!u
UPX!
UPX!
```

**Expected:** 2
Enter key: 6147466a6132356862584e306557786c95a6d58cd2be3f87ff4a27e51afaff87
OK
User hacknamstyle authenticated

[..]

3
Enter key: 6147466a6132356862584e306557786c95a6d58cd2be3f87ff4a27e51afaff87
You don't have any secret! :(
...
[+] Key for admin is 4147466b62576c7503812bbd45e23c059a0eab18e936b7ed
[+] Secret of admin: ASIS_65cc76f02093977bfd7629086e813666

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/secure-hobby/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/secure-hobby/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
