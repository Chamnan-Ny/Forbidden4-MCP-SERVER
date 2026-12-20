# AoC23 Sidequest 3: Frosteau Busy with Vim

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8080E4D5A1F9C44B`
> Repository: Gh05t-1337/CTF-Writeups
> Original path: TryHackMe/AoC23 Sidequest/3 Frosteau Busy with Vim/README.md
> Source: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/TryHackMe/AoC23%20Sidequest/3%20Frosteau%20Busy%20with%20Vim/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

First, let's do an nmap scan: We find the usual ssh port; that's probably not interessting. Port 80 has some http running, but it doesn't allow any methods. The interesting ports are: Port 8065: We can reach this with telnet, but we are yet to know what its purpose is Port 8075: An FTP port Port 8085: When connecting to this via telnet, Vim opens Port 8095: Connecting via telnet opens Nano

## Concept

First, let's do an nmap scan: We find the usual ssh port; that's probably not interessting. Port 80 has some http running, but it doesn't allow any methods. The interesting ports are: Port 8065: We can reach this with telnet, but we are yet to know what its purpose is Port 8075: An FTP port Port 8085: When connecting to this via telnet, Vim opens Port 8095: Connecting via telnet opens Nano

## Objective

Reproduce the documented solution for AoC23 Sidequest 3: Frosteau Busy with Vim and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 0: NMAP Scan
- Part 1: FTP
- Part 1: FTP (command 2)
- Part 2: VIM

## Tools

nmap, file, docker

## Phases

### recon: Part 0: NMAP Scan

First, let's do an nmap scan: We find the usual ssh port; that's probably not interessting. Port 80 has some http running, but it doesn't allow any methods. The interesting ports are: Port 8065: We can reach this with telnet, but we are yet to know what its purpose is Port 8075: An FTP port Port 8085: When connecting to this via telnet, Vim opens Port 8095: Connecting via telnet opens Nano

```bash
nmap -T4 -A -p- IP_ADDRESS
```

### analysis: Part 1: FTP

Let's take a look at ftp: (in case you get a connection timeout, check your firewall) The first file contains our first flag! The second only contains the string echo $FLAG2, so the second flag seems to be stored in a variable called FLAG2 on the machine. We'll get to that Soon. But first, let's upload a bash shell to the machine:

```bash
ftp IP_ADDRESS 8075
```

### analysis: Part 1: FTP (command 2)

Let's take a look at ftp: (in case you get a connection timeout, check your firewall) The first file contains our first flag! The second only contains the string echo $FLAG2, so the second flag seems to be stored in a variable called FLAG2 on the machine. We'll get to that Soon. But first, let's upload a bash shell to the machine:

```bash
put /bin/bash sh
```

### analysis: Part 2: VIM

We exit ftp and jump into port 8085 using telnet: E: shows directory listing and lets you navigate it e [file]: opens file w [file]: writes currently opened content into file echo 'whatever': same as usual echo command !bash_command: runs bash command (at least if you have a shell) q: lets you quit vim You can use these, by typing : followed by the command. As you see, we have an echo command. Let's use it to get the second flag: Next, we want to have a shell. when trying to run !echo 'asdfa' or

```bash
telnet IP_ADDRESS 8085
```

**Expected:** e /tmp/ftp/sh
w! /usr/frosty/sh
...
!/usr/frosty/sh

**Fallback:** When taking a look into /usr/bin trying to find a shell, we see that there is nothing at all.

### analysis: Part 2: VIM (command 2)

We exit ftp and jump into port 8085 using telnet: E: shows directory listing and lets you navigate it e [file]: opens file w [file]: writes currently opened content into file echo 'whatever': same as usual echo command !bash_command: runs bash command (at least if you have a shell) q: lets you quit vim You can use these, by typing : followed by the command. As you see, we have an echo command. Let's use it to get the second flag: Next, we want to have a shell. when trying to run !echo 'asdfa' or

Documented artifact:
set shell=/usr/frosty/sh

**Expected:** e /tmp/ftp/sh
w! /usr/frosty/sh
...
!/usr/frosty/sh

**Fallback:** When taking a look into /usr/bin trying to find a shell, we see that there is nothing at all.

### analysis: Part 2: VIM (command 3)

We exit ftp and jump into port 8085 using telnet: E: shows directory listing and lets you navigate it e [file]: opens file w [file]: writes currently opened content into file echo 'whatever': same as usual echo command !bash_command: runs bash command (at least if you have a shell) q: lets you quit vim You can use these, by typing : followed by the command. As you see, we have an echo command. Let's use it to get the second flag: Next, we want to have a shell. when trying to run !echo 'asdfa' or

```bash
echo *  # really basic ls command
echo $(<file.txt)   # really basic cat command
```

**Expected:** e /tmp/ftp/sh
w! /usr/frosty/sh
...
!/usr/frosty/sh

**Fallback:** When taking a look into /usr/bin trying to find a shell, we see that there is nothing at all.

### analysis: Part 3: Busybox

While banging our heads against the screen, we remember that vim and ftp weren't the only ports we saw in our nmap scan. There also was port 8065 which didn't seem to do anything before. Let's try that port again: We get a shell. This port is running /usr/frosty/sh. And it's not just a Standart shell; we can now use cd /root without getting permission denied. Using our previously introduced basic ls command, we see a file called flag-3-of-4.txt. Using echo $(<flag-3-of-4.txt) we see its content.

```bash
telnet IP_ADDRESS 8065
```

**Expected:** we see a file called flag-3-of-4.

### analysis: Part 3: Busybox (command 2)

While banging our heads against the screen, we remember that vim and ftp weren't the only ports we saw in our nmap scan. There also was port 8065 which didn't seem to do anything before. Let's try that port again: We get a shell. This port is running /usr/frosty/sh. And it's not just a Standart shell; we can now use cd /root without getting permission denied. Using our previously introduced basic ls command, we see a file called flag-3-of-4.txt. Using echo $(<flag-3-of-4.txt) we see its content.

```bash
alias box=/etc/file/busybox
```

**Expected:** we see a file called flag-3-of-4.

### analysis: Part 4: Docker

When searching for 'escape docker container' we find pages like that tell us, we may be able to use fdisk -l to see the host drive. And it works! let's mount it:

```bash
box mkdir -p /mnt/hola
box mount /dev/[name of host drive] /mnt/hola
```

## Source

- Repository: `Gh05t-1337/CTF-Writeups`
- Path: `TryHackMe/AoC23 Sidequest/3 Frosteau Busy with Vim/README.md`
- Commit: `4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3`
- URL: https://github.com/Gh05t-1337/CTF-Writeups/blob/4c43d13e2c10e47ae4cdd4ca1d67f3a973209ec3/TryHackMe/AoC23%20Sidequest/3%20Frosteau%20Busy%20with%20Vim/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
