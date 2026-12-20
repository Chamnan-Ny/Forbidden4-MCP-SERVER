# 31C3 CTF 2014: ls

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEBB2BC901536696`
> Repository: ctfs/write-ups-2014
> Original path: 31c3-ctf-2014/malware/ls/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/31c3-ctf-2014/malware/ls/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 31 C 3 CTF 2014
**Difficulty:** 

## Description

I started off with inspecting the captured traffic which looked like a tcp connection to {target_ip} sending some binary data back and forth. I couldn’t really make anything from it. So off to the binary. Looking at the main function in IDA we immediately see two branches: If the environment variable HAX exists the program executes sub_405BD0("{target_ip}", 1024) which seems to be setting up a connection to the IP address also found in the pcap. Running a quick strace we confirm that it indeed makes this connection: During this strace I also noticed the program then just blocks and waits (using epoll_wait) until I pressed a key. When a key was pressed something was read and then written to

## Concept

I started off with inspecting the captured traffic which looked like a tcp connection to {target_ip} sending some binary data back and forth. I couldn’t really make anything from it. So off to the binary. Looking at the main function in IDA we immediately see two branches: If the environment variable HAX exists the program executes sub_405BD0("{target_ip}", 1024) which seems to be setting up a connection to the IP address also found in the pcap. Running a quick strace we confirm that it indeed makes this connection: During this strace I also noticed the program then just blocks and waits (using epoll_wait) until I pressed a key. When a key was pressed something was read and then written to

## Objective

Reproduce the documented solution for 31C3 CTF 2014: ls and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, gdb, ltrace, strace

## Phases

### analysis: Write-up

I started off with inspecting the captured traffic which looked like a tcp connection to {target_ip} sending some binary data back and forth. I couldn’t really make anything from it. So off to the binary. Looking at the main function in IDA we immediately see two branches: If the environment variable HAX exists the program executes sub_405BD0("{target_ip}", 1024) which seems to be setting up a connection to the IP address also found in the pcap. Running a quick strace we confirm that it indeed

```bash
export HAX=hax
strace ./ls
	...
	socket(PF_INET, SOCK_STREAM, IPPROTO_TCP) = 6
	connect(6, {sa_family=AF_INET, sin_port=htons(1024), sin_addr=inet_addr("{target_ip}")}, 16) = 0
	...
```

### analysis: Write-up (command 2)

I started off with inspecting the captured traffic which looked like a tcp connection to {target_ip} sending some binary data back and forth. I couldn’t really make anything from it. So off to the binary. Looking at the main function in IDA we immediately see two branches: If the environment variable HAX exists the program executes sub_405BD0("{target_ip}", 1024) which seems to be setting up a connection to the IP address also found in the pcap. Running a quick strace we confirm that it indeed

```bash
G_MESSAGES_DEBUG=all ./ls
	** (process:3600): DEBUG: connected!
	** (process:3600): DEBUG: key initialized!
	** (process:3600): DEBUG: attaching '/dev/input/by-path/pci-0000:00:1d.0-usb-0:1.6.1:1.0-event-kbd'
	** (process:3600): DEBUG: attaching '/dev/input/by-path/platform-i8042-serio-0-event-kbd'
```

### analysis: Write-up (command 3)

I started off with inspecting the captured traffic which looked like a tcp connection to {target_ip} sending some binary data back and forth. I couldn’t really make anything from it. So off to the binary. Looking at the main function in IDA we immediately see two branches: If the environment variable HAX exists the program executes sub_405BD0("{target_ip}", 1024) which seems to be setting up a connection to the IP address also found in the pcap. Running a quick strace we confirm that it indeed

Documented artifact:
mov     rdx, 61707865h
mov     rcx, 3320646Eh
mov     r8, 79622D32h
mov     rax, 6B206574h

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `31c3-ctf-2014/malware/ls/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/31c3-ctf-2014/malware/ls/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
