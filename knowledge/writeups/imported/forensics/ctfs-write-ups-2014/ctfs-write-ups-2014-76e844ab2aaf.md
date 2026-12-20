# Sharif University Quals CTF 2014: Recover Deleted File

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C440F44E929FB94`
> Repository: ctfs/write-ups-2014
> Original path: su-ctf-quals-2014/recover_deleted_file/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/recover_deleted_file/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** Su CTF Quals 2014
**Difficulty:** 

## Description

First, we extract the given gzip compressed file using gunzip disk-image.gz, then we find out what type of file the resulting file is: Using binwalk, we see that it contains an ELF that might be interesting: So we write our own scalpel config file and extract the elf using scalpel: So what does this executable do? Let's find out: Looks like our flag is <REDACTED_HASH>.

## Concept

First, we extract the given gzip compressed file using gunzip disk-image.gz, then we find out what type of file the resulting file is: Using binwalk, we see that it contains an ELF that might be interesting: So we write our own scalpel config file and extract the elf using scalpel: So what does this executable do? Let's find out: Looks like our flag is <REDACTED_HASH>.

## Objective

Reproduce the documented solution for Sharif University Quals CTF 2014: Recover Deleted File and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, binwalk

## Phases

### analysis: Write-up

First, we extract the given gzip compressed file using gunzip disk-image.gz, then we find out what type of file the resulting file is: Using binwalk, we see that it contains an ELF that might be interesting: So we write our own scalpel config file and extract the elf using scalpel: So what does this executable do? Let's find out: Looks like our flag is <REDACTED_HASH>.

```bash
file disk-image
disk-image: Linux rev 1.0 ext3 filesystem data
```

**Expected:** $ scalpel -c scalpel.conf disk-image
[...]
$ tree scalpel-output
scalpel-output/
├── audit.txt
└── elf-0-0
    └── 00000000.elf

    1 directory, 2 files

### analysis: Write-up (command 2)

First, we extract the given gzip compressed file using gunzip disk-image.gz, then we find out what type of file the resulting file is: Using binwalk, we see that it contains an ELF that might be interesting: So we write our own scalpel config file and extract the elf using scalpel: So what does this executable do? Let's find out: Looks like our flag is <REDACTED_HASH>.

```bash
binwalk disk-image
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             Linux EXT filesystem, rev 1.0 ext3 filesystem data, UUID=bc6c2b24-106a-4570-bc4f-ae09abbdabbd
65536         0x10000         Linux EXT filesystem, rev 1.0 ext3 filesystem data, UUID=bc6c2b24-106a-4570-bc4f-ae09abbdabbd
72704         0x11C00         Linux EXT filesystem, rev 1.0 ext3 filesystem data, UUID=bc6c2b24-106a-4570-bc4f-ae09abbdabbd
1113088       0x10FC00        ELF 64-bit LSB executable, AMD x86-64, version 1 (SYSV)
1116896       0x110AE0        LZMA compressed data, properties: 0x89, dictionary size: 16777216 bytes, uncompressed size: 100663296 bytes
1117024       0x110B60        LZMA compressed data, properties: 0x9A, dictionary size: 16777216 bytes, uncompressed size: 100663296 bytes
1117216       0x110C20        LZMA compressed data, properties: 0xB6, dictionary size: 16777216 bytes, uncompressed size: 33554432 bytes
1117408       0x110CE0        LZMA compressed data, properties: 0xD8, dictionary size: 16777216 bytes, uncompressed size: 50331648 bytes
```

**Expected:** $ scalpel -c scalpel.conf disk-image
[...]
$ tree scalpel-output
scalpel-output/
├── audit.txt
└── elf-0-0
    └── 00000000.elf

    1 directory, 2 files

### analysis: Write-up (command 3)

First, we extract the given gzip compressed file using gunzip disk-image.gz, then we find out what type of file the resulting file is: Using binwalk, we see that it contains an ELF that might be interesting: So we write our own scalpel config file and extract the elf using scalpel: So what does this executable do? Let's find out: Looks like our flag is <REDACTED_HASH>.

```bash
chmod u+x ./scalpel-output/elf-0-0/00000000.elf && ./scalpel-output/elf-0-0/00000000.elf
your flag is:
de6838252f95d3b9e803b28df33b4baa
```

**Expected:** $ scalpel -c scalpel.conf disk-image
[...]
$ tree scalpel-output
scalpel-output/
├── audit.txt
└── elf-0-0
    └── 00000000.elf

    1 directory, 2 files

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `su-ctf-quals-2014/recover_deleted_file/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/recover_deleted_file/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
