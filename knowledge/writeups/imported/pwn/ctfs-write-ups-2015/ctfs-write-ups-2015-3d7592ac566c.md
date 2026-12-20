# CAMP CTF 2015: secret file-150

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EC1044165ED600B`
> Repository: ctfs/write-ups-2015
> Original path: camp-ctf-2015/pwn/secret_file-150/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/camp-ctf-2015/pwn/secret_file-150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Camp CTF 2015
**Difficulty:** 

## Description

by polym (Common understanding) (Detailed understanding) Russian (IDA Decompiled Source, CTX struct) Japanese (Handmade? Decompile Source)

## Concept

by polym (Common understanding) (Detailed understanding) Russian (IDA Decompiled Source, CTX struct) Japanese (Handmade? Decompile Source)

## Objective

Reproduce the documented solution for CAMP CTF 2015: secret file-150 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

gdb, checksec, file, openssl, radare2, ltrace

## Phases

### analysis: Meta

Check Evasion ce Command Injection ci Stack Buffer Overflow sbo We are given a x86-64bit stripped ELF for Linux: Running it: It seems to ask for a password, which we don't have. I've set up an ltrace alias lt() { [[ $# -eq 1 ]] && ltrace -s 256 -f "$1" 2> /tmp/out; } that dumps all output to /tmp/out, which i can then continually watch with tail -f /tmp/out. Running lt on it results in this output: We see the following: Using snprintf, the string /bin/cat ./secret_data.asc (4th argument) with le

```bash
file secret_file
secret_file: ELF 64-bit LSB  shared object, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=700ac7785d436db2bbb5642f99678fe1ef0394b8, stripped
```

**Expected:** $ lt ./secret_file 
hello
wrong password!
$ tail -f /tmp/out 
[pid 4200] __libc_start_main(0x7f1a6d4d8af0, 1, 0x7ffff3024f98, 0x7f1a6d4d8f90 
[pid 4200] snprintf("/bin/cat ./secret_data.asc", 27, "%s", "/bin/cat ./secret_data.asc")                     = 26
[pid 4200] snprintf("9387a00e31e413c55af9c08c69cd119ab4685ef3bc8bcbe1cf82161119457127", 65, "%s", "9387a00e31e413c55af9c08c69cd119ab4685ef3bc8bcbe1cf82161119457127") = 64
[pid 4200] getline(0x7ffff3024bb8, 0x7ffff3024bb0, 0x7f1a6ced2640, 64)                                        = 6
[pid 4200] strrchr("hello\n", '\n')                                                                           = "\n"
[pid 4200] strcpy(0x7ffff3024bc0, "hello")                                                                    = 0x7ffff3024bc0
[pid 4200] SHA256_Init(0x7ffff3024b00, 0x7ffff3024d1c, 256, 0x7f1a6f602010)                                   = 1
[pid 4200] SHA256_Update(0x7ffff3024b00, 0x7ffff3024bc0, 256, 0)                    
...
$ p -c 'print "A"*0x200' | ltrace -f ./secret_file 2>/tmp/out
$ tail -f /tmp/out
[...]
[pid 4436] getline(0x7fff2bbd5c18, 0x7fff2bbd5c10, 0x7fcf451c1640, 64)

### analysis: Meta (command 2)

Check Evasion ce Command Injection ci Stack Buffer Overflow sbo We are given a x86-64bit stripped ELF for Linux: Running it: It seems to ask for a password, which we don't have. I've set up an ltrace alias lt() { [[ $# -eq 1 ]] && ltrace -s 256 -f "$1" 2> /tmp/out; } that dumps all output to /tmp/out, which i can then continually watch with tail -f /tmp/out. Running lt on it results in this output: We see the following: Using snprintf, the string /bin/cat ./secret_data.asc (4th argument) with le

```bash
./secret_file
hello?
wrong password!
```

**Expected:** $ lt ./secret_file 
hello
wrong password!
$ tail -f /tmp/out 
[pid 4200] __libc_start_main(0x7f1a6d4d8af0, 1, 0x7ffff3024f98, 0x7f1a6d4d8f90 
[pid 4200] snprintf("/bin/cat ./secret_data.asc", 27, "%s", "/bin/cat ./secret_data.asc")                     = 26
[pid 4200] snprintf("9387a00e31e413c55af9c08c69cd119ab4685ef3bc8bcbe1cf82161119457127", 65, "%s", "9387a00e31e413c55af9c08c69cd119ab4685ef3bc8bcbe1cf82161119457127") = 64
[pid 4200] getline(0x7ffff3024bb8, 0x7ffff3024bb0, 0x7f1a6ced2640, 64)                                        = 6
[pid 4200] strrchr("hello\n", '\n')                                                                           = "\n"
[pid 4200] strcpy(0x7ffff3024bc0, "hello")                                                                    = 0x7ffff3024bc0
[pid 4200] SHA256_Init(0x7ffff3024b00, 0x7ffff3024d1c, 256, 0x7f1a6f602010)                                   = 1
[pid 4200] SHA256_Update(0x7ffff3024b00, 0x7ffff3024bc0, 256, 0)                    
...
$ p -c 'print "A"*0x200' | ltrace -f ./secret_file 2>/tmp/out
$ tail -f /tmp/out
[...]
[pid 4436] getline(0x7fff2bbd5c18, 0x7fff2bbd5c10, 0x7fcf451c1640, 64)

### analysis: Meta (command 3)

Check Evasion ce Command Injection ci Stack Buffer Overflow sbo We are given a x86-64bit stripped ELF for Linux: Running it: It seems to ask for a password, which we don't have. I've set up an ltrace alias lt() { [[ $# -eq 1 ]] && ltrace -s 256 -f "$1" 2> /tmp/out; } that dumps all output to /tmp/out, which i can then continually watch with tail -f /tmp/out. Running lt on it results in this output: We see the following: Using snprintf, the string /bin/cat ./secret_data.asc (4th argument) with le

```bash
p -c 'import sys; sys.stdout.write("A"*0x100)' |sha256sum
e075f2f51cad23d0537186cfcd50f911ea954f9c2e32a437f45327f1b7899bbb  -
```

**Expected:** $ lt ./secret_file 
hello
wrong password!
$ tail -f /tmp/out 
[pid 4200] __libc_start_main(0x7f1a6d4d8af0, 1, 0x7ffff3024f98, 0x7f1a6d4d8f90 
[pid 4200] snprintf("/bin/cat ./secret_data.asc", 27, "%s", "/bin/cat ./secret_data.asc")                     = 26
[pid 4200] snprintf("9387a00e31e413c55af9c08c69cd119ab4685ef3bc8bcbe1cf82161119457127", 65, "%s", "9387a00e31e413c55af9c08c69cd119ab4685ef3bc8bcbe1cf82161119457127") = 64
[pid 4200] getline(0x7ffff3024bb8, 0x7ffff3024bb0, 0x7f1a6ced2640, 64)                                        = 6
[pid 4200] strrchr("hello\n", '\n')                                                                           = "\n"
[pid 4200] strcpy(0x7ffff3024bc0, "hello")                                                                    = 0x7ffff3024bc0
[pid 4200] SHA256_Init(0x7ffff3024b00, 0x7ffff3024d1c, 256, 0x7f1a6f602010)                                   = 1
[pid 4200] SHA256_Update(0x7ffff3024b00, 0x7ffff3024bc0, 256, 0)                    
...
$ p -c 'print "A"*0x200' | ltrace -f ./secret_file 2>/tmp/out
$ tail -f /tmp/out
[...]
[pid 4436] getline(0x7fff2bbd5c18, 0x7fff2bbd5c10, 0x7fcf451c1640, 64)

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `camp-ctf-2015/pwn/secret_file-150/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/camp-ctf-2015/pwn/secret_file-150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
