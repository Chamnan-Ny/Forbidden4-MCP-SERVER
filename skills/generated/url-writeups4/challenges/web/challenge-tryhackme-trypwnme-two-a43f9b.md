---
id: challenge-tryhackme-trypwnme-two-a43f9b
name: TryHackMe: TryPwnMe Two
description: > Source: https://jaxafed.github.io/posts/tryhackme-trypwnme_two/ TryHackMe: TryPwnMe Two TryHackMe: TryPwnMe Two **TryPwnMe Two** was a continuation of the [**TryPwnMe One**](/posts/tryhackme-trypwnme_one) room, featuring four additional **binary exploitation (pwn)** challenges. These challenges included **shellcode encoding** , **format string attacks** , **heap exploitation** , and **building ROP chains**. [](https://tryhackme.com/r/room/trypwnmetwo)
category: web
triggers: [tryhackme trypwnme two, web, tryhackme, trypwnme, two]
tools: [curl]
artifacts: [.webp]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-4d087917ff8c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe: TryPwnMe Two

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-4d087917ff8c.json` (`TECH-4222A4FA77DAA4CD`)
**Source validation:** `imported`

## When to use

- TryHackMe: TryPwnMe Two
- web

## Steps

### 1. TryExecMe 2 __

### Examining the Binary __ We begin the challenges with`TryExecMe 2`. Unlike the first room, we are not provided with the source code for the challenges, so we have to decompile the binaries ourselves. For this task, I will use **Ghidra**. Opening the binary in **Ghidra** and examining the `main` function, we can see that it is relatively straightforward. First, it prints a banner, then maps a **readable, writable, and executable** memory region to the `__buf` variable. It then prompts the user for input and reads **128 bytes** into the `__buf` variable. After that, it passes the buffer containing our input to the `forbidden` function. If the return value from the function is non-zero, the

**Expected:** Section objective confirmed.

### 2. Not Specified 2 __

### Examining the Binary __ Moving on to`Not Specified 2` and examining the `main` function in **Ghidra** , we can see that after printing the banner, the program prompts the user for input and reads **512 bytes** from the input into the `username` buffer. Following this, it prints a `Thanks` message and calls the `printf` function directly with our input, introducing a **format string vulnerability**. [](/images/tryhackme_trypwnme_two/notspecified2_one.webp) ### Leaking LIBC Address __ > I won’t go into much detail on how to exploit the format string vulnerability for arbitrary read and write, both manually and using`pwntools`, as I have already covered it in the [**Not Specified**](/posts/

**Expected:** Section objective confirmed.

### 3. Try a Note __

### Examining the Binary __ Checking the`main` function for the `tryanote` challenge, we can see it simply prints the banner and the menu, then reads an option from the user. Depending on the input, it runs one of many functions. [](/images/tryhackme_trypwnme_two/tryanote_one.webp) Looking at the functions, we can identify a critical vulnerability in the `delete` function. The purpose of this function is to free the memory allocated for a note in the `create` function. The vulnerability occurs because, after the memory is freed, the pointer holding the address of the freed memory is not cleared, and it still holds the address of the freed memory. This creates a **Use-After-Free** vulnerabili

**Expected:** Section objective confirmed.

### 4. Slow Server __

### Examining the Binary __ Checking the`main` function for the `slowserver` binary in `Ghidra`, we can see that we are dealing with a server, as it listens on `0.0.0.0:5555` and waits for a connection. Upon receiving one, it reads the data from the client and calls the `handle_request` function with both the file descriptor for the socket and the data received. [](/images/tryhackme_trypwnme_two/slowserver_one.webp) Checking the `handle_request` function, we can see that it first uses the `strtok` function and sets the delimiter characters as ` \t\r\n`. It saves the first token in `__s` and does the same thing again to extract another token, saving it in `pcVar2`. Based on the function names

**Expected:** Section objective confirmed.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
