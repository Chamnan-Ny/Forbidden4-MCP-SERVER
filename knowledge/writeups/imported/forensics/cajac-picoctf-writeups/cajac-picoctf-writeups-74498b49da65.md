# File types

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E274573C389794B`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Forensics/File_types.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/File_types.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/268

## Concept

Challenge link: https://learn.cylabacademy.org/library/268

## Objective

Reproduce the documented solution for File types and recover the flag.

## Prerequisites

- Install: sudo apt install lz4; sudo apt install lzop

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- The so called PDF-file
- The so called PDF-file (command 2)
- The so called PDF-file (command 3)

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/268

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Forensics
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: GEOFFREY NJOGU

Description:
This file was found among some files marked confidential but my pdf reader cannot read it, 
maybe yours can.

You can download the file from here.
 
Hints:
1. Remember that some file types can contain and nest other files

### analysis: The so called PDF-file

Let's see what the file command have to say about what file it is Hhm, shell archive text. Let's see the first lines of it Why not make it executable and then run it? Oh, uuencode not found. We need to install sharutils. Now let's try running the script again A file called flag was extracted. What type of file is it?

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ file Flag.pdf
Flag.pdf: shell archive text
```

**Expected:** ┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ sudo apt-get install sharutils
[sudo] password for kali: 
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following packages were automatically installed and are no longer required:
  freeglut3 libatk1.0-data libev4 libexporter-tiny-perl libflac8 libfmt8 libgdal31 libgeos3.11.0 libgssdp-1.2-0 libgupnp-1.2-1 libhttp-server-simple-perl libilmbase25 liblerc3
  liblist-moreutils-perl liblist-moreutils-xs-perl libopenexr25 libopenh264-6 libperl5.34 libplacebo192 libpoppler118 libpython3.9-minimal libpython3.9-stdlib libsvtav1enc0 libwebsockets16
  libwireshark15 libwiretap12 libwsutil13 openjdk-11-jre perl-modules-5.34 python-pastedeploy-tpl python3-dataclasses-json python3-limiter python3-marshmallow-enum python3-mypy-extensions
  python3-ntlm-auth python3-requests-ntlm python3-responses python3-spyse python3-token-bucket python3-typing-inspect python3.9 python3.9-minimal
Us

### analysis: The so called PDF-file (command 2)

Let's see what the file command have to say about what file it is Hhm, shell archive text. Let's see the first lines of it Why not make it executable and then run it? Oh, uuencode not found. We need to install sharutils. Now let's try running the script again A file called flag was extracted. What type of file is it?

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ head Flag.pdf
#!/bin/sh
# This is a shell archive (produced by GNU sharutils 4.15.2).
# To extract the files from this archive, save it to some FILE, remove
# everything before the '#!/bin/sh' line above, then type 'sh FILE'.
#
lock_dir=_sh00046
# Made on 2022-03-15 06:50 UTC by .
# Source directory was '/app'.
#
# Existing files will *not* be overwritten, unless '-c' is specified.
```

**Expected:** ┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ sudo apt-get install sharutils
[sudo] password for kali: 
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following packages were automatically installed and are no longer required:
  freeglut3 libatk1.0-data libev4 libexporter-tiny-perl libflac8 libfmt8 libgdal31 libgeos3.11.0 libgssdp-1.2-0 libgupnp-1.2-1 libhttp-server-simple-perl libilmbase25 liblerc3
  liblist-moreutils-perl liblist-moreutils-xs-perl libopenexr25 libopenh264-6 libperl5.34 libplacebo192 libpoppler118 libpython3.9-minimal libpython3.9-stdlib libsvtav1enc0 libwebsockets16
  libwireshark15 libwiretap12 libwsutil13 openjdk-11-jre perl-modules-5.34 python-pastedeploy-tpl python3-dataclasses-json python3-limiter python3-marshmallow-enum python3-mypy-extensions
  python3-ntlm-auth python3-requests-ntlm python3-responses python3-spyse python3-token-bucket python3-typing-inspect python3.9 python3.9-minimal
Us

### analysis: The so called PDF-file (command 3)

Let's see what the file command have to say about what file it is Hhm, shell archive text. Let's see the first lines of it Why not make it executable and then run it? Oh, uuencode not found. We need to install sharutils. Now let's try running the script again A file called flag was extracted. What type of file is it?

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ chmod +x Flag.pdf

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ ./Flag.pdf
x - created lock directory _sh00046.
x - extracting flag (text)
./Flag.pdf: 119: uudecode: not found
restore of flag failed
flag: MD5 check failed
x - removed lock directory _sh00046.
```

**Expected:** ┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ sudo apt-get install sharutils
[sudo] password for kali: 
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
The following packages were automatically installed and are no longer required:
  freeglut3 libatk1.0-data libev4 libexporter-tiny-perl libflac8 libfmt8 libgdal31 libgeos3.11.0 libgssdp-1.2-0 libgupnp-1.2-1 libhttp-server-simple-perl libilmbase25 liblerc3
  liblist-moreutils-perl liblist-moreutils-xs-perl libopenexr25 libopenh264-6 libperl5.34 libplacebo192 libpoppler118 libpython3.9-minimal libpython3.9-stdlib libsvtav1enc0 libwebsockets16
  libwireshark15 libwiretap12 libwsutil13 openjdk-11-jre perl-modules-5.34 python-pastedeploy-tpl python3-dataclasses-json python3-limiter python3-marshmallow-enum python3-mypy-extensions
  python3-ntlm-auth python3-requests-ntlm python3-responses python3-spyse python3-token-bucket python3-typing-inspect python3.9 python3.9-minimal
Us

### analysis: The ar archive file

I wonder if there is an ar command to unpack it? We then extract the contents with ar x What kind of file might 'flag' be?

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ ar x flag
```

**Expected:** ┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ ar -h
Usage: ar [emulation options] [-]{dmpqrstx}[abcDfilMNoOPsSTuvV] [--plugin ] [member-name] [count] archive-file file...
       ar -M [<mri-script]
 commands:
  d            - delete file(s) from the archive
  m[ab]        - move file(s) in the archive
  p            - print file(s) found in the archive
  q[f]         - quick append file(s) to the archive
  r[ab][f][u]  - replace existing or insert new file(s) into the archive
  s            - act as ranlib
  t[O][v]      - display contents of the archive
  x[o]         - extract file(s) from the archive
 command specific modifiers:
  [a]          - put file(s) after [member-name]
  [b]          - put file(s) before [member-name] (same as [i])
  [D]          - use zero for timestamps and uids/gids (default)
  [U]          - use actual timestamps and uids/gids
  [N]          - use instance [count] of name
  [f]          - truncate inserted file names
  [P]

### analysis: The ar archive file (command 2)

I wonder if there is an ar command to unpack it? We then extract the contents with ar x What kind of file might 'flag' be?

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ file flag
flag: cpio archive
```

**Expected:** ┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ ar -h
Usage: ar [emulation options] [-]{dmpqrstx}[abcDfilMNoOPsSTuvV] [--plugin ] [member-name] [count] archive-file file...
       ar -M [<mri-script]
 commands:
  d            - delete file(s) from the archive
  m[ab]        - move file(s) in the archive
  p            - print file(s) found in the archive
  q[f]         - quick append file(s) to the archive
  r[ab][f][u]  - replace existing or insert new file(s) into the archive
  s            - act as ranlib
  t[O][v]      - display contents of the archive
  x[o]         - extract file(s) from the archive
 command specific modifiers:
  [a]          - put file(s) after [member-name]
  [b]          - put file(s) before [member-name] (same as [i])
  [D]          - use zero for timestamps and uids/gids (default)
  [U]          - use actual timestamps and uids/gids
  [N]          - use instance [count] of name
  [f]          - truncate inserted file names
  [P]

### analysis: The cpio archive file

Like before, I wonder if there is an cpio command to unpack it? So we can extract files with cpio -i. Lets try that. Hhm, the command "hanged" almost like it expected something more and I had to CTRL-C out of it. We could try redirecting the file instead Better, but we get a new error instead. cpio doesn't like that there is a file called flag already present. Let's rename our file and try again Excellent. Now we check what type of file we have got this time

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ cpio -h
cpio: invalid option -- 'h'
Try 'cpio --help' or 'cpio --usage' for more information.

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ cpio --help
Usage: cpio [OPTION...] [destination-directory]
GNU `cpio' copies files to and from archives

Examples:
  # Copy files named in name-list to the archive
  cpio -o  archive]
  # Extract files from the archive
  cpio -i [
```

### analysis: The cpio archive file (command 2)

Like before, I wonder if there is an cpio command to unpack it? So we can extract files with cpio -i. Lets try that. Hhm, the command "hanged" almost like it expected something more and I had to CTRL-C out of it. We could try redirecting the file instead Better, but we get a new error instead. cpio doesn't like that there is a file called flag already present. Let's rename our file and try again Excellent. Now we check what type of file we have got this time

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ cpio -i flag

^C
```

### analysis: The cpio archive file (command 3)

Like before, I wonder if there is an cpio command to unpack it? So we can extract files with cpio -i. Lets try that. Hhm, the command "hanged" almost like it expected something more and I had to CTRL-C out of it. We could try redirecting the file instead Better, but we get a new error instead. cpio doesn't like that there is a file called flag already present. Let's rename our file and try again Excellent. Now we check what type of file we have got this time

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ cpio -i < flag
cpio: flag not created: newer or same age version exists
2 blocks
```

### analysis: The bzip2 file

Again check if there is a bzip2 command and what parameters we need to unpack Unpack with bzip2 -d What kind of file is 'flag.out' then?

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ bzip2 -h
bzip2, a block-sorting file compressor.  Version 1.0.8, 13-Jul-2019.

   usage: bzip2 [flags and input files in any order]

   -h --help           print this message
   -d --decompress     force decompression
   -z --compress       force compression
   -k --keep           keep (don't delete) input files
   -f --force          overwrite existing output files
   -t --test           test compressed file integrity
   -c --stdout         output to standard out
   -q --quiet          suppress noncritical error messages
   -v --verbose        be verbose (a 2nd -v gives more)
   -L --license        display software version & license
   -V --version        display software version & license
   -s --small          use less memory (at most 2500k)
   -1 .. -9            set block size to 100k .. 900k
   --fast              alias for -1
   --best              alias for -9

   If invoked as `bzip2', default action is to compress.
              as `bunzip2',  default action is to decompress.
              as `bzcat', default action is to decompress to stdout.

   If no file names are given, bzip2 compresses or decompresses
   from standard input to standard output.  You can combine
   short flags, so `-v -4' means the same as -v4 or -4v, &c.
```

### analysis: The bzip2 file (command 2)

Again check if there is a bzip2 command and what parameters we need to unpack Unpack with bzip2 -d What kind of file is 'flag.out' then?

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ bzip2 -d flag
bzip2: Can't guess original name for flag -- using flag.out
```

### analysis: The bzip2 file (command 3)

Again check if there is a bzip2 command and what parameters we need to unpack Unpack with bzip2 -d What kind of file is 'flag.out' then?

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Forensics/File_Types]
└─$ file flag.out
flag.out: gzip compressed data, was "flag", last modified: Tue Mar 15 06:50:39 2022, from Unix, original size modulo 2^32 328
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Forensics/File_types.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Forensics/File_types.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
