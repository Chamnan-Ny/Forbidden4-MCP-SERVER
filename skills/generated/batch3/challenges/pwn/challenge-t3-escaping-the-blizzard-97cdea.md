---
id: challenge-t3-escaping-the-blizzard-97cdea
name: T3: Escaping the Blizzard
description: After booting up the machine, and unlocking it using the keycard (go to http://MACHINE_IP:21337/ and put it in), we run a quick nmap scan, that shows a webserver running on port 80. A quick directory brute force with dirb or whatever tool one prefers shows the subdirectory /backup, where we find some interesting files that we download. A password encrypted .zip file, a password list, and a file called "enc". Using the filecommand, we see it's an x86-64 ELF file. chmod +x enc makes it executable. To crack the zip file, we first run: zip2john secure-storage.zip > hash.txt a = read(1) # a = b"\nb
category: pwn
triggers: [t3 escaping the blizzard, buffer_overflow, tryhackme, escaping, blizzard]
tools: [nmap, dirb, netcat, python, gdb, strings, file, john, docker]
artifacts: [.zip, .txt, .so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: gh05t-1337-ctf-writeups-2f515855812a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# T3: Escaping the Blizzard

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `gh05t-1337-ctf-writeups-2f515855812a.json` (`TECH-368D2AF2F7D9CC86`)
**Source validation:** `imported`

## When to use

- T3: Escaping the Blizzard
- buffer_overflow
- TryHackMe

## Steps

### 1. Q1: Getting a foothold

After booting up the machine, and unlocking it using the keycard (go to http://MACHINE_IP:21337/ and put it in), we run a quick nmap scan, that shows a webserver running on port 80. A quick directory brute force with dirb or whatever tool one prefers shows the subdirectory /backup, where we find some interesting files that we download. A password encrypted .zip file, a password list, and a file called "enc". Using the filecommand, we see it's an x86-64 ELF file. chmod +x enc makes it executable. Documented artifact: to get the password for the zip. Inside the zip, there's the `foothold.txt` and some other interesting files... ## Q2: Insane Heap Exploitation *_TL;DR for experts_: House of Orange to leak libc, House of Tangerine to get arbitrary read/write, find stack pointer in libc, write ROP chain to stack by using House of Tangerine again.* *_TL;DR for people who just want the flag_: Change the IP address in expl.py, put it in a folder with `libc.so.6` and run it. If it doesn't work 

**Expected:** If we try to decrypt it using john the ripper and the `recommended-passwords.txt` file, we don't find the password. So, instead of using the password list as it is, we write and run a little python script (`encrypt.py`) to encrypt all the passwords in it using `./enc`. We then run: ... Afterwards, we just need to extract the libc pointer from `a`, and calculate the base address of libc from it. We also need to do some cleaning after this: As we just overwrote the size of the `free()`d top with '

### 2. Q1: Getting a foothold (command 2)

After booting up the machine, and unlocking it using the keycard (go to http://MACHINE_IP:21337/ and put it in), we run a quick nmap scan, that shows a webserver running on port 80. A quick directory brute force with dirb or whatever tool one prefers shows the subdirectory /backup, where we find some interesting files that we download. A password encrypted .zip file, a password list, and a file called "enc". Using the filecommand, we see it's an x86-64 ELF file. chmod +x enc makes it executable. Documented artifact: As you see, the top size is overwritten with 0x971. We then allocate a chunk bigger than that (`malloc(2,0xfa8,b"")`). This triggers `malloc()` to free the top chunk, because it is too small to create the chunk from (see https://elixir.bootlin.com/glibc/glibc-2.39/source/malloc/malloc.c#L2913). In gef it then looks like this: As you see, the chunk that we filled with 'a's actually isn't of size 0x3f0 as we requested, but 0x400 because of the metadata. The now `free()`d top 

**Expected:** If we try to decrypt it using john the ripper and the `recommended-passwords.txt` file, we don't find the password. So, instead of using the password list as it is, we write and run a little python script (`encrypt.py`) to encrypt all the passwords in it using `./enc`. We then run: ... Afterwards, we just need to extract the libc pointer from `a`, and calculate the base address of libc from it. We also need to do some cleaning after this: As we just overwrote the size of the `free()`d top with '

### 3. Q1: Getting a foothold (command 3)

After booting up the machine, and unlocking it using the keycard (go to http://MACHINE_IP:21337/ and put it in), we run a quick nmap scan, that shows a webserver running on port 80. A quick directory brute force with dirb or whatever tool one prefers shows the subdirectory /backup, where we find some interesting files that we download. A password encrypted .zip file, a password list, and a file called "enc". Using the filecommand, we see it's an x86-64 ELF file. chmod +x enc makes it executable. Documented artifact: Now that we have libc and a clean heap, let's use House of Tangerine (here's a demo of it: https://github.com/shellphish/how2heap/blob/master/glibc_2.39/house_of_tangerine.c) to get arbitrary read/write. ### Arbitrary read/write Basically, what we're gonna do is just the most basic thing one can do to get arbitrary read/write using the heap: we free two chunks of the same size, they go into the singly linked list in [tcache](https://sourceware.org/glibc/wiki/MallocInternals

**Expected:** If we try to decrypt it using john the ripper and the `recommended-passwords.txt` file, we don't find the password. So, instead of using the password list as it is, we write and run a little python script (`encrypt.py`) to encrypt all the passwords in it using `./enc`. We then run: ... Afterwards, we just need to extract the libc pointer from `a`, and calculate the base address of libc from it. We also need to do some cleaning after this: As we just overwrote the size of the `free()`d top with '

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
