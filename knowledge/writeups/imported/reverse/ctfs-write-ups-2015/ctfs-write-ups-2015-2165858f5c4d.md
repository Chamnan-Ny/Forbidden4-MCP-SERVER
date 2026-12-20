# PoliCTF 2015: John's Library

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DE2F89D1F0C95D2`
> Repository: ctfs/write-ups-2015
> Original path: polictf-2015/pwnable/johns-library/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/polictf-2015/pwnable/johns-library/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Polictf 2015
**Difficulty:** 

## Description

This writeup is based on following writeups: (Common understanding) (Common + Detailed understanding + Cool exploit) (Detailed understanding) (IDA decompiled source + Stack graph explanation)

## Concept

This writeup is based on following writeups: (Common understanding) (Common + Detailed understanding + Cool exploit) (Detailed understanding) (IDA decompiled source + Stack graph explanation)

## Objective

Reproduce the documented solution for PoliCTF 2015: John's Library and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

gdb, checksec, file, john, radare2

## Phases

### analysis: Meta

Keywords: Stack Buffer Overflow sbo Integer Underflow iu We are given GPG encrypted data that we decrypt using the GPG key provided in the description: We are given a i386 32bit non-stripped ELF for Linux. Running it: We can add book titles providing a length and title and read them later using the book index. If we don't want to use the service anymore, we can exit it with u. Let's have a look at checksec: Only partial RELRO and everything else is turned off. A Stack Buffer Overflow or Format S

```bash
file johns-library_141fd0852dd13d3c5c3a08330cf24886.tar.gz.gpg
johns-library_141fd0852dd13d3c5c3a08330cf24886.tar.gz.gpg: GPG symmetrically encrypted data (AES256 cipher)
gpg -o ./johns-library_141fd0852dd13d3c5c3a08330cf24886.tar.gz -d ./johns-library_141fd0852dd13d3c5c3a08330cf24886.tar.gz.gpg
gpg: AES256 encrypted data
gpg: gpg-agent is not available in this session
Enter passphrase: 
gpg: encrypted with 1 passphrase
file johns-library_141fd0852dd13d3c5c3a08330cf24886.tar.gz
johns-library_141fd0852dd13d3c5c3a08330cf24886.tar.gz: gzip compressed data, from Unix, last modified: Thu Jun 18 00:09:08 2015
tar xvf johns-library_141fd0852dd13d3c5c3a08330cf24886.tar.gz
johns-library/
johns-library/johns-library
cd johns-library/
file johns-library
johns-library: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=be781865612b01299b9ca38fdb0444b9c2f16c62, not stripped
```

**Expected:** We see the following: Four functions have been implemented for the binary: main, read_from_library, add_element_to_library and print_menu Two global BSS objects stand out: num with size 4 and len with size 512.

### analysis: Meta (command 2)

Keywords: Stack Buffer Overflow sbo Integer Underflow iu We are given GPG encrypted data that we decrypt using the GPG key provided in the description: We are given a i386 32bit non-stripped ELF for Linux. Running it: We can add book titles providing a length and title and read them later using the book index. If we don't want to use the service anymore, we can exit it with u. Let's have a look at checksec: Only partial RELRO and everything else is turned off. A Stack Buffer Overflow or Format S

```bash
./johns-library
Welcome to the jungle library mate! Try to escape!!

 r - read from library
 a - add element
 u - exit
a
Hey mate! Insert how long is the book title:
5
hello

 r - read from library
 a - add element
 u - exit
r
Insert the index of the book you want to read: 0
hello
 r - read from library
 a - add element
 u - exit
r
Insert the index of the book you want to read: 1

 r - read from library
 a - add element
 u - exit
u
bye bye!
```

**Expected:** We see the following: Four functions have been implemented for the binary: main, read_from_library, add_element_to_library and print_menu Two global BSS objects stand out: num with size 4 and len with size 512.

### analysis: Meta (command 3)

Keywords: Stack Buffer Overflow sbo Integer Underflow iu We are given GPG encrypted data that we decrypt using the GPG key provided in the description: We are given a i386 32bit non-stripped ELF for Linux. Running it: We can add book titles providing a length and title and read them later using the book index. If we don't want to use the service anymore, we can exit it with u. Let's have a look at checksec: Only partial RELRO and everything else is turned off. A Stack Buffer Overflow or Format S

```bash
gdb-peda$ checksec
CANARY    : disabled
FORTIFY   : disabled
NX        : disabled
PIE       : disabled
RELRO     : Partial
```

**Expected:** We see the following: Four functions have been implemented for the binary: main, read_from_library, add_element_to_library and print_menu Two global BSS objects stand out: num with size 4 and len with size 512.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `polictf-2015/pwnable/johns-library/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/polictf-2015/pwnable/johns-library/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
