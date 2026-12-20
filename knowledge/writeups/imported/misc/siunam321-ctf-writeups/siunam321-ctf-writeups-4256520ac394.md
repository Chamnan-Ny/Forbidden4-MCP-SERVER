# Restricted

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF7A7511B5748899`
> Repository: siunam321/CTF-Writeups
> Original path: Cyber-Apocalypse-2023/Misc/Restricted/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Cyber-Apocalypse-2023/Misc/Restricted/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Restricted and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: In Dockerfile we see there's a system user called restricted: And it has no password. However, it's shell is using rbash or Restricted Bash shell. Now, let's SSH into that user: As you can see, it's pretty restricted. However, there're a lot of ways can bypass that shell. If you Google "rbash escape", you'll find this Gist: That being said, we can use the -t flag in ssh to spawn a bash shell: Although the $SHELL environment variable said it's rbash, we

Documented artifact:
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted)-[2023.03.19|14:09:38(HKT)]
└> file misc_restricted.zip    
misc_restricted.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted)-[2023.03.19|14:09:40(HKT)]
└> unzip misc_restricted.zip 
Archive:  misc_restricted.zip
   creating: misc_restricted/
  inflating: misc_restricted/Dockerfile  
  inflating: misc_restricted/build_docker.sh  
   creating: misc_restricted/src/
 extracting: misc_restricted/src/bash_profile  
 extracting: misc_restricted/src/flag.txt  
  inflating: misc_restricted/src/sshd_config

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted/misc_restricted)-[2023.03.19|14:09:54(HKT)]
└> ssh -p 31396 restricted@{target_ip}      
[...]
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $SHELL
/bin/rbash
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ env
-rbash: env: command not found
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $PATH
/home/restricted/.bin
...
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted/misc_restricted)-[2023.03.19|14:11:49(HKT)]
└> ssh -p 31396 restricted@{target_ip} -t "bash --noprofile"
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ id
uid=1000(restricted) gid=1000(restricted) groups=1000(restricted)
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $SHELL
/bin/rbash
...
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ cd ../..
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:/$ ls -lah
total 100K
drwxr-xr-x   1 root root 4.0K Mar 19 06:09 .
drwxr-xr-x   1 root root 4.0K Mar 19 06:09 ..
drwxr-xr-x   1 root root 4.0K Mar 16 16:10 bin
drwxr-xr-x   2 root root 4.0K Dec  9 19:15 boot
drwxr-xr-x   5 root root  360 Mar 19 06:09 dev
drwxr-xr-x   1 root root 4.0K Mar 19 06:09 etc
-rwxr-xr-x   1

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: In Dockerfile we see there's a system user called restricted: And it has no password. However, it's shell is using rbash or Restricted Bash shell. Now, let's SSH into that user: As you can see, it's pretty restricted. However, there're a lot of ways can bypass that shell. If you Google "rbash escape", you'll find this Gist: That being said, we can use the -t flag in ssh to spawn a bash shell: Although the $SHELL environment variable said it's rbash, we

```bash
RUN adduser --disabled-password restricted
RUN usermod --shell /bin/rbash restricted
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted/misc_restricted)-[2023.03.19|14:09:54(HKT)]
└> ssh -p 31396 restricted@{target_ip}      
[...]
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $SHELL
/bin/rbash
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ env
-rbash: env: command not found
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $PATH
/home/restricted/.bin
...
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Misc/Restricted/misc_restricted)-[2023.03.19|14:11:49(HKT)]
└> ssh -p 31396 restricted@{target_ip} -t "bash --noprofile"
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ id
uid=1000(restricted) gid=1000(restricted) groups=1000(restricted)
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ echo $SHELL
/bin/rbash
...
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:~$ cd ../..
restricted@ng-restricted-dqzzd-597f4d9c45-wkcbz:/$ ls -lah
total 100K
drwxr-xr-x   1 root root 4.0K Mar 19 06:09 .
drwxr-xr-x   1 root root 4.0K Mar 19 06:09 ..
drwxr-xr-x   1 root root 4.0K Mar 16 16:10 bin
drwxr-xr-x   2 root root 4.0K Dec  9 19:15 boot
drwxr-xr-x   5 root root  360 Mar 19 06:09 dev
drwxr-xr-x   1 root root 4.0K Mar 19 06:09 etc
-rwxr-xr-x   1

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Cyber-Apocalypse-2023/Misc/Restricted/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Cyber-Apocalypse-2023/Misc/Restricted/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
