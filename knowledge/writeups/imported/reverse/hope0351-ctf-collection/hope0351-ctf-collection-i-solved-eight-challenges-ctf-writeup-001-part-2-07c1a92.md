# I solved EIGHT challenges — CTF Writeup 001 (Part 2)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5265FE6D04EF238`
> Repository: Hope0351/CTF-collection
> Original path: 04-reverse-engineering/writeups/medium/i-solved-eight-challenges-ctf-writeup-001-part-2-d18dd1d6c774.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/04-reverse-engineering/writeups/medium/i-solved-eight-challenges-ctf-writeup-001-part-2-d18dd1d6c774.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

I solved EIGHT challenges — CTF Writeup 001 (Part 2) Harry Zhu · May 22, 2024 [ ](/web/20251008203809/) IDA Pro and Ghildra Where were we? Let’s check back on the first part before we move on. Right… the Packer’s Paradox. thinkingprocessing thought Alright, let’s do it! Quick reminder: Be sure to have Kali installed for this challenge!

## Concept

Reproduce the documented solution for I solved EIGHT challenges — CTF Writeup 001 (Part 2) and recover the flag.

## Objective

Reproduce the documented solution for I solved EIGHT challenges — CTF Writeup 001 (Part 2) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Challenge #4: Packer’s Paradox
- Challenge #4: Packer’s Paradox (command 2)
- Challenge #5: Printer
- Challenge #6: Header Hinterlands

## Tools

strings, file, cyberchef, ida, docker

## Phases

### analysis: Challenge #4: Packer’s Paradox

We were first provided a Microsoft Executable (EXE) file. I first did some elementary Linux commands to explore the file’s metadata and content. A flag starts with “C1”, remember? I just quickly checked that here. Perfect! This confirms my initial suspicion. It’s packed with UPX compression. Let’s put it through an Unpacker tool before we look through the assembly, or do we even need to? Let’s use this unpacker UPX tool: https://www.kali.org/tools/upx-ucl/ I was then able to move the file to Kal

```bash
scp ~/Downloads/Packer.exe kali@:/home/kali/.
```

**Expected:** ➜ Packer strings PackerParadox.exe | grep C1
C1jF
...
➜ Packer file PackerParadox.exe
PackerParadox.exe: PE32 executable (GUI) Intel 80386, for MS Windows, UPX compressed
...
upx-ucl --help # get help or the manpage for this tool

upx-ucl -d Packer.exe # used to decompress the file

### analysis: Challenge #4: Packer’s Paradox (command 2)

We were first provided a Microsoft Executable (EXE) file. I first did some elementary Linux commands to explore the file’s metadata and content. A flag starts with “C1”, remember? I just quickly checked that here. Perfect! This confirms my initial suspicion. It’s packed with UPX compression. Let’s put it through an Unpacker tool before we look through the assembly, or do we even need to? Let’s use this unpacker UPX tool: https://www.kali.org/tools/upx-ucl/ I was then able to move the file to Kal

Documented artifact:
➜ DOD strings PackerParadox.exe | grep C1

**Expected:** ➜ Packer strings PackerParadox.exe | grep C1
C1jF
...
➜ Packer file PackerParadox.exe
PackerParadox.exe: PE32 executable (GUI) Intel 80386, for MS Windows, UPX compressed
...
upx-ucl --help # get help or the manpage for this tool

upx-ucl -d Packer.exe # used to decompress the file

### analysis: Challenge #5: Printer

This was a web challenge and an easy one. Always check robots.txt for any web challenge claiming to be easy. It always is. For this problem, you’ll see something like this: LOL — perfect! Inside it says: Forgot the password, and the challenge website just went down, but that was it! Now, the infrastructure hosting this web server was on Google Cloud instances that didn’t share the right connection pooling. So, participants, including myself, had to spam the login box to get the flag. It was a ta

Documented artifact:
... dev password is

**Expected:** Disallow: /notes.txt

### analysis: Challenge #6: Header Hinterlands

I was given a TAR file, which was a saved Docker instance. Initially, I went through all the blobs honestly by brute forcing to check every file, to which I found an Nginx configuration file where it has Base64 encoded data. OK.. wow, too easy! Decoding this with Cyberchef gives us this

Documented artifact:
listen 80;

 # Define the location of your root directory
 root /usr/share/nginx/html;

 # Define the custom 404 page
 error_page 404 /custom_404.html;

 # Location block for your main content
 location / {
 try_files $uri $uri/ =404;
 add_header X-Syndicate-Command "QzF7YW1AejFuZ193aEB0X3VfY0BuX2gxZDNfMW5faDNAZDNyc30=" always;
 }

### analysis: Challenge #6: Header Hinterlands (command 2)

I was given a TAR file, which was a saved Docker instance. Initially, I went through all the blobs honestly by brute forcing to check every file, to which I found an Nginx configuration file where it has Base64 encoded data. OK.. wow, too easy! Decoding this with Cyberchef gives us this

Documented artifact:

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `04-reverse-engineering/writeups/medium/i-solved-eight-challenges-ctf-writeup-001-part-2-d18dd1d6c774.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/04-reverse-engineering/writeups/medium/i-solved-eight-challenges-ctf-writeup-001-part-2-d18dd1d6c774.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
