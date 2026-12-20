# Sunshine CTF 2016 : Where is florida man

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-199E830A4E65FC27`
> Repository: ctfs/write-ups-2016
> Original path: sunshine-ctf-2016/forensics/where-is-floridaman-400/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/sunshine-ctf-2016/forensics/where-is-floridaman-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Sunshine CTF 2016
**Difficulty:** 

## Description

Unzipping the file we're given and running file: After some manual looking around in a hexdump tool, I decided to retrieve all MFT entries: Between all the entries, we get the following two: So, we probably should extract this archive. I carved it out using foremost. Trying to extract the archive prompts us for a password: We also notice some text files named 001.txt, ..., 007.txt: Looking through the output I find the following interesting MFT entry: Note that I knew that small files have their contents in the MFT, which gave me some interest in the MFT entries. Trying the string N2ZDWW47XKY8X6TLUTPR6Q4D76RHU7ENVCPA8CVK" for the 7z password worked. We now have the file floridadump. Looking

## Concept

Unzipping the file we're given and running file: After some manual looking around in a hexdump tool, I decided to retrieve all MFT entries: Between all the entries, we get the following two: So, we probably should extract this archive. I carved it out using foremost. Trying to extract the archive prompts us for a password: We also notice some text files named 001.txt, ..., 007.txt: Looking through the output I find the following interesting MFT entry: Note that I knew that small files have their contents in the MFT, which gave me some interest in the MFT entries. Trying the string N2ZDWW47XKY8X6TLUTPR6Q4D76RHU7ENVCPA8CVK" for the 7z password worked. We now have the file floridadump. Looking

## Objective

Reproduce the documented solution for Sunshine CTF 2016 : Where is florida man and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, strings, file, foremost, volatility, openssl

## Phases

### analysis: Write-up

Unzipping the file we're given and running file: After some manual looking around in a hexdump tool, I decided to retrieve all MFT entries: Between all the entries, we get the following two: So, we probably should extract this archive. I carved it out using foremost. Trying to extract the archive prompts us for a password: We also notice some text files named 001.txt, ..., 007.txt: Looking through the output I find the following interesting MFT entry: Note that I knew that small files have their

```bash
vol.py -f whereisfloridaman mftparser --output-file=huehue.txt
```

**Expected:** [fagrant@ctf ~]$ file whereisfloridaman 
whereisfloridaman: DOS/MBR boot sector MS-MBR Windows 7 english at offset 0x163 "Invalid partition table" at offset 0x17b "Error loading operating system" at offset 0x19a "Missing operating system", disk signature 0x4030201
...
[fagrant@ctf ~]$ 7z e 00021944.7z

7-Zip [64] 9.38 beta  Copyright (c) 1999-2014 Igor Pavlov  2015-01-03
p7zip Version 9.38.1 (locale=C,Utf16=off,HugeFiles=on,1 CPU,ASM)

Processing archive: 00021944.7z

Enter password (will not be echoed) :

Error: Can not open encrypted archive. Wrong password?

Can't open as archive: 1
Files: 0
Size:       0
Compressed: 0
...
[fagrant@ctf ~]$ ls -alh floridadump 
-r--r--r-- 1 fagrant admin 512M Mar  6 04:05 floridadump
[fagrant@ctf ~]$ file floridadump 
floridadump: data
[fagrant@ctf ~]$ xxd -c32 floridadump | head
00000000: 454d 694c 0100 0000 0010 0000 0000 0000 fffb 0900 0000 0000 0000 0000 0000 0000  EMiL............................
00000020: 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000  ................................
00000040: 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000  ................................
0

### analysis: Write-up (command 2)

Unzipping the file we're given and running file: After some manual looking around in a hexdump tool, I decided to retrieve all MFT entries: Between all the entries, we get the following two: So, we probably should extract this archive. I carved it out using foremost. Trying to extract the archive prompts us for a password: We also notice some text files named 001.txt, ..., 007.txt: Looking through the output I find the following interesting MFT entry: Note that I knew that small files have their

Documented artifact:
MFT entry found at offset 0x3d619908
Attribute: In Use & File
Record Number: 35
Link count: 2

$STANDARD_INFORMATION
Creation                       Modified                       MFT Altered                    Access Date                    Type
------------------------------ ------------------------------ ------------------------------ ------------------------------ ----
2016-03-11 01:52:26 UTC+0000 2016-03-11 01:52:26 UTC+0000   2016-03-11 01:52:26 UTC+0000   2016-03-11 01:52:26 UTC+0000   Archive

$FILE_NAME
Creation                       Modified                       MFT Altered                    Access Date                    Name/Path
------------------------------ ------------------------------ ------------------------------ ------------------------------ ---------
2016-03-11 01:52:26 UTC+0000 2016-03-11 01:52:26 UTC+0000   2016-03-11 01:52:26 UTC+0000   2016-03-11 01:52:26 UTC+0000   FLRID~1.7Z

$FILE_NAME
Creation                       Modified

**Expected:** [fagrant@ctf ~]$ file whereisfloridaman 
whereisfloridaman: DOS/MBR boot sector MS-MBR Windows 7 english at offset 0x163 "Invalid partition table" at offset 0x17b "Error loading operating system" at offset 0x19a "Missing operating system", disk signature 0x4030201
...
[fagrant@ctf ~]$ 7z e 00021944.7z

7-Zip [64] 9.38 beta  Copyright (c) 1999-2014 Igor Pavlov  2015-01-03
p7zip Version 9.38.1 (locale=C,Utf16=off,HugeFiles=on,1 CPU,ASM)

Processing archive: 00021944.7z

Enter password (will not be echoed) :

Error: Can not open encrypted archive. Wrong password?

Can't open as archive: 1
Files: 0
Size:       0
Compressed: 0
...
[fagrant@ctf ~]$ ls -alh floridadump 
-r--r--r-- 1 fagrant admin 512M Mar  6 04:05 floridadump
[fagrant@ctf ~]$ file floridadump 
floridadump: data
[fagrant@ctf ~]$ xxd -c32 floridadump | head
00000000: 454d 694c 0100 0000 0010 0000 0000 0000 fffb 0900 0000 0000 0000 0000 0000 0000  EMiL............................
00000020: 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000  ................................
00000040: 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000  ................................
0

### analysis: Write-up (command 3)

Unzipping the file we're given and running file: After some manual looking around in a hexdump tool, I decided to retrieve all MFT entries: Between all the entries, we get the following two: So, we probably should extract this archive. I carved it out using foremost. Trying to extract the archive prompts us for a password: We also notice some text files named 001.txt, ..., 007.txt: Looking through the output I find the following interesting MFT entry: Note that I knew that small files have their

Documented artifact:
***************************************************************************
MFT entry found at offset 0x40093400
Attribute: In Use & File
Record Number: 37
Link count: 1

$STANDARD_INFORMATION
Creation                       Modified                       MFT Altered                    Access Date                    Type
------------------------------ ------------------------------ ------------------------------ ------------------------------ ----
2016-03-11 01:52:38 UTC+0000 2016-03-11 01:16:22 UTC+0000   2016-03-11 01:52:38 UTC+0000   2016-03-11 01:52:38 UTC+0000   Archive

$FILE_NAME
Creation                       Modified                       MFT Altered                    Access Date                    Name/Path
------------------------------ ------------------------------ ------------------------------ ------------------------------ ---------
2016-03-11 01:52:38 UTC+0000 2016-03-11 01:52:38 UTC+0000   2016-03-11 01:52:38 UTC+0000   2016-03-11 01:52:38 UTC+0

**Expected:** [fagrant@ctf ~]$ file whereisfloridaman 
whereisfloridaman: DOS/MBR boot sector MS-MBR Windows 7 english at offset 0x163 "Invalid partition table" at offset 0x17b "Error loading operating system" at offset 0x19a "Missing operating system", disk signature 0x4030201
...
[fagrant@ctf ~]$ 7z e 00021944.7z

7-Zip [64] 9.38 beta  Copyright (c) 1999-2014 Igor Pavlov  2015-01-03
p7zip Version 9.38.1 (locale=C,Utf16=off,HugeFiles=on,1 CPU,ASM)

Processing archive: 00021944.7z

Enter password (will not be echoed) :

Error: Can not open encrypted archive. Wrong password?

Can't open as archive: 1
Files: 0
Size:       0
Compressed: 0
...
[fagrant@ctf ~]$ ls -alh floridadump 
-r--r--r-- 1 fagrant admin 512M Mar  6 04:05 floridadump
[fagrant@ctf ~]$ file floridadump 
floridadump: data
[fagrant@ctf ~]$ xxd -c32 floridadump | head
00000000: 454d 694c 0100 0000 0010 0000 0000 0000 fffb 0900 0000 0000 0000 0000 0000 0000  EMiL............................
00000020: 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000  ................................
00000040: 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000  ................................
0

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `sunshine-ctf-2016/forensics/where-is-floridaman-400/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/sunshine-ctf-2016/forensics/where-is-floridaman-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
