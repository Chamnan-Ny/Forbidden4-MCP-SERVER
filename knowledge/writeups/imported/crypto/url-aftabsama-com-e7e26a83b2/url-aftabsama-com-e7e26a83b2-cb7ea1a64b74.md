# BRCTF CTF 2023

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92642BDA6C9B4647`
> Repository: url/aftabsama-com-e7e26a83b2
> Original path: https://aftabsama.com/writeups/ctf/brctf-2023/
> Source: https://aftabsama.com/writeups/ctf/brctf-2023/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Brctf 2023.html
**Difficulty:** 

## Description

port 80 is open from the response header we notice that it is running on Apache/2.4.49 version and by googling we know that it is vulnerable to LFI using the exploite we can get the id_rsa file now using this key file we can login to ssh to know the username BRCTF we read the /etc/passwd file using the same exploite we are able to login and we can use cpio with sudo without password we can use cpio to change the /etc/sudoers file so we can run any binary with sudo without password we can use the following commands to read the current sudoers file it will save the files in namelist to archive now we have to add BRCTF ALL=NOPASSWD: ALL in sudoers file this base64 content is our modified file a

## Concept

port 80 is open from the response header we notice that it is running on Apache/2.4.49 version and by googling we know that it is vulnerable to LFI using the exploite we can get the id_rsa file now using this key file we can login to ssh to know the username BRCTF we read the /etc/passwd file using the same exploite we are able to login and we can use cpio with sudo without password we can use cpio to change the /etc/sudoers file so we can run any binary with sudo without password we can use the following commands to read the current sudoers file it will save the files in namelist to archive now we have to add BRCTF ALL=NOPASSWD: ALL in sudoers file this base64 content is our modified file a

## Objective

Reproduce the documented solution for BRCTF CTF 2023 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- apache
- apache (command 2)
- apache (command 3)
- grafana

## Tools

file

## Phases

### analysis: apache

port 80 is open from the response header we notice that it is running on Apache/2.4.49 version and by googling we know that it is vulnerable to LFI using the exploite we can get the id_rsa file now using this key file we can login to ssh to know the username BRCTF we read the /etc/passwd file using the same exploite we are able to login and we can use cpio with sudo without password we can use cpio to change the /etc/sudoers file so we can run any binary with sudo without password we can use the

Documented artifact:
bash apache_PoC.txt targets.txt /home/BRCTF/.ssh/id_rsa > id_rsa

### analysis: apache (command 2)

port 80 is open from the response header we notice that it is running on Apache/2.4.49 version and by googling we know that it is vulnerable to LFI using the exploite we can get the id_rsa file now using this key file we can login to ssh to know the username BRCTF we read the /etc/passwd file using the same exploite we are able to login and we can use cpio with sudo without password we can use cpio to change the /etc/sudoers file so we can run any binary with sudo without password we can use the

```bash
ssh
[email protected]
 -i .\id_rsa
```

### analysis: apache (command 3)

port 80 is open from the response header we notice that it is running on Apache/2.4.49 version and by googling we know that it is vulnerable to LFI using the exploite we can get the id_rsa file now using this key file we can login to ssh to know the username BRCTF we read the /etc/passwd file using the same exploite we are able to login and we can use cpio with sudo without password we can use cpio to change the /etc/sudoers file so we can run any binary with sudo without password we can use the

```bash
echo "/etc/sudoers" > namelist

sudo cpio -o  archive

cat archive
```

### analysis: grafana

port 3000 is open it running grafana v8.2.6 and it is vulnerable to LFI just like privious challange we read the /home/BRCTF/.ssh/id_rsa file and connect to ssh we can now connect to ssh we use https://gtfobins.github.io/gtfobins/ansible-playbook/#sudo payload to get root Happy Hacking

```bash
ssh
[email protected]
 -i .\id_rsa.txt
```

### analysis: grafana (command 2)

port 3000 is open it running grafana v8.2.6 and it is vulnerable to LFI just like privious challange we read the /home/BRCTF/.ssh/id_rsa file and connect to ssh we can now connect to ssh we use https://gtfobins.github.io/gtfobins/ansible-playbook/#sudo payload to get root Happy Hacking

Documented artifact:
TF=$(mktemp)

echo '[{hosts: localhost, tasks: [shell: /bin/sh /dev/tty 2>/dev/tty]}]' >$TF

sudo ansible-playbook $TF

## Source

- Repository: `url/aftabsama-com-e7e26a83b2`
- Path: `https://aftabsama.com/writeups/ctf/brctf-2023/`
- Commit: ``
- URL: https://aftabsama.com/writeups/ctf/brctf-2023/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
