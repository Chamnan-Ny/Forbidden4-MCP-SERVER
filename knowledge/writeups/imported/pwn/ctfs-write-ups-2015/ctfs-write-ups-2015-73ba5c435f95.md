# MMA-CTF-2015: RPS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE286B2D20491F25`
> Repository: ctfs/write-ups-2015
> Original path: mma-ctf-2015/pwn/rps-50/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/pwn/rps-50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Mma CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: b01lers (Common understanding) (C Code) (IDA decompiled binary, ctypes and pwntools usage) (Alternative solution) (IDA decompiled binary, Alternative solution) Japanese (Reversed Source code in C)

## Concept

by polym This writeup is based on following writeups: b01lers (Common understanding) (C Code) (IDA decompiled binary, ctypes and pwntools usage) (Alternative solution) (IDA decompiled binary, Alternative solution) Japanese (Reversed Source code in C)

## Objective

Reproduce the documented solution for MMA-CTF-2015: RPS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

netcat, python, pwntools, file, radare2, ltrace

## Phases

### analysis: Meta

Keywords: Stack Buffer Overflow (sbo) in gets Pseudo Random Number Generator (prng) Alternative solutions We are given a 7z archive that contains a x86-64bit non-stripped ELF for Linux: Running it: Looks like we have to win 50 rounds of Rock-Paper-Scissors to (maybe) get the flag! Let's run it with ltrace -f: We notice: After opening /dev/urandom with fopen, 4 bytes from it are read into the stack at 0x7fff602da4a0 Our username input is read with gets, which hints at a Stack Buffer Overflow Befo

```bash
file rps.7z-5c18b372802c14abfec93c81a2cfdc5bac7f5aeeb16ad7404aace7ae25591c6e
rps.7z-5c18b372802c14abfec93c81a2cfdc5bac7f5aeeb16ad7404aace7ae25591c6e: 7-zip archive data, version 0.3
7z x rps.7z-5c18b372802c14abfec93c81a2cfdc5bac7f5aeeb16ad7404aace7ae25591c6e -oout

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=en_US.UTF-8,Utf16=on,HugeFiles=on,1 CPU)

Processing archive: rps.7z-5c18b372802c14abfec93c81a2cfdc5bac7f5aeeb16ad7404aace7ae25591c6e

Extracting  rps/rps
Extracting  rps

Everything is Ok

Folders: 1
Files: 1
Size:       9664
Compressed: 2944
cd out/rps/
file rps
rps: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=8811962c746e1d068a5fa5b4deb7cb043c30146f, not stripped
```

**Expected:** $ p solve.py  
[+] Opening connection to localhost on port 6666: Done
[+] Recieving all data: Done (120B)
[*] Closed connection to localhost port 6666
What's your name: Hi, AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA????
Let's janken
Game 1/50
Rock? Paper? Scissors? [RPS]Paper-Rock
You win!!
Game 2/50
Rock? Paper? Scissors? [RPS]Paper-Rock
You win!!
Game 3/50
[...]
Game 50/50
Rock? Paper? Scissors? [RPS]Rock-Scissors
You win!!
Congrats AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA????!!!!
<REDACTED_FLAG>

### analysis: Meta (command 2)

Keywords: Stack Buffer Overflow (sbo) in gets Pseudo Random Number Generator (prng) Alternative solutions We are given a 7z archive that contains a x86-64bit non-stripped ELF for Linux: Running it: Looks like we have to win 50 rounds of Rock-Paper-Scissors to (maybe) get the flag! Let's run it with ltrace -f: We notice: After opening /dev/urandom with fopen, 4 bytes from it are read into the stack at 0x7fff602da4a0 Our username input is read with gets, which hints at a Stack Buffer Overflow Befo

```bash
./rps
What's your name: cheater
Hi, cheater
Let's janken
Game 1/50
Rock? Paper? Scissors? [RPS]R
Rock-Scissors
You win!!
Game 2/50
Rock? Paper? Scissors? [RPS]R
Rock-Paper
You lose
```

**Expected:** $ p solve.py  
[+] Opening connection to localhost on port 6666: Done
[+] Recieving all data: Done (120B)
[*] Closed connection to localhost port 6666
What's your name: Hi, AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA????
Let's janken
Game 1/50
Rock? Paper? Scissors? [RPS]Paper-Rock
You win!!
Game 2/50
Rock? Paper? Scissors? [RPS]Paper-Rock
You win!!
Game 3/50
[...]
Game 50/50
Rock? Paper? Scissors? [RPS]Rock-Scissors
You win!!
Congrats AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA????!!!!
<REDACTED_FLAG>

### analysis: Meta (command 3)

Keywords: Stack Buffer Overflow (sbo) in gets Pseudo Random Number Generator (prng) Alternative solutions We are given a 7z archive that contains a x86-64bit non-stripped ELF for Linux: Running it: Looks like we have to win 50 rounds of Rock-Paper-Scissors to (maybe) get the flag! Let's run it with ltrace -f: We notice: After opening /dev/urandom with fopen, 4 bytes from it are read into the stack at 0x7fff602da4a0 Our username input is read with gets, which hints at a Stack Buffer Overflow Befo

```bash
ltrace -f ./rps
[pid 2700] __libc_start_main(0x400806, 1, 0x7fff602da5a8, 0x400af0 
[pid 2700] fopen("/dev/urandom", "r")                 = 0x251e010
[pid 2700] fread(0x7fff602da4a0, 4, 1, 0x251e010)     = 1
[pid 2700] fclose(0x251e010)                          = 0
[pid 2700] printf("What's your name: ")               = 18
[pid 2700] fflush(0x7f5b0219a400What's your name: )                     = 0
[pid 2700] gets(0x7fff602da470, 0x7f5b0219b9e0, 0, -1cheater
) = 0x7fff602da470
[pid 2700] printf("Hi, %s\n", "cheater"Hi, cheater
)              = 12
[pid 2700] puts("Let's janken"Let's janken
)                       = 13
[pid 2700] fflush(0x7f5b0219a400)                     = 0
[pid 2700] srand(0x24e2002, 0x7f5b0219b9e0, 0, -1)    = 0
[pid 2700] printf("Game %d/50\n", 1Game 1/50
)                  = 10
[pid 2700] printf("Rock? Paper? Scissors? [RPS]")     = 28
[pid 2700] fflush(0x7f5b0219a400Rock? Paper? Scissors? [RPS])                     = 0
[pid 2700] getchar(1, 0x7f5b0219b9e0, 0, -1R
)          = 82
[pid 2700] rand(0, 0x7f5b0219b9f0, 82, -1)            = 0x3d958a93
[pid 2700] printf("%s-%s\n", "Rock", "Rock"Rock-Rock
)          = 10
[pid 2700] puts("Draw"Draw
)                               = 5
[...]
[pid 2700] puts("You lose"You lose
)                           = 9
[pid 2700] fflush(0x7f5b0219a400)                     = 0
[pid 2700] +++ exited (status 1) +++
```

**Expected:** $ p solve.py  
[+] Opening connection to localhost on port 6666: Done
[+] Recieving all data: Done (120B)
[*] Closed connection to localhost port 6666
What's your name: Hi, AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA????
Let's janken
Game 1/50
Rock? Paper? Scissors? [RPS]Paper-Rock
You win!!
Game 2/50
Rock? Paper? Scissors? [RPS]Paper-Rock
You win!!
Game 3/50
[...]
Game 50/50
Rock? Paper? Scissors? [RPS]Rock-Scissors
You win!!
Congrats AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA????!!!!
<REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `mma-ctf-2015/pwn/rps-50/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/pwn/rps-50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
