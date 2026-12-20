# NoConName 2014 Quals: inMISCible

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-938896FF1847B66A`
> Repository: ctfs/write-ups-2014
> Original path: ncn-ctf-quals-2014/inMISCible/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ncn-ctf-quals-2014/inMISCible/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ncn CTF Quals 2014
**Difficulty:** 

## Description

The file has no extension, but using the "file" command we find out it's a gzip archive and the original name is "ctf.py.gz". The source code of this Python file is ROT-13 encoded. And when we run it we get the following output: So we'll have to look at the code to see what's wrong. Let's decode it: Now we can read the source. The first two lines are wrong, but it doesn't matter, the script will run anyway. So, first there are a couple of imports, then a global variable called "flag" is defined (we'll assume the flag will be there at some point), a function called "f" sets it as "Nope!", thereś another variable called "bytecode" with some binary data, a block of code that can only be execute

## Concept

The file has no extension, but using the "file" command we find out it's a gzip archive and the original name is "ctf.py.gz". The source code of this Python file is ROT-13 encoded. And when we run it we get the following output: So we'll have to look at the code to see what's wrong. Let's decode it: Now we can read the source. The first two lines are wrong, but it doesn't matter, the script will run anyway. So, first there are a couple of imports, then a global variable called "flag" is defined (we'll assume the flag will be there at some point), a function called "f" sets it as "Nope!", thereś another variable called "bytecode" with some binary data, a block of code that can only be execute

## Objective

Reproduce the documented solution for NoConName 2014 Quals: inMISCible and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, strings, file

## Phases

### analysis: Write-up

The file has no extension, but using the "file" command we find out it's a gzip archive and the original name is "ctf.py.gz". The source code of this Python file is ROT-13 encoded. And when we run it we get the following output: So we'll have to look at the code to see what's wrong. Let's decode it: Now we can read the source. The first two lines are wrong, but it doesn't matter, the script will run anyway. So, first there are a couple of imports, then a global variable called "flag" is defined

```bash
file ctf
ctf: gzip compressed data, was "ctf.py", from Unix, last modified: Thu Jul 24 18:42:37 2014
mv ctf ctf.py.gz
gzip -d ctf.py.gz
file ctf.py
ctf.py: Python script, ASCII text executable
```

**Expected:** $ head ctf.py -n 2
#!/usr/bin/env python
# -*- coding: rot13 -*-
...
$ NO_CON_NAME=Y python
Python 2.7.3 (default, Mar 13 2014, 11:03:55)
[GCC 4.7.2] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> import ctf_decoded
NCN6ceeeff26e72a40b71e6029a7149ad0626fcf310
...
What is the air-speed velocity of an unladen swallow?

### analysis: Write-up (command 2)

The file has no extension, but using the "file" command we find out it's a gzip archive and the original name is "ctf.py.gz". The source code of this Python file is ROT-13 encoded. And when we run it we get the following output: So we'll have to look at the code to see what's wrong. Let's decode it: Now we can read the source. The first two lines are wrong, but it doesn't matter, the script will run anyway. So, first there are a couple of imports, then a global variable called "flag" is defined

```bash
python ctf.py
Nope!
```

**Expected:** $ head ctf.py -n 2
#!/usr/bin/env python
# -*- coding: rot13 -*-
...
$ NO_CON_NAME=Y python
Python 2.7.3 (default, Mar 13 2014, 11:03:55)
[GCC 4.7.2] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> import ctf_decoded
NCN6ceeeff26e72a40b71e6029a7149ad0626fcf310
...
What is the air-speed velocity of an unladen swallow?

### analysis: Write-up (command 3)

The file has no extension, but using the "file" command we find out it's a gzip archive and the original name is "ctf.py.gz". The source code of this Python file is ROT-13 encoded. And when we run it we get the following output: So we'll have to look at the code to see what's wrong. Let's decode it: Now we can read the source. The first two lines are wrong, but it doesn't matter, the script will run anyway. So, first there are a couple of imports, then a global variable called "flag" is defined

```bash
python
Python 2.7.3 (default, Mar 13 2014, 11:03:55)
[GCC 4.7.2] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> d=open("ctf.py","rU").read().decode("rot13")
>>> d=d.replace('.decode("ebg13")', '')
>>> open("ctf_decoded.py", "w").write(d)
>>> exit()
```

**Expected:** $ head ctf.py -n 2
#!/usr/bin/env python
# -*- coding: rot13 -*-
...
$ NO_CON_NAME=Y python
Python 2.7.3 (default, Mar 13 2014, 11:03:55)
[GCC 4.7.2] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> import ctf_decoded
NCN6ceeeff26e72a40b71e6029a7149ad0626fcf310
...
What is the air-speed velocity of an unladen swallow?

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ncn-ctf-quals-2014/inMISCible/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ncn-ctf-quals-2014/inMISCible/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
