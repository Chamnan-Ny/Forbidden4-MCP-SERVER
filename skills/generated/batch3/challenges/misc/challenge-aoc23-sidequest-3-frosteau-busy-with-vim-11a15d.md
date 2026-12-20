---
id: challenge-aoc23-sidequest-3-frosteau-busy-with-vim-11a15d
name: AoC23 Sidequest 3: Frosteau Busy with Vim
description: First, let's do an nmap scan: We find the usual ssh port; that's probably not interessting. Port 80 has some http running, but it doesn't allow any methods. The interesting ports are: Port 8065: We can reach this with telnet, but we are yet to know what its purpose is Port 8075: An FTP port Port 8085: When connecting to this via telnet, Vim opens Port 8095: Connecting via telnet opens Nano
category: misc
triggers: [aoc23 sidequest 3 frosteau busy with vim, general, tryhackme, aoc23, sidequest, frosteau, busy, vim]
tools: [nmap, file, docker]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: gh05t-1337-ctf-writeups-5ee8786d97cc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# AoC23 Sidequest 3: Frosteau Busy with Vim

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `gh05t-1337-ctf-writeups-5ee8786d97cc.json` (`TECH-8080E4D5A1F9C44B`)
**Source validation:** `imported`

## When to use

- AoC23 Sidequest 3: Frosteau Busy with Vim
- general
- TryHackMe

## Steps

### 1. Part 0: NMAP Scan

First, let's do an nmap scan: We find the usual ssh port; that's probably not interessting. Port 80 has some http running, but it doesn't allow any methods. The interesting ports are: Port 8065: We can reach this with telnet, but we are yet to know what its purpose is Port 8075: An FTP port Port 8085: When connecting to this via telnet, Vim opens Port 8095: Connecting via telnet opens Nano

```bash
nmap -T4 -A -p- IP_ADDRESS
```

### 2. Part 1: FTP

Let's take a look at ftp: (in case you get a connection timeout, check your firewall) The first file contains our first flag! The second only contains the string echo $FLAG2, so the second flag seems to be stored in a variable called FLAG2 on the machine. We'll get to that Soon. But first, let's upload a bash shell to the machine:

```bash
ftp IP_ADDRESS 8075
```

### 3. Part 1: FTP (command 2)

Let's take a look at ftp: (in case you get a connection timeout, check your firewall) The first file contains our first flag! The second only contains the string echo $FLAG2, so the second flag seems to be stored in a variable called FLAG2 on the machine. We'll get to that Soon. But first, let's upload a bash shell to the machine:

```bash
put /bin/bash sh
```

### 4. Part 2: VIM

We exit ftp and jump into port 8085 using telnet: E: shows directory listing and lets you navigate it e [file]: opens file w [file]: writes currently opened content into file echo 'whatever': same as usual echo command !bash_command: runs bash command (at least if you have a shell) q: lets you quit vim You can use these, by typing : followed by the command. As you see, we have an echo command. Let's use it to get the second flag: Next, we want to have a shell. when trying to run !echo 'asdfa' or

```bash
telnet IP_ADDRESS 8085
```

**Expected:** e /tmp/ftp/sh w! /usr/frosty/sh ... !/usr/frosty/sh

### 5. Part 2: VIM (command 2)

We exit ftp and jump into port 8085 using telnet: E: shows directory listing and lets you navigate it e [file]: opens file w [file]: writes currently opened content into file echo 'whatever': same as usual echo command !bash_command: runs bash command (at least if you have a shell) q: lets you quit vim You can use these, by typing : followed by the command. As you see, we have an echo command. Let's use it to get the second flag: Next, we want to have a shell. when trying to run !echo 'asdfa' or Documented artifact: set shell=/usr/frosty/sh

**Expected:** e /tmp/ftp/sh w! /usr/frosty/sh ... !/usr/frosty/sh

### 6. Part 2: VIM (command 3)

We exit ftp and jump into port 8085 using telnet: E: shows directory listing and lets you navigate it e [file]: opens file w [file]: writes currently opened content into file echo 'whatever': same as usual echo command !bash_command: runs bash command (at least if you have a shell) q: lets you quit vim You can use these, by typing : followed by the command. As you see, we have an echo command. Let's use it to get the second flag: Next, we want to have a shell. when trying to run !echo 'asdfa' or

```bash
echo *  # really basic ls command
echo $(<file.txt)   # really basic cat command
```

**Expected:** e /tmp/ftp/sh w! /usr/frosty/sh ... !/usr/frosty/sh

### 7. Part 3: Busybox

While banging our heads against the screen, we remember that vim and ftp weren't the only ports we saw in our nmap scan. There also was port 8065 which didn't seem to do anything before. Let's try that port again: We get a shell. This port is running /usr/frosty/sh. And it's not just a Standart shell; we can now use cd /root without getting permission denied. Using our previously introduced basic ls command, we see a file called flag-3-of-4.txt. Using echo $(<flag-3-of-4.txt) we see its content.

```bash
telnet IP_ADDRESS 8065
```

**Expected:** we see a file called flag-3-of-4.

### 8. Part 3: Busybox (command 2)

While banging our heads against the screen, we remember that vim and ftp weren't the only ports we saw in our nmap scan. There also was port 8065 which didn't seem to do anything before. Let's try that port again: We get a shell. This port is running /usr/frosty/sh. And it's not just a Standart shell; we can now use cd /root without getting permission denied. Using our previously introduced basic ls command, we see a file called flag-3-of-4.txt. Using echo $(<flag-3-of-4.txt) we see its content.

```bash
alias box=/etc/file/busybox
```

**Expected:** we see a file called flag-3-of-4.

### 9. Part 4: Docker

When searching for 'escape docker container' we find pages like that tell us, we may be able to use fdisk -l to see the host drive. And it works! let's mount it:

```bash
box mkdir -p /mnt/hola
box mount /dev/[name of host drive] /mnt/hola
```

## Placeholders to review

`IP_ADDRESS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
