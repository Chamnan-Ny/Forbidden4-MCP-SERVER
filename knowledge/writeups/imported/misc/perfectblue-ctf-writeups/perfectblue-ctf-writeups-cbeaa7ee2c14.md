# whitehat grandprix 2020

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2BB5D5BAB2159F1`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/whitehat-grandprix-2020/blockchain/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/blockchain/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020
**Difficulty:** 

## Description

WhiteHat 2020 Quals: Blockchain =============================== We're given 2 private keys: <REDACTED_HASH>.pem, <REDACTED_HASH>.pem. We can extract the modulus and private exponent using RsaCTFTool: If we take the GCD of both the modulus, we see that they have a common factor, which means we can factor them and generate the private key. Using, this we can decrypt the messages in the json blocks that we are given. Using, the password, we can decrypt the flag.zip, which gives us a flag.txt which contains a base64 string. On decoding the base64 string, we get a PNG file containing a QR code. On decoding the QR code, we get the flag

## Concept

WhiteHat 2020 Quals: Blockchain =============================== We're given 2 private keys: <REDACTED_HASH>.pem, <REDACTED_HASH>.pem. We can extract the modulus and private exponent using RsaCTFTool: If we take the GCD of both the modulus, we see that they have a common factor, which means we can factor them and generate the private key. Using, this we can decrypt the messages in the json blocks that we are given. Using, the password, we can decrypt the flag.zip, which gives us a flag.txt which contains a base64 string. On decoding the base64 string, we get a PNG file containing a QR code. On decoding the QR code, we get the flag

## Objective

Reproduce the documented solution for whitehat grandprix 2020 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python ~/hack/RsaCtfTool/RsaCtfTool.py --dumpkey --key 34a7370734caff5d129ad355f78f3ccf.pem
[*] n: 3933301738623482824438423527443174024034903340575254516502107781450241559896803239143883018509648345485361873725629555553640770848086782431505505692289
[*] e: 65537
python ~/hack/RsaCtfTool/RsaCtfTool.py --dumpkey --key 8a95963d7bedd2b81ad09cd1838c7a4d.pem
[*] n: 1057400219548831590862498475261646567798980178278784386310020560367089188125453414566736447119699796555751827787628247382978018443997557989020536943983
[*] e: 65537
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
>>> gcd(n1, n2)
1091951834898382993408357240646061116416467734213916798265279491274843400183L
>>> p = gcd(n1, n2)
>>> q1 = n1/p
>>> q2 = n2/p
>>> d1 = invert(65537, (p-1)*(q1-1))
>>> d2 = invert(65537, (p-1)*(q2-1))

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
>>> long_to_bytes(pow(864826346328927043007924641380681736981324987926997370887020532699182309378599192043216478265476219278213123962074508284028662403643532629433329761492, d1, n1))
'Do you understand the blockchain?'
>>> long_to_bytes(pow(259242051785557714557594066190019826465030870294179284671916925100489488841761299528416294893049464518482888070747927907550583942630013791833474340284, d2, n2))
'Password using open flag.zip'
>>> long_to_bytes(pow(3467074671076858427887425157777463145087476633275513864943463990703623032280801013924306443879332057123214793127862390154827554625137418534583896303616, d1, n1))
'flag in flag.txt'
>>> long_to_bytes(pow(260259490441096686614518844301454718739843509738983969165420676005404297357230613482141235832583253831691051931351295653801889428212969414301414329852, d2, n2))
'Password = <REDACTED_SECRET>'
>>> long_to_bytes(pow(1535086324597057729311343510271769159442400498252787851926410538373297030193590329732950032623600137243772129943527400615893561445637150940979108765230, d1, n1))
"Password1:'irVOwoJR7d'"
>>> long_to_bytes(pow(182842058942028668693782090218012558408325328016978308589264490683273716484502724907545336344750909005728737352410277713521976130375761311818569486299, d2, n2))
"Password2:'D@V!4P##Ij'"
>>>
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/whitehat-grandprix-2020/blockchain/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/blockchain/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
