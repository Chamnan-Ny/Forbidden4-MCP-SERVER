# CSAW QUALS 2015: ftp-300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D459B94799F54044`
> Repository: ctfs/write-ups-2015
> Original path: csaw-ctf-2015/reverse/ftp-300/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/reverse/ftp-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CSAW CTF 2015
**Difficulty:** 

## Description

by polym Keywords: Hardcoded Credentials x86-64 Linux Custom Authentication Algorithm We are given a x86-64 Binary for Linux: Running the binary: The binary starts a FTP server, which port we can read by calling the binary with ltrace The port is 0x2eec or 12012, so we connect to the service with nc to verify that we deal with a FTP server: Looks like we have to find out how to login / authenticate ourselves. To do so, we open radare2 in visual mode and press _ to get all flags to strings in order to jump to them: We jump to the string itself As we can see, a function named sub.memset_59b uses this string (see the red XREF), so we jump to the calling function with x and subsequently go back

## Concept

by polym Keywords: Hardcoded Credentials x86-64 Linux Custom Authentication Algorithm We are given a x86-64 Binary for Linux: Running the binary: The binary starts a FTP server, which port we can read by calling the binary with ltrace The port is 0x2eec or 12012, so we connect to the service with nc to verify that we deal with a FTP server: Looks like we have to find out how to login / authenticate ourselves. To do so, we open radare2 in visual mode and press _ to get all flags to strings in order to jump to them: We jump to the string itself As we can see, a function named sub.memset_59b uses this string (see the red XREF), so we jump to the calling function with x and subsequently go back

## Objective

Reproduce the documented solution for CSAW QUALS 2015: ftp-300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, gdb, strings, file, radare2, ltrace, z3

## Phases

### analysis: Write-up

by polym Keywords: Hardcoded Credentials x86-64 Linux Custom Authentication Algorithm We are given a x86-64 Binary for Linux: Running the binary: The binary starts a FTP server, which port we can read by calling the binary with ltrace The port is 0x2eec or 12012, so we connect to the service with nc to verify that we deal with a FTP server: Looks like we have to find out how to login / authenticate ourselves. To do so, we open radare2 in visual mode and press _ to get all flags to strings in ord

```bash
file ftp_0319deb1c1c033af28613c57da686aa7
ftp_0319deb1c1c033af28613c57da686aa7: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=43afbcd9f4e163f002970b9e69309ce0f1902324, stripped
```

**Expected:** [pid 4082] __libc_start_main(0x402d2e, 1, 0x7ffff73eda88, 0x402ed0 
[pid 4082] signal(SIGALRM, 0x402d19)                                                                                                                                                                                          = 0
[pid 4082] puts("[+] Creating Socket")                                                                                                                                                                                        = 20
[pid 4082] socket(2, 1, 0)                                                                                                                                                                                                    = 3
[pid 4082] puts("[+] Binding")                                                                                                                                                                                                = 12
[pid 4082]

### analysis: Write-up (command 2)

by polym Keywords: Hardcoded Credentials x86-64 Linux Custom Authentication Algorithm We are given a x86-64 Binary for Linux: Running the binary: The binary starts a FTP server, which port we can read by calling the binary with ltrace The port is 0x2eec or 12012, so we connect to the service with nc to verify that we deal with a FTP server: Looks like we have to find out how to login / authenticate ourselves. To do so, we open radare2 in visual mode and press _ to get all flags to strings in ord

```bash
./ftp_0319deb1c1c033af28613c57da686aa7
[+] Creating Socket
[+] Binding
[+] Listening
[+] accept loop
```

**Expected:** [pid 4082] __libc_start_main(0x402d2e, 1, 0x7ffff73eda88, 0x402ed0 
[pid 4082] signal(SIGALRM, 0x402d19)                                                                                                                                                                                          = 0
[pid 4082] puts("[+] Creating Socket")                                                                                                                                                                                        = 20
[pid 4082] socket(2, 1, 0)                                                                                                                                                                                                    = 3
[pid 4082] puts("[+] Binding")                                                                                                                                                                                                = 12
[pid 4082]

### analysis: Write-up (command 3)

by polym Keywords: Hardcoded Credentials x86-64 Linux Custom Authentication Algorithm We are given a x86-64 Binary for Linux: Running the binary: The binary starts a FTP server, which port we can read by calling the binary with ltrace The port is 0x2eec or 12012, so we connect to the service with nc to verify that we deal with a FTP server: Looks like we have to find out how to login / authenticate ourselves. To do so, we open radare2 in visual mode and press _ to get all flags to strings in ord

```bash
nc localhost 12012
Welcome to FTP server
HELP
USER PASS PASV PORT
NOOP REIN LIST SYST SIZE
RETR STOR PWD CWD
USER test
Please send password for user test
PASS test
Invalid login credentials
```

**Expected:** [pid 4082] __libc_start_main(0x402d2e, 1, 0x7ffff73eda88, 0x402ed0 
[pid 4082] signal(SIGALRM, 0x402d19)                                                                                                                                                                                          = 0
[pid 4082] puts("[+] Creating Socket")                                                                                                                                                                                        = 20
[pid 4082] socket(2, 1, 0)                                                                                                                                                                                                    = 3
[pid 4082] puts("[+] Binding")                                                                                                                                                                                                = 12
[pid 4082]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `csaw-ctf-2015/reverse/ftp-300/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/csaw-ctf-2015/reverse/ftp-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
