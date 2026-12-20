# Repyc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDD0FB651A656EAC`
> Repository: ByteBandits/writeups
> Original path: watevr-2019/rev/repyc/vn-ki/readme.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/watevr-2019/rev/repyc/vn-ki/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Watevr 2019
**Difficulty:** 

## Description

This was a python bytecode reversing challenge. We are given a python 3.6 bytecode compiled file. Once decompiled we get a python file with variables as unicode characters. I thought this was some obfuscation technique and wasted some time looking for deobfuscators. Then I tried to rename the variables and try to make sense of the code. The function is later called with a list of lists. After soem renaming, we can see the function acts as an executor and the list is a list of commands. The control flow of deobfuscation is wrong. We can see this by executing both pyc and decompiled py file. So I used pdb to step through the bytecode. We can see that our input is processed by subtracting 15 an

## Concept

Reproduce the documented solution for Repyc and recover the flag.

## Objective

Reproduce the documented solution for Repyc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- python

## Tools

python, file

## Phases

### analysis: Points: 147

This was a python bytecode reversing challenge. We are given a python 3.6 bytecode compiled file. Once decompiled we get a python file with variables as unicode characters. I thought this was some obfuscation technique and wasted some time looking for deobfuscators. Then I tried to rename the variables and try to make sense of the code. The function is later called with a list of lists. After soem renaming, we can see the function acts as an executor and the list is a list of commands. The contr

```python
佤 = 0
侰 = ~佤 * ~佤
俴 = 侰 + 侰

def 䯂(䵦):
    굴 = 佤
    굿 = 佤
    괠 = [佤] * 俴 ** (俴 * 俴)
    궓 = [佤] * 100
    괣 = []
    while 䵦[굴][佤] != '듃':
        굸 = 䵦[굴][佤].lower()
        亀 = 䵦[굴][侰:]
        if 굸 == '뉃':
            괠[亀[佤]] = 괠[亀[侰]] + 괠[亀[俴]]
        elif 굸 == '렀':
            괠[亀[佤]] = 괠[亀[侰]] ^ 괠[亀[俴]]
        elif 굸 == '렳':
            괠[亀[佤]] = 괠[亀[侰]] - 괠[亀[俴]]
        elif 굸 == '냃':
            괠[亀[佤]] = 괠[亀[侰]] * 괠[亀[俴]]
        elif 굸 == '뢯':
            괠[亀[佤]] = 괠[亀[侰]] / 괠[亀[俴]]
        elif 굸 == '륇':
            괠[亀[佤]] = 괠[亀[侰]] & 괠[亀[俴]]
        elif 굸 == '맳':
            괠[亀[佤]] = 괠[亀[侰]] | 괠[亀[俴]]
        elif 굸 == '괡':
            괠[亀[佤]] = 괠[亀[佤]]
        elif 굸 == '뫇':
            괠[亀[佤]] = 괠[亀[侰]]
```

**Expected:** ['꽺', 0, 0],
 ['꼖',
  6,
  'á×äÓâæíäàßåÉÛãåäÉÖÓÉäàÓÉÖÓåäÉÓÚÕæïèäßÙÚÉÛÓäàÙÔÉÓâæÉàÓÚÕÓÒÙæäàÉäàßåÉßåÉäàÓÉÚÓáÉ·Ôâ×ÚÕÓÔÉ³ÚÕæïèäßÙÚÉÅä×ÚÔ×æÔÉ×Úïá×ïåÉßÉÔÙÚäÉæÓ×ÜÜïÉà×âÓÉ×ÉÑÙÙÔÉâßÔÉÖãäÉßÉæÓ×ÜÜïÉÓÚÞÙïÉäàßåÉåÙÚÑÉßÉàÙèÓÉïÙãÉáßÜÜÉÓÚÞÙïÉßäÉ×åáÓÜÜ\x97ÉïÙãäãÖÓ\x9aÕÙÛ\x99á×äÕà©â«³£ï²ÕÔÈ·±â¨ë'],
 ['꼖', 2, 120],

### analysis: Points: 147 (command 2)

This was a python bytecode reversing challenge. We are given a python 3.6 bytecode compiled file. Once decompiled we get a python file with variables as unicode characters. I thought this was some obfuscation technique and wasted some time looking for deobfuscators. Then I tried to rename the variables and try to make sense of the code. The function is later called with a list of lists. After soem renaming, we can see the function acts as an executor and the list is a list of commands. The contr

```bash
python -i 3nohtyp.pyc
Authentication token:   <REDACTED_SECRET> call last):
  File "circ.py", line 135, in 
  File "circ.py", line 45, in 䯂
KeyboardInterrupt
>>> import pdb
>>> pdb.runcall(䯂, 䯂)
/home/vn-ki/ctf/watevr/repyc/circ.py(5)䯂()
(Pdb)
```

**Expected:** ['꽺', 0, 0],
 ['꼖',
  6,
  'á×äÓâæíäàßåÉÛãåäÉÖÓÉäàÓÉÖÓåäÉÓÚÕæïèäßÙÚÉÛÓäàÙÔÉÓâæÉàÓÚÕÓÒÙæäàÉäàßåÉßåÉäàÓÉÚÓáÉ·Ôâ×ÚÕÓÔÉ³ÚÕæïèäßÙÚÉÅä×ÚÔ×æÔÉ×Úïá×ïåÉßÉÔÙÚäÉæÓ×ÜÜïÉà×âÓÉ×ÉÑÙÙÔÉâßÔÉÖãäÉßÉæÓ×ÜÜïÉÓÚÞÙïÉäàßåÉåÙÚÑÉßÉàÙèÓÉïÙãÉáßÜÜÉÓÚÞÙïÉßäÉ×åáÓÜÜ\x97ÉïÙãäãÖÓ\x9aÕÙÛ\x99á×äÕà©â«³£ï²ÕÔÈ·±â¨ë'],
 ['꼖', 2, 120],

### analysis: Points: 147 (command 3)

This was a python bytecode reversing challenge. We are given a python 3.6 bytecode compiled file. Once decompiled we get a python file with variables as unicode characters. I thought this was some obfuscation technique and wasted some time looking for deobfuscators. Then I tried to rename the variables and try to make sense of the code. The function is later called with a list of lists. After soem renaming, we can see the function acts as an executor and the list is a list of commands. The contr

```python
t = 'á×äÓâæíäàßåÉÛãåäÉÖÓÉäàÓÉÖÓåäÉÓÚÕæïèäßÙÚÉÛÓäàÙÔÉÓâæÉàÓÚÕÓÒÙæäàÉäàßåÉßåÉäàÓÉÚÓáÉ·Ôâ×ÚÕÓÔÉ³ÚÕæïèäßÙÚÉÅä×ÚÔ×æÔÉ×Úïá×ïåÉßÉÔÙÚäÉæÓ×ÜÜïÉà×âÓÉ×ÉÑÙÙÔÉâßÔÉÖãäÉßÉæÓ×ÜÜïÉÓÚÞÙïÉäàßåÉåÙÚÑÉßÉàÙèÓÉïÙãÉáßÜÜÉÓÚÞÙïÉßäÉ×åáÓÜÜ\x97ÉïÙãäãÖÓ\x9aÕÙÛ\x99á×äÕà©â«³£ï²ÕÔÈ·±â¨ë'
s = ''
for i in range(len(t)):
  s += chr((ord(t[i]) + 15)^135)
print(s)
```

**Expected:** ['꽺', 0, 0],
 ['꼖',
  6,
  'á×äÓâæíäàßåÉÛãåäÉÖÓÉäàÓÉÖÓåäÉÓÚÕæïèäßÙÚÉÛÓäàÙÔÉÓâæÉàÓÚÕÓÒÙæäàÉäàßåÉßåÉäàÓÉÚÓáÉ·Ôâ×ÚÕÓÔÉ³ÚÕæïèäßÙÚÉÅä×ÚÔ×æÔÉ×Úïá×ïåÉßÉÔÙÚäÉæÓ×ÜÜïÉà×âÓÉ×ÉÑÙÙÔÉâßÔÉÖãäÉßÉæÓ×ÜÜïÉÓÚÞÙïÉäàßåÉåÙÚÑÉßÉàÙèÓÉïÙãÉáßÜÜÉÓÚÞÙïÉßäÉ×åáÓÜÜ\x97ÉïÙãäãÖÓ\x9aÕÙÛ\x99á×äÕà©â«³£ï²ÕÔÈ·±â¨ë'],
 ['꼖', 2, 120],

## Source

- Repository: `ByteBandits/writeups`
- Path: `watevr-2019/rev/repyc/vn-ki/readme.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/watevr-2019/rev/repyc/vn-ki/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
