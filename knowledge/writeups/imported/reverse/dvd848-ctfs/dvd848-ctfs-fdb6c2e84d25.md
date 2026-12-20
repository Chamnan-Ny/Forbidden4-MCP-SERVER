# B1g Mac

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-559BD01395DC1C1F`
> Repository: Dvd848/CTFs
> Original path: 2019_picoCTF/B1g_Mac.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/B1g_Mac.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

Let's extract the file: We get the following contents: We have an executable and a folder named test, with 18 images. Let's run the executable: That's a strange error message, since this is a Windows executable and the server runs on Linux. However, we've seen this message in the past when the program required a flag.txt file in its directory, so lets create one and try again: Ok, something happened. Since no new file appeared, let's re-extract the test directory from the zip file and compare it to the contents of the current test directory in order to see if any of the files have changed. Comparing the two folders using WinMerge, we can see that the files are binary same: Let's dive into Gh

## Concept

Let's extract the file: We get the following contents: We have an executable and a folder named test, with 18 images. Let's run the executable: That's a strange error message, since this is a Windows executable and the server runs on Linux. However, we've seen this message in the past when the program required a flag.txt file in its directory, so lets create one and try again: Ok, something happened. Since no new file appeared, let's re-extract the test directory from the zip file and compare it to the contents of the current test directory in order to see if any of the files have changed. Comparing the two folders using WinMerge, we can see that the files are binary same: Let's dive into Gh

## Objective

Reproduce the documented solution for B1g Mac and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, file, ghidra, x64dbg

## Phases

### exploitation: Solution:

Let's extract the file: We get the following contents: We have an executable and a folder named test, with 18 images. Let's run the executable: That's a strange error message, since this is a Windows executable and the server runs on Linux. However, we've seen this message in the past when the program required a flag.txt file in its directory, so lets create one and try again: Ok, something happened. Since no new file appeared, let's re-extract the test directory from the zip file and compare it

```bash
E:\CTFs\pico\B1g_Mac>"c:\Program Files\7-Zip\7z.exe" x b1g_mac.zip

7-Zip 19.00 (x64) : Copyright (c) 1999-2018 Igor Pavlov : 2019-02-21

Scanning the drive for archives:
1 file, 295964 bytes (290 KiB)

Extracting archive: b1g_mac.zip
--
Path = b1g_mac.zip
Type = zip
Physical Size = 295964

Everything is Ok

Folders: 1
Files: 19
Size:       2408051
Compressed: 295964
```

**Expected:** Item05 - Copy.bmp	  Binary files are identical				        3/26/2019 2:21:28 AM				* 3/26/2019 2:21:28 AM				bmp

### exploitation: Solution: (command 2)

Let's extract the file: We get the following contents: We have an executable and a folder named test, with 18 images. Let's run the executable: That's a strange error message, since this is a Windows executable and the server runs on Linux. However, we've seen this message in the past when the program required a flag.txt file in its directory, so lets create one and try again: Ok, something happened. Since no new file appeared, let's re-extract the test directory from the zip file and compare it

```bash
E:\CTFs\pico\B1g_Mac>dir /s
 Volume in drive E is CTF
 Volume Serial Number is 3C2B-8C21

 Directory of E:\CTFs\pico\B1g_Mac

10/25/2019  11:04 PM              .
10/25/2019  11:04 PM              ..
10/25/2019  02:02 PM           295,964 b1g_mac.zip
04/06/2019  08:24 PM           110,279 main.exe
04/06/2019  02:11 AM              test
               2 File(s)        406,243 bytes

 Directory of E:\CTFs\pico\B1g_Mac\test

04/06/2019  02:11 AM              .
04/06/2019  02:11 AM              ..
03/26/2019  02:20 AM           127,654 Item01 - Copy.bmp
03/26/2019  02:20 AM           127,654 Item01.bmp
03/26/2019  02:20 AM           127,654 Item02 - Copy.bmp
03/26/2019  02:20 AM           127,654 Item02.bmp
03/26/2019  02:20 AM           127,654 Item03 - Copy.bmp
03/26/2019  02:20 AM           127,654 Item03.bmp
03/26/2019  02:21 AM           127,654 Item04 - Copy.bmp
03/26/2019  02:21 AM           127,654 Item04.bmp
03/26/2019  02:21 AM           127,654 Item05 - Copy.bmp
03/26/2019  02:21 AM           127,654 Item05.bmp
03/26/2019  02:24 AM           127,654 Item06 - Copy.bmp
03/26/2019  02:24 AM           127,654 Item06.bmp
03/26/2019  02:24 AM           127,654 Item07 - Copy.bmp
03/26/2019  02:24 AM           127,654 Item07.bmp
03/26/2019  02:25 AM           127,654 Item08 - Copy.bmp
03/26/2019  02:25 AM           127,654 Item08.bmp
03/26/2019  03:15 AM           127,654 ItemTest - Copy.bmp
03/26/2019  03:15 AM           127,654 ItemTest.bmp
              18 File(s)      2,297,772 bytes

     Total Files Listed:
              20 File(s)      2,704,015 bytes
               5 Dir(s)  17,938,530,304 bytes free
```

**Expected:** Item05 - Copy.bmp	  Binary files are identical				        3/26/2019 2:21:28 AM				* 3/26/2019 2:21:28 AM				bmp

### exploitation: Solution: (command 3)

Let's extract the file: We get the following contents: We have an executable and a folder named test, with 18 images. Let's run the executable: That's a strange error message, since this is a Windows executable and the server runs on Linux. However, we've seen this message in the past when the program required a flag.txt file in its directory, so lets create one and try again: Ok, something happened. Since no new file appeared, let's re-extract the test directory from the zip file and compare it

```bash
E:\CTFs\pico\B1g_Mac>main.exe
No flag found, please make sure this is run on the server
```

**Expected:** Item05 - Copy.bmp	  Binary files are identical				        3/26/2019 2:21:28 AM				* 3/26/2019 2:21:28 AM				bmp

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_picoCTF/B1g_Mac.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_picoCTF/B1g_Mac.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
