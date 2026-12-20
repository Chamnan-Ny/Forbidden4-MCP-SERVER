# BlackOps

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8271C13B4EBA3983`
> Repository: HeroCTF/HeroCTF_v4
> Original path: System/BlackOps/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/System/BlackOps/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

You asked a friend to set you up with a few samples of http server in different languages for you to test out. He opened an access to one of his machines. He didn't give you admin access, but maybe there is a way to play a trick on him ;) The base credentials are: Format : <REDACTED_FLAG> Author : Log_s

## Concept

You asked a friend to set you up with a few samples of http server in different languages for you to test out. He opened an access to one of his machines. He didn't give you admin access, but maybe there is a way to play a trick on him ;) The base credentials are: Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for BlackOps and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, strings, file

## Phases

### analysis: Write up

First thing we notice, is the servers folder. There is the following note in it: Let's check if there are other SUID enabled binaries. /home/user1/servers/utils/restart_servers is in the same folder, let's check it out. Let's check what is going on when the binary is ran. To achieve this, I'm going to us the pspy binary. Let's run it and check the processes. ldconfig: configure dynamic linker run-time bindings kc: ??? pkill: kills a process by mathcing the name server.py server.go server.js If y

Documented artifact:
Hi !

Here is the servers sample you ordered. I had troubles with some libraries on a few test systems. Removing them does the trick for now, until I find a fix.
For security reasons, you can't edit any files, but I copied you an SUID enabled copy of the rm binary, if you need to remove files in order to run the project.

Cheers

**Expected:** $ servers/rm servers/libs/libgenprocs.so

### analysis: Write up (command 2)

First thing we notice, is the servers folder. There is the following note in it: Let's check if there are other SUID enabled binaries. /home/user1/servers/utils/restart_servers is in the same folder, let's check it out. Let's check what is going on when the binary is ran. To achieve this, I'm going to us the pspy binary. Let's run it and check the processes. ldconfig: configure dynamic linker run-time bindings kc: ??? pkill: kills a process by mathcing the name server.py server.go server.js If y

```bash
find / -perm -4000 2> /dev/null
/bin/su
/bin/umount
/bin/mount
/home/user1/servers/utils/restart_servers
/home/user1/servers/rm
/usr/lib/openssh/ssh-keysign
/usr/lib/dbus-1.0/dbus-daemon-launch-helper
/usr/bin/newgrp
/usr/bin/passwd
/usr/bin/chfn
/usr/bin/chsh
/usr/bin/gpasswd
/usr/bin/sudo
```

**Expected:** $ servers/rm servers/libs/libgenprocs.so

### analysis: Write up (command 3)

First thing we notice, is the servers folder. There is the following note in it: Let's check if there are other SUID enabled binaries. /home/user1/servers/utils/restart_servers is in the same folder, let's check it out. Let's check what is going on when the binary is ran. To achieve this, I'm going to us the pspy binary. Let's run it and check the processes. ldconfig: configure dynamic linker run-time bindings kc: ??? pkill: kills a process by mathcing the name server.py server.go server.js If y

```bash
file restart_servers
restart_servers: setuid, setgid ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, BuildID[sha1]=037d8a491f80ebc4daa6f9c41815f0b3d49cef82, stripped
./restart_servers
[*] Cleaning all servers
	[*] Killing server server.js
	[*] Killing server server.go
	[*] Killing server server.py
[*] All servers cleaned
[*] Restart services
[*] Services restarted
```

**Expected:** $ servers/rm servers/libs/libgenprocs.so

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `System/BlackOps/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/System/BlackOps/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
