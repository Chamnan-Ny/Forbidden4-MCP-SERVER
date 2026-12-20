# Plague of Locust

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E15CD6D55B382E0D`
> Repository: Dvd848/CTFs
> Original path: 2023_BasmachAlpha/8_Plague_of_locust.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_BasmachAlpha/8_Plague_of_locust.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2023 BasmachAlpha
**Difficulty:** 

## Description

“if you refuse to let My people go, behold, tomorrow I will bring locusts into your territory. And they shall cover the face of the earth, so that no one will be able to see the earth; and they shall eat the residue of what is left, which remains to you from the hail, and they shall eat every tree which grows up for you out of the field” (Exodus 10:4-5). Prepare yourself! You are about to be attacked by a swarm of locusts, try to stay calm and focus on the picture. Note: This is not a reverse challenge An archive was attached.

## Concept

“if you refuse to let My people go, behold, tomorrow I will bring locusts into your territory. And they shall cover the face of the earth, so that no one will be able to see the earth; and they shall eat the residue of what is left, which remains to you from the hail, and they shall eat every tree which grows up for you out of the field” (Exodus 10:4-5). Prepare yourself! You are about to be attacked by a swarm of locusts, try to stay calm and focus on the picture. Note: This is not a reverse challenge An archive was attached.

## Objective

Reproduce the documented solution for Plague of Locust and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)
- Appendix: Reversing the Executable

## Tools

python, strings, file, john, ghidra, uncompyle6

## Phases

### exploitation: Solution

We extract the archive and get two files: We have a Windows executable and a PNG image. Let's run the executable: Amusingly, the screen gets filled with Locusts until the program is killed. Anyway, the program is complaining that it doesn't understand what "PNG" is. In our context, PNG is the format (and extension) of the attached image. The first few bytes of any PNG image contain the 89 50 4E 47 magic signature, which essentially contain the string PNG. So what happens if we edit the file and

```bash
PS E:\CTFs\basmach\locust> .\script.exe
- If you wanna play a game ask politely!
- I  couldn't undestand what 'PNG' means
```

**Expected:** ┌──(user@kali)-[~/CTFs/basmach/Plague_of_locust]
└─$ ls -al locust
total 32992
drwxr-xr-x 2 user user     4096 Mar 26 17:43 .
drwxr-xr-x 3 user user     4096 Apr 12 15:10 ..
-rw-r--r-- 1 user user 33756326 Mar 20 13:07 script.exe
-rw-r--r-- 1 user user    16348 Mar 20 14:50 ארבה.png
...
hey! I'm going to ask you a few riddles and if you can solve them all I will give you the flag! to proceed just repeat this message.

### exploitation: Solution (command 2)

We extract the archive and get two files: We have a Windows executable and a PNG image. Let's run the executable: Amusingly, the screen gets filled with Locusts until the program is killed. Anyway, the program is complaining that it doesn't understand what "PNG" is. In our context, PNG is the format (and extension) of the attached image. The first few bytes of any PNG image contain the 89 50 4E 47 magic signature, which essentially contain the string PNG. So what happens if we edit the file and

Documented artifact:
89 50 4E 47 0D 0A 1A 0A 00 00 00 0D 49 48 44 52 | .PNG........IHDR
->
89 54 45 53 54 0A 1A 0A 00 00 00 0D 49 48 44 52 | .TEST.......IHDR

**Expected:** ┌──(user@kali)-[~/CTFs/basmach/Plague_of_locust]
└─$ ls -al locust
total 32992
drwxr-xr-x 2 user user     4096 Mar 26 17:43 .
drwxr-xr-x 3 user user     4096 Apr 12 15:10 ..
-rw-r--r-- 1 user user 33756326 Mar 20 13:07 script.exe
-rw-r--r-- 1 user user    16348 Mar 20 14:50 ארבה.png
...
hey! I'm going to ask you a few riddles and if you can solve them all I will give you the flag! to proceed just repeat this message.

### exploitation: Solution (command 3)

We extract the archive and get two files: We have a Windows executable and a PNG image. Let's run the executable: Amusingly, the screen gets filled with Locusts until the program is killed. Anyway, the program is complaining that it doesn't understand what "PNG" is. In our context, PNG is the format (and extension) of the attached image. The first few bytes of any PNG image contain the 89 50 4E 47 magic signature, which essentially contain the string PNG. So what happens if we edit the file and

```bash
PS E:\CTFs\basmach\locust> .\script.exe
- If you wanna play a game ask politely!
- I  couldn't undestand what 'TEST' means
```

**Expected:** ┌──(user@kali)-[~/CTFs/basmach/Plague_of_locust]
└─$ ls -al locust
total 32992
drwxr-xr-x 2 user user     4096 Mar 26 17:43 .
drwxr-xr-x 3 user user     4096 Apr 12 15:10 ..
-rw-r--r-- 1 user user 33756326 Mar 20 13:07 script.exe
-rw-r--r-- 1 user user    16348 Mar 20 14:50 ארבה.png
...
hey! I'm going to ask you a few riddles and if you can solve them all I will give you the flag! to proceed just repeat this message.

### analysis: Appendix: Reversing the Executable

As mentioned by the description, this isn't a reversing challenge. However, we'll see here how it was easier to solve the challenge with reversing. If we try to open the executable in Ghidra, we see lots of strings related to Python. The executable is also called script.exe. It sounds like it's a Python script packed to an exe. First, we must find a way to reverse the Python -> exe process. This script helps us do that: We have a script.pyc (compiled bytecode) file, but no sources. Solutions suc

```python
>>> import script
>>> help(script.main)
Help on function main in module script:

main()

>>> import dis
>>> dis.dis(script.main)
 24           0 RESUME                   0

 25           2 NOP

 26           4 LOAD_CONST               1 (0)
              6 STORE_FAST               0 (counterLines)

 27           8 LOAD_GLOBAL              1 (NULL + print)
             20 LOAD_CONST               2 ('- If you wanna play a game ask politely!')
             22 PRECALL                  1
             26 CALL                     1
             36 POP_TOP

 28          38 LOAD_GLOBAL              3 (NULL + open)
             50 LOAD_GLOBAL              4 (CRICKET_PATH)
             62 LOAD_CONST               3 ('rb+')
             64 PRECALL                  2
             68 CALL                     2
             78 BEFORE_WITH
             80 STORE_FAST               1 (f)

 29          82 LOAD_FAST                1 (f)
             84 LOAD_METHOD              3 (readlines)
            106 PRECALL                  0
            110 CALL                     0
            120 STORE_FAST               2 (lines)

 30         122 LOAD_FAST                2 (lines)
            124 LOAD_CONST               1 (0)
            126 BINARY_SUBSCR
            136 LOAD_METHOD              4 (strip)
            158 PRECALL                  0
            162 CALL                     0
            172 LOAD_METHOD              5 (decode)
            194 LOAD_CONST               4 ('utf-8')
            196 LOAD_CONST               5 ('ignore')
            198 PRECALL                  2
            202 CALL                     2
            212 STORE_FAST               3 (input)

 31         214 LOAD_FAST                3 (input)
            216 LOAD_METHOD              6 (startswith)
            238 LOAD_CONST               6 ('please')
            240 PRECALL                  1
            244 CALL                     1
            254 EXTENDED_ARG             4
            256 POP_JUMP_FORWARD_IF_FALSE  1094 (to 2446)

 32         258 LOAD_GLOBAL              1 (NULL + print)
            270 LOAD_FAST                3 (input)
            272 PRECALL                  1
            276 CALL                     1
            286 POP_TOP

 33         288 LOAD_FAST                0 (counterLines)
            290 LOAD_CONST               7 (1)
            292 BINARY_OP               13 (+=)
            296 STORE_FAST               0 (counterLines)

 35         298 LOAD_GLOBAL              1 (NULL + print)
            310 LOAD_CONST               8 ('- aGV5ISBJJ20gZ29pbmcgdG8gYXNrIHlvdSBhIGZldyByaWRkbGVzIGFuZCBpZiB5b3UgY2FuIHNvbHZlIHRoZW0gYWxsIEkgd2lsbCBnaXZlIHlvdSB0aGUgZmxhZyEgdG8gcHJvY2VlZCBqdXN0IHJlcGVhdCB0aGlzIG1lc3NhZ2Uu')
            312 PRECALL                  1
            316 CALL                     1
            326 POP_TOP

 36         328 LOAD_FAST                2 (lines)
            330 LOAD_CONST               7 (1)
            332 BINARY_SUBSCR
            342 LOAD_METHOD              4 (strip)
            364 PRECALL                  0
            368 CALL                     0
            378 LOAD_METHOD              5 (decode)
            400 LOAD_CONST               4 ('utf-8')
            402 LOAD_CONST               5 ('ignore')
            404 PRECALL                  2
            408 CALL                     2
            418 STORE_FAST               3 (input)

 37         420 LOAD_FAST                3 (input)
            422 LOAD_METHOD              6 (startswith)
            444 LOAD_CONST               9 ("hey! I'm going to ask you a few riddles and if you can solve them all I will give you the flag!")
            446 PRECALL                  1
            450 CALL                     1
            460 EXTENDED_ARG             3
            462 POP_JUMP_FORWARD_IF_FALSE   925 (to 2314)

 38         464 LOAD_GLOBAL              1 (NULL + print)
            476 LOAD_FAST                3 (input)
            478 PRECALL                  1
            482 CALL                     1
            492 POP_TOP

 39         494 LOAD_FAST                0 (counterLines)
            496 LOAD_CONST               7 (1)
            498 BINARY_OP               13 (+=)
            502 STORE_FAST               0 (counterLines)

 41         504 LOAD_GLOBAL              1 (NULL + print)
            516 LOAD_CONST              10 ("- Let's start easy...")
            518 PRECALL                  1
            522 CALL                     1
            532 POP_TOP

 42         534 LOAD_GLOBAL              1 (NULL + print)
            546 LOAD_CONST              11 ('- What is 2 + 2 = ?')
            548 PRECALL                  1
            552 CALL                     1
            562 POP_TOP

 43         564 LOAD_FAST                2 (lines)
            566 LOAD_CONST              12 (2)
            568 BINARY_SUBSCR
            578 LOAD_METHOD              4 (strip)
            600 PRECALL                  0
```

**Expected:** PS E:\CTFs\basmach\locust> py -3.11 .\pyinstxtractor.py .\script.exe
[+] Processing .\script.exe
[+] Pyinstaller version: 2.1+
[+] Python version: 3.11
[+] Length of package: 33377958 bytes
[+] Found 121 files in CArchive
[+] Beginning extraction...please standby
[+] Possible entry point: pyiboot01_bootstrap.pyc
[+] Possible entry point: pyi_rth_inspect.pyc
[+] Possible entry point: pyi_rth_pkgres.pyc
[+] Possible entry point: pyi_rth_win32comgenpy.pyc
[+] Possible entry point: pyi_rth_pywintypes.pyc
[+] Possible entry point: pyi_rth_pythoncom.pyc
[+] Possible entry point: pyi_rth_pkgutil.pyc
[+] Possible entry point: pyi_rth_multiprocessing.pyc
[+] Possible entry point: pyi_rth_setuptools.pyc
[+] Possible entry point: script.pyc
[+] Found 748 files in PYZ archive
[+] Successfully extracted pyinstaller archive: .\script.exe

You can now use a python decompiler on the pyc files within the extracted directory

## Source

- Repository: `Dvd848/CTFs`
- Path: `2023_BasmachAlpha/8_Plague_of_locust.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_BasmachAlpha/8_Plague_of_locust.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
