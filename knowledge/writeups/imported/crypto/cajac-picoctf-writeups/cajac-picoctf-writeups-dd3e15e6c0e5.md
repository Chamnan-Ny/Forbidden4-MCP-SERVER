# substitution0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D56503A5A07422CB`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2022/Cryptography/substitution0.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/substitution0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/307 The message we were given looks like this The description conveniently tells as that the first line is a decryption key. So 'Q' decrypts to 'A', 'W' to 'B', etc. Then we have a body of text, large enough for us to use letter frequency analysis should we need to. And at the last line we have what looks like our encrypted flag. There probably are more ways to solve this challenge, but here are two solutions.

## Concept

Challenge link: https://learn.cylabacademy.org/library/307 The message we were given looks like this The description conveniently tells as that the first line is a decryption key. So 'Q' decrypts to 'A', 'W' to 'B', etc. Then we have a body of text, large enough for us to use letter frequency analysis should we need to. And at the last line we have what looks like our encrypted flag. There probably are more ways to solve this challenge, but here are two solutions.

## Objective

Reproduce the documented solution for substitution0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Python solution
- Python solution (command 2)

## Tools

python

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/307 The message we were given looks like this The description conveniently tells as that the first line is a decryption key. So 'Q' decrypts to 'A', 'W' to 'B', etc. Then we have a body of text, large enough for us to use letter frequency analysis should we need to. And at the last line we have what looks like our encrypted flag. There probably are more ways to solve this challenge, but here are two solutions.

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2022, Cryptography, Substitution
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: WILL HONG

Description:
A message has come in but it seems to be all scrambled. Luckily it seems to have the key at the beginning. 
Can you crack this substitution cipher?

Download the message here.

Hints:
1. Try a frequency attack. An online tool might help.
...
QWITJSYHXCNDFERMUKGOPVALBZ 

Hjkjpmre Djykqet qkrgj, axoh q ykqvj qet goqojdb qxk, qet wkrpyho fj ohj wjjodj
skrf q ydqgg iqgj xe ahxih xo aqg jeidrgjt. Xo aqg q wjqpoxspd giqkqwqjpg, qet, qo
ohqo oxfj, penerae or eqopkqdxgog—rs irpkgj q ykjqo mkxzj xe q gixjeoxsxi mrxeo
rs vxja. Ohjkj ajkj oar krpet wdqin gmrog ejqk rej jlokjfxob rs ohj wqin, qet q
drey rej ejqk ohj rohjk. Ohj giqdjg ajkj jlijjtxeydb hqkt qet ydrggb, axoh qdd ohj
qmmjqkqeij rs wpkexghjt yrdt. Ohj ajxyho rs ohj xegjio aqg vjkb kjfqknqwdj, qet,
oqnxey qdd ohxeyg xeor iregxtjkqoxre, X irpdt hqktdb wdqfj Cpmxojk srk hxg rmxexre
kjgmjioxey xo.

Ohj sdqy xg: <REDACTED_FLAG>

### exploitation: Python solution

Alternatively, we can write a small Python script to solve this. There is no need to use frequency analysis or brute force since we have the key. Let's create a script called solve.py Then make the script executable and run it For additional information, please see the references below.

```python
#!/usr/bin/python
# -*- coding: latin-1 -*-

import string

encrypted_msg = """Hjkjpmre Djykqet qkrgj, axoh q ykqvj qet goqojdb qxk, qet wkrpyho fj ohj wjjodj
skrf q ydqgg iqgj xe ahxih xo aqg jeidrgjt. Xo aqg q wjqpoxspd giqkqwqjpg, qet, qo
ohqo oxfj, penerae or eqopkqdxgog—rs irpkgj q ykjqo mkxzj xe q gixjeoxsxi mrxeo
rs vxja. Ohjkj ajkj oar krpet wdqin gmrog ejqk rej jlokjfxob rs ohj wqin, qet q
drey rej ejqk ohj rohjk. Ohj giqdjg ajkj jlijjtxeydb hqkt qet ydrggb, axoh qdd ohj
qmmjqkqeij rs wpkexghjt yrdt. Ohj ajxyho rs ohj xegjio aqg vjkb kjfqknqwdj, qet,
oqnxey qdd ohxeyg xeor iregxtjkqoxre, X irpdt hqktdb wdqfj Cpmxojk srk hxg rmxexre
kjgmjioxey xo.

Ohj sdqy xg: <REDACTED_FLAG>"""

key = "QWITJSYHXCNDFERMUKGOPVALBZ"
alphabet = string.ascii_uppercase

decrypted_msg = ""
for c in encrypted_msg:
    if c.isupper():
        decrypted_msg += alphabet[key.index(c)]
    elif c.islower():
        decrypted_msg += alphabet[key.index(c.upper())].lower()
    else:
        decrypted_msg += c

print(decrypted_msg)
```

### exploitation: Python solution (command 2)

Alternatively, we can write a small Python script to solve this. There is no need to use frequency analysis or brute force since we have the key. Let's create a script called solve.py Then make the script executable and run it For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Substitution0]
└─$ chmod +x solve.py

┌──(kali㉿kali)-[/picoCTF/picoCTF_2022/Cryptography/Substitution0]
└─$ ./solve.py
Hereupon Legrand arose, with a grave and stately air, and brought me the beetle
from a glass case in which it was enclosed. It was a beautiful scarabaeus, and, at
that time, unknown to naturalistsof course a great prize in a scientific point
of view. There were two round black spots near one extremity of the back, and a
long one near the other. The scales were exceedingly hard and glossy, with all the
appearance of burnished gold. The weight of the insect was very remarkable, and,
taking all things into consideration, I could hardly blame Jupiter for his opinion
respecting it.

The flag is: <REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2022/Cryptography/substitution0.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2022/Cryptography/substitution0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
