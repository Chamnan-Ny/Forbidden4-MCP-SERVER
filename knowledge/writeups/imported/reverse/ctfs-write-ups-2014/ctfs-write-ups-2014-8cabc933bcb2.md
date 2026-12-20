# DEFKTHON CTF: Reversing 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2EBCFC5219B453C`
> Repository: ctfs/write-ups-2014
> Original path: defkthon-ctf/reversing-300/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/reversing-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Defkthon CTF
**Difficulty:** 

## Description

_This write-up is made by the HacknamStyle CTF team._ So file 300.exe says that it’s an ordinary PE32 windows executable. When opening it in IDA and viewing all the strings referenced by the program, we see a lot of Python API functions that are dynamically loaded. It turns out the executable is also a valid ZIP file, and this zip file contains the hashlib python module. This is an open source module, suggesting that the program somehow uses this module to check the password entered by the user. We want to extract the embedded python code. One string located close to the python API function names is _MEIPASS2. This string is an environment variable used by PyInstaller. Lucky for us, PyInstal

## Concept

_This write-up is made by the HacknamStyle CTF team._ So file 300.exe says that it’s an ordinary PE32 windows executable. When opening it in IDA and viewing all the strings referenced by the program, we see a lot of Python API functions that are dynamically loaded. It turns out the executable is also a valid ZIP file, and this zip file contains the hashlib python module. This is an open source module, suggesting that the program somehow uses this module to check the password entered by the user. We want to extract the embedded python code. One string located close to the python API function names is _MEIPASS2. This string is an environment variable used by PyInstaller. Lucky for us, PyInstal

## Objective

Reproduce the documented solution for DEFKTHON CTF: Reversing 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, strings, file

## Phases

### analysis: Write-up

_This write-up is made by the HacknamStyle CTF team._ So file 300.exe says that it’s an ordinary PE32 windows executable. When opening it in IDA and viewing all the strings referenced by the program, we see a lot of Python API functions that are dynamically loaded. It turns out the executable is also a valid ZIP file, and this zip file contains the hashlib python module. This is an open source module, suggesting that the program somehow uses this module to check the password entered by the user.

```py
#AJIN ABRAHAM | OPENSECURITY.IN
from passlib.hash import cisco_pix as pix
import sys,base64
user=""
xx=""
if(len(sys.argv)>1):
     x=sys.argv[1]
     hashus = pix.encrypt("DEFCON14-CTF-IS", user=x)
     z=[89,86,69,121,100,82,69,103,98,47,48,103,80,71,77,121]
     for zz in z:
          xx+= chr(zz+(275*100001-275*1000-27225274))
     hashgen = pix.encrypt("DEFCON14-CTF-IS", user=base64.decodestring(xx))
     if(hashgen==hashus):
          print "Oh Man You got it! But :( ===>    " + str(base64.encodestring(base64.decodestring(xx)))
     else:
          print "Naaaaaaa !! You are screweD"
else:
     print "Password !!"
```

**Expected:** we see a lot of Python API functions that are dynamically loaded.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `defkthon-ctf/reversing-300/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/defkthon-ctf/reversing-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
