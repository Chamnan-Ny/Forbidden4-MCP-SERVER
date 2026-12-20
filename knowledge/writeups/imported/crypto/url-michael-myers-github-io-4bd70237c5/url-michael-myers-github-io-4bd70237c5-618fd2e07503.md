# 19 Jun 2017, 21:49

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A18FE2D55793417`
> Repository: url/michael-myers-github-io-4bd70237c5
> Original path: https://michael-myers.github.io/blog/post/ctf-forensics-field-guide/
> Source: https://michael-myers.github.io/blog/post/ctf-forensics-field-guide/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Forensics Field Guide.html
**Difficulty:** 

## Description

In a CTF context, “Forensics” challenges can include file format analysis, steganography, memory dump analysis, or network packet capture analysis. Any challenge to examine and process a hidden piece of information out of static data files (as opposed to executable programs or remote servers) could be considered a Forensics challenge (unless it involves cryptography, in which case it probably belongs in the Crypto category). Forensics is a broad CTF category that does not map well to any particular job role in the security industry, although some challenges model the kinds of tasks seen in Incident Response (IR). Even in IR work, computer forensics is usually the domain of law enforcement se

## Concept

What follows is a high-level overview of some of the common concepts in forensics CTF challenges, and some recommended tools for performing common tasks.

## Objective

Reproduce the documented solution for 19 Jun 2017, 21:49 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- For solving forensics CTF challenges, the three most useful abilities are probably:
- Knowing a scripting language (e.g., Python)
- Knowing how to manipulate binary data (byte-level manipulations) in that language
- Recognizing formats, protocols, structures, and encodings
- The first and second you can learn and practice outside of a CTF, but the third may only come from experience. Hopefully with this document, you can at least get a good headstart.
- And of course, like most CTF play, the ideal environment is a Linux system with – occasionally – Windows in a VM. MacOS is not a bad environment to substitute for Linux, if you can

## Tools

python, strings, file, binwalk, exiftool, zsteg, foremost, volatility, wireshark, tshark, tcpdump, ida, autopsy, sleuthkit, responder, dig

## Phases

### analysis: Manipulating Binary Data in Python

Assuming you have already picked up some Python programming, you still may not know how to effectively work with binary data. Low-level languages like C might be more naturally suited for this task, but Python’s many useful packages from the open-source community outweigh its learning curve for working with binary data. Here are some examples of working with binary data in Python. Writing or reading a file in binary mode: The bytearray type is a mutable sequence of bytes, and is available in bot

```python
f = open('Reverseit', "rb")
s = f.read()
f.close()
f = open('ItsReversed', "wb")
f.write(s[::-1])
f.close()
```

### analysis: Manipulating Binary Data in Python (command 2)

Assuming you have already picked up some Python programming, you still may not know how to effectively work with binary data. Low-level languages like C might be more naturally suited for this task, but Python’s many useful packages from the open-source community outweigh its learning curve for working with binary data. Here are some examples of working with binary data in Python. Writing or reading a file in binary mode: The bytearray type is a mutable sequence of bytes, and is available in bot

```python
>>> s = bytearray(b"Hello World")
>>> for c in s: print(c)
...
72
101
108
108
111
32
87
111
114
108
100
```

### analysis: Manipulating Binary Data in Python (command 3)

Assuming you have already picked up some Python programming, you still may not know how to effectively work with binary data. Low-level languages like C might be more naturally suited for this task, but Python’s many useful packages from the open-source community outweigh its learning curve for working with binary data. Here are some examples of working with binary data in Python. Writing or reading a file in binary mode: The bytearray type is a mutable sequence of bytes, and is available in bot

```python
>>> example2 = bytearray.fromhex(u'00 ff')
>>> example2
bytearray(b'\x00\xff')
>>> example2[1]
255
```

### analysis: File format identification (and “magic bytes”)

Almost every forensics challenge will involve a file, usually without any context that would give you a guess as to what the file is. Filetypes, as a concept for users, have historically been indicated either with filetype extensions (e.g., readme.md for MarkDown), MIME types (as on the web, with Content-Type headers), or with metadata stored in the filesystem (as with the mdls command in MacOS). In a CTF, part of the game is to identify the file ourselves, using a heuristic approach. The tradit

```bash
file screenshot.png
screenshot.png: PNG image data, 1920 x 1080, 8-bit/color RGBA, non-interlaced
```

### analysis: File carving

Files-within-files is a common trope in forensics CTF challenges, and also in embedded systems’ firmware where primitive or flat filesystems are common. The term for identifying a file embedded in another file and extracting it is “file carving.” One of the best tools for this task is the firmware analysis tool binwalk. scalpel, now a part of SleuthKit (discussed further under Filesystems) is another tool for file-carving, formerly known as Foremost. To manually extract a sub-section of a file (

```bash
dd if=./file_with_a_file_in_it.xxx of=./extracted_file.xxx bs=1 skip=1335205 count=40668937
```

### analysis: Initial analysis

At first you may not have any leads, and need to explore the challenge file at a high-level for a clue toward what to look at next. Some of the useful commands to know are strings to search for all plain-text strings in the file, grep to search for particular strings, bgrep to search for non-text data patterns, and hexdump. Example of using strings to find ASCII strings, with file offsets: Unicode strings, if they are UTF-8, might show up in the search for ASCII strings. But to search for other

```bash
strings -o screenshot.png
     12 IHDR
     36 $iCCPICC Profile
     88 U2EI4HB
...
     767787 IEND
```

**Expected:** show up in the search for ASCII strings.

### analysis: Initial analysis (command 2)

At first you may not have any leads, and need to explore the challenge file at a high-level for a clue toward what to look at next. Some of the useful commands to know are strings to search for all plain-text strings in the file, grep to search for particular strings, bgrep to search for non-text data patterns, and hexdump. Example of using strings to find ASCII strings, with file offsets: Unicode strings, if they are UTF-8, might show up in the search for ASCII strings. But to search for other

```bash
bgrep 89504e47 screenshot.png
screenshot.png: 00000000
```

**Expected:** show up in the search for ASCII strings.

### analysis: Initial analysis (command 3)

At first you may not have any leads, and need to explore the challenge file at a high-level for a clue toward what to look at next. Some of the useful commands to know are strings to search for all plain-text strings in the file, grep to search for particular strings, bgrep to search for non-text data patterns, and hexdump. Example of using strings to find ASCII strings, with file offsets: Unicode strings, if they are UTF-8, might show up in the search for ASCII strings. But to search for other

```bash
hexdump -C screenshot.png | less
00000000  89 50 4e 47 0d 0a 1a 0a  00 00 00 0d 49 48 44 52  |.PNG........IHDR|
00000010  00 00 05 ca 00 00 02 88  08 06 00 00 00 40 3d c9  |.............@=.|
00000020  a4 00 00 18 24 69 43 43  50 49 43 43 20 50 72 6f  |....$iCCPICC Pro|
00000030  66 69 6c 65 00 00 58 85  95 79 09 38 55 5d f8 ef  |file..X..y.8U]..|
00000040  da 67 9f c9 71 0c c7 41  e6 79 9e 87 0c 99 e7 39  |.g..q..A.y.....9|
:
```

**Expected:** show up in the search for ASCII strings.

### analysis: Binary-as-text encodings

Binary is 1’s and 0’s, but often is transmitted as text. It would be wasteful to transmit actual sequences of 101010101, so the data is first encoded using one of a variety of methods. This is what is referred to as binary-to-text encoding, a popular trope in CTF challenges. When doing a strings analysis of a file as discussed above, you may uncover this binary data encoded as text strings. We mentioned that to excel at forensics CTF challenges, it is important to be able to recognize encodings.

```bash
echo aGVsbG8gd29ybGQh | base64 -D
hello world!
```

### analysis: Binary-as-text encodings (command 2)

Binary is 1’s and 0’s, but often is transmitted as text. It would be wasteful to transmit actual sequences of 101010101, so the data is first encoded using one of a variety of methods. This is what is referred to as binary-to-text encoding, a popular trope in CTF challenges. When doing a strings analysis of a file as discussed above, you may uncover this binary data encoded as text strings. We mentioned that to excel at forensics CTF challenges, it is important to be able to recognize encodings.

```bash
echo hello world\! | xxd -p
68656c6c6f20776f726c64210a
```

### analysis: Image file format analysis

CTFs are supposed to be fun, and image files are good for containing hacker memes, so of course image files often appear in CTF challenges. Image file formats are complex and can be abused in many ways that make for interesting analysis puzzles involving metadata fields, lossy and lossless compression, checksums, steganography, or visual data encoding schemes. The easy initial analysis step is to check an image file’s metadata fields with exiftool. If an image file has been abused for a CTF, its

```bash
exiftool screenshot.png
ExifTool Version Number         : 10.53
File Name                       : screenshot.png
Directory                       : .
File Size                       : 750 kB
File Modification Date/Time     : 2017:06:13 22:34:05-04:00
File Access Date/Time           : 2017:06:17 13:19:58-04:00
File Inode Change Date/Time     : 2017:06:13 22:34:05-04:00
File Permissions                : rw-r--r--
File Type                       : PNG
File Type Extension             : png
MIME Type                       : image/png
Image Width                     : 1482
Image Height                    : 648
Bit Depth                       : 8
Color Type                      : RGB with Alpha
Compression                     : Deflate/Inflate
...
Primary Platform                : Apple Computer Inc.
CMM Flags                       : Not Embedded, Independent
Device Manufacturer             : APPL
Device Model                    :
...
Exif Image Width                : 1482
Exif Image Height               : 648
Image Size                      : 1482x648
Megapixels                      : 0.960
```

**Expected:** output, truncated: PNG files, in particular, are popular in CTF challenges, probably for their lossless compression suitable for hiding non-visual data in the image.

### analysis: Filesystems analysis

Occasionally, a CTF forensics challenge consists of a full disk image, and the player needs to have a strategy for finding a needle (the flag) in this haystack of data. Triage, in computer forensics, refers to the ability to quickly narrow down what to look at. Without a strategy, the only option is looking at everything, which is time-prohibitive (not to mention exhausting). Example of mounting a CD-ROM filesystem image: Once you have mounted the filesystem, the tree command is not bad for a qu

```bash
mkdir /mnt/challenge
mount -t iso9660 challengefile /mnt/challenge
```

## Source

- Repository: `url/michael-myers-github-io-4bd70237c5`
- Path: `https://michael-myers.github.io/blog/post/ctf-forensics-field-guide/`
- Commit: ``
- URL: https://michael-myers.github.io/blog/post/ctf-forensics-field-guide/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
