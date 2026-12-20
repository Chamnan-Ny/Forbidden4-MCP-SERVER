# useless

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3D4567AC8367DB5`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/General-Skills/useless/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/General-Skills/useless/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for useless and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

file

## Phases

### flag_recovery: Find the flag

In this challenge, we can connect to the instance via SSH: In the home directory, we found Bash script file called useless: useless: This Bash script needs to provide 3 parameters: If we don't provide any parameter, it'll output: Read the code first. If we provided 3 parameters but not add/sub/div/mul, it'll output: Read the manual. Hmm... Read the manual? To do so, I'll use a command called man, which is a command to read manuals: Oh! We found the flag! Flag: <REDACTED_FLAG>

```bash
#!/bin/bash
# Basic mathematical operations via command-line arguments

if [ $# != 3 ]
then
  echo "Read the code first"
else
	if [[ "$1" == "add" ]]
	then
	  sum=$(( $2 + $3 ))
	  echo "The Sum is: $sum"

	elif [[ "$1" == "sub" ]]
	then
	  sub=$(( $2 - $3 ))
	  echo "The Substract is: $sub"

	elif [[ "$1" == "div" ]]
	then
	  div=$(( $2 / $3 ))
	  echo "The quotient is: $div"

	elif [[ "$1" == "mul" ]]
	then
	  mul=$(( $2 * $3 ))
	  echo "The product is: $mul"

	else
	  echo "Read the manual"

	fi
fi
```

**Expected:** ┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/Java-Code-Analysis!?!/src)-[2023.03.16|15:15:08(HKT)]
└> ssh -p 51324 picoplayer@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:51324 ([{target_ip}]:51324)' can't be established.
ED25519 key fingerprint is SHA256:ves7M6DhshpiJSsScBWo3n34oOFTUXvLZqPyqLWeTHk.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:51324' (ED25519) to the list of known hosts.
picoplayer@saturn.picoctf.net's password: 
<REDACTED_SECRET>
picoplayer@challenge:~$
...
picoplayer@challenge:~$ ls -lah
total 16K
drwxr-xr-x 1 picoplayer picoplayer   20 Mar 16 07:16 .
drwxr-xr-x 1 root       root         24 Mar 16 02:30 ..
-rw-r--r-- 1 picoplayer picoplayer  220 Feb 25  2020 .bash_logout
-rw-r--r-- 1 picoplayer picoplayer 3.7K Feb 25  2020 .bashrc
drwx------ 2 picoplayer picoplayer   34 Mar 16 07:16 .cache
-rw-r--r-- 1 picoplayer picoplayer  807 Feb 25  2020 .profile
-rwxr-xr-x 1 root       root        517 Mar 16 01:30 useless

### flag_recovery: Find the flag (command 2)

In this challenge, we can connect to the instance via SSH: In the home directory, we found Bash script file called useless: useless: This Bash script needs to provide 3 parameters: If we don't provide any parameter, it'll output: Read the code first. If we provided 3 parameters but not add/sub/div/mul, it'll output: Read the manual. Hmm... Read the manual? To do so, I'll use a command called man, which is a command to read manuals: Oh! We found the flag! Flag: <REDACTED_FLAG>

```bash
./useless
```

**Expected:** ┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/Java-Code-Analysis!?!/src)-[2023.03.16|15:15:08(HKT)]
└> ssh -p 51324 picoplayer@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:51324 ([{target_ip}]:51324)' can't be established.
ED25519 key fingerprint is SHA256:ves7M6DhshpiJSsScBWo3n34oOFTUXvLZqPyqLWeTHk.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:51324' (ED25519) to the list of known hosts.
picoplayer@saturn.picoctf.net's password: 
<REDACTED_SECRET>
picoplayer@challenge:~$
...
picoplayer@challenge:~$ ls -lah
total 16K
drwxr-xr-x 1 picoplayer picoplayer   20 Mar 16 07:16 .
drwxr-xr-x 1 root       root         24 Mar 16 02:30 ..
-rw-r--r-- 1 picoplayer picoplayer  220 Feb 25  2020 .bash_logout
-rw-r--r-- 1 picoplayer picoplayer 3.7K Feb 25  2020 .bashrc
drwx------ 2 picoplayer picoplayer   34 Mar 16 07:16 .cache
-rw-r--r-- 1 picoplayer picoplayer  807 Feb 25  2020 .profile
-rwxr-xr-x 1 root       root        517 Mar 16 01:30 useless

### flag_recovery: Find the flag (command 3)

In this challenge, we can connect to the instance via SSH: In the home directory, we found Bash script file called useless: useless: This Bash script needs to provide 3 parameters: If we don't provide any parameter, it'll output: Read the code first. If we provided 3 parameters but not add/sub/div/mul, it'll output: Read the manual. Hmm... Read the manual? To do so, I'll use a command called man, which is a command to read manuals: Oh! We found the flag! Flag: <REDACTED_FLAG>

Documented artifact:
picoplayer@challenge:~$ man useless

useless
     useless, — This is a simple calculator script

SYNOPSIS
     useless, [add sub mul div] number1 number2

DESCRIPTION
     Use the useless, macro to make simple calulations like addition,subtraction, multiplica‐
     tion and division.

Examples
     ./useless add 1 2
       This will add 1 and 2 and return 3

     ./useless mul 2 3
       This will return 6 as a product of 2 and 3

     ./useless div 6 3
       This will return 2 as a quotient of 6 and 3

     ./useless sub 6 5
       This will return 1 as a remainder of substraction of 5 from 6

Authors
     This script was designed and developed by Cylab Africa

     <REDACTED_FLAG>

**Expected:** ┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/Java-Code-Analysis!?!/src)-[2023.03.16|15:15:08(HKT)]
└> ssh -p 51324 picoplayer@saturn.picoctf.net
The authenticity of host '[saturn.picoctf.net]:51324 ([{target_ip}]:51324)' can't be established.
ED25519 key fingerprint is SHA256:ves7M6DhshpiJSsScBWo3n34oOFTUXvLZqPyqLWeTHk.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[saturn.picoctf.net]:51324' (ED25519) to the list of known hosts.
picoplayer@saturn.picoctf.net's password: 
<REDACTED_SECRET>
picoplayer@challenge:~$
...
picoplayer@challenge:~$ ls -lah
total 16K
drwxr-xr-x 1 picoplayer picoplayer   20 Mar 16 07:16 .
drwxr-xr-x 1 root       root         24 Mar 16 02:30 ..
-rw-r--r-- 1 picoplayer picoplayer  220 Feb 25  2020 .bash_logout
-rw-r--r-- 1 picoplayer picoplayer 3.7K Feb 25  2020 .bashrc
drwx------ 2 picoplayer picoplayer   34 Mar 16 07:16 .cache
-rw-r--r-- 1 picoplayer picoplayer  807 Feb 25  2020 .profile
-rwxr-xr-x 1 root       root        517 Mar 16 01:30 useless

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/General-Skills/useless/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/General-Skills/useless/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
