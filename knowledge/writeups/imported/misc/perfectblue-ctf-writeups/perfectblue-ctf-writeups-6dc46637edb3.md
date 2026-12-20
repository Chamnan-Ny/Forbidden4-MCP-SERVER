# misc01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-814F6A01049751F6`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/whitehat-grandprix-2018/misc01.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/misc01.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2018
**Difficulty:** 

## Description

misc01 writeup =============== we are given an iso Hacker.iso. Mounting it, and grepping for flag, we find one file in particular stands out: It seems that this email has a pgp encrypted image attached to it. We need to find the pgp key. After some quick exploring, in /etc/mail we find PRIVATE.ASC, which is his private key. Great, now we just need the passphrase! This part actually stumped us. We looked around and found a weird facebook bot, so we used the password from that to no avail. We also decompiled the ENCRYPT.PYC file and used the password_enc as the password, but that didn't work either. Then I went to sleep. After I woke up the next day, we tried some more things, until I went back to the encrypt.py file. Then I realized a few things and felt stupid: 1. password_enc itself is not used at all in the program 2. password_enc is base64 data, and the program outputs base64 data I t

## Concept

misc01 writeup =============== we are given an iso Hacker.iso. Mounting it, and grepping for flag, we find one file in particular stands out: It seems that this email has a pgp encrypted image attached to it. We need to find the pgp key. After some quick exploring, in /etc/mail we find PRIVATE.ASC, which is his private key. Great, now we just need the passphrase! This part actually stumped us. We looked around and found a weird facebook bot, so we used the password from that to no avail. We also decompiled the ENCRYPT.PYC file and used the password_enc as the password, but that didn't work either. Then I went to sleep. After I woke up the next day, we tried some more things, until I went back to the encrypt.py file. Then I realized a few things and felt stupid: 1. password_enc itself is not used at all in the program 2. password_enc is base64 data, and the program outputs base64 data I t

## Objective

Reproduce the documented solution for misc01 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
#Embedded file name: ./encrypt.py
import struct
import sys
import base64
password_enc = 'JTd1XyoIbmc3PWhpOjhfVhsIbmcAAAAA'
if len(sys.argv) != 2:
    print 'Usage: %s data' % sys.argv[0]
    exit(0)
data = sys.argv[1]
padding = 4 - len(data) % 4
if padding != 0:
    data = data + '\x00' * padding
result = []
blocks = struct.unpack('I' * (len(data) / 4), data)
for block in blocks:
    result += [block ^ block >> 16]

output = ''
for block in result:
    output += struct.pack('I', block)

print base64.b64encode(output)
+++ okay decompyling ENCRYPT.PYC 
# decompiled 1 files: 1 okay, 0 failed, 0 verify failed
# 2018.08.17 22:49:27 EDT
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
>>> data2 = 'JTd1XyoIbmc3PWhpOjhfVhsIbmcAAAAA'.decode('base64')
>>> data2
'%7u_*\x08ng7=hi:8_V\x1b\x08ng\x00\x00\x00\x00'
>>> struct.unpack('I' * (len(data2) / 4), data2)
(1601517349, 1735264298, 1768439095, 1449080890, 1735264283, 0)

>>> for a in range(1601500000,1601600000):
	if (a^a>>16)==1601517349:
		print a

		
1601529936
		
>>> for a in range(1734064298,1736464298):
	if (a^a>>16)==1735264298:
		print a

		
1735290692
>>> for a in range(1754064298,1776464298):
	if (a^a>>16)==1768439095:
		print a

		
1768445023
>>> for a in range(1448080890,1449980890):
	if (a^a>>16)==1449080890:
		print a

		
1449094757
>>> for a in range(1725264283,1745264283):
	if (a^a>>16)==1735264283:
		print a

		
1735290741
>>> blocks = [1601529936, 1735290692, 1768445023, 1449094757, 1735290741, 0]
>>> output = ''
>>> for block in blocks:
	output += struct.pack('I', block)

	
>>> output
'Phu_Dong_Thien_Vuong\x00\x00\x00\x00'
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
While the sixth Hung Vuong Dynasty, our country, then called Van Lang was under the menace of the An , situated in the North of Vietnam’s borders.
Hung Vuong King was very worried and assembled his court to prepare a plan of defense for the country. A mandarin of the civil service reminded the King that the original founding King of the country, Lac Long Quan  had instructed that if the country were ever to face danger, it should pray for his help.
In that situation, the King then invoked the spirit of the founding King.
Three days later, a very old man appeared in the midst of a storm and said that he was Lac Long Quan himself. He prophesied that in three years the An from the North would try to invade the country; he advised that the King should send messengers all over the country to seek help from talented people, and that thereafter a general sent from heaven would come to save the country.
Event though three years later, indeed came the tempestuous foreign armies trying to take over the Southern Kingdom. At the capital city of Phong Chau, King Hung Vuong still remembered the instruction from Lac Long Quan.
However Even earlier than, at the village of Phu Dong, County of Vo Ni

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/whitehat-grandprix-2018/misc01.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/misc01.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
