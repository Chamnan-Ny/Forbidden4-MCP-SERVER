# Unauthorized

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80D50F166F52D733`
> Repository: Dvd848/CTFs
> Original path: 2022_H4CK1NG_G00GL3/e03c03.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e03c03.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2022 H 4 CK 1 NG G 00 GL 3
**Difficulty:** 

## Description

This corgi made a mess, clean it up. Hint: Maybe support can help debug the subscriber problem? An APK file and a QR code were attached.

## Concept

This corgi made a mess, clean it up. Hint: Maybe support can help debug the subscriber problem? An APK file and a QR code were attached.

## Objective

Reproduce the documented solution for Unauthorized and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, strings, file, dig, jadx

## Phases

### exploitation: Solution

Let's start from the QR code: We get a URL containing some base64 string, and visiting it doesn't really give anything ("You found a Corgi Code™️! Use the app to discover the cute corgi living at this link!"). Let's decode the base64 string: It's another URL. We try to access it and get blocked: So, on the the APK. We can disassemble it with jadx (or browse it with jadx-gui): Browsing around, we find the interesting stuff under sources\google\h4ck1ng\secretcorgis: We have a QR code, so let's see

```bash
┌──(user@kali)-[/media/…/h4ck1ng.google/EP003/Challenge_03/a]
└─$ zbarimg QR-Code.png
QR-Code:https://corgis-web.h4ck.ctfcompetition.com/aHR0cHM6Ly9jb3JnaXMtd2ViLmg0Y2suY3RmY29tcGV0aXRpb24uY29tL2NvcmdpP0RPQ0lEPWZsYWcmX21hYz1kZWQwOWZmMTUyOGYyOTgwMGIxZTczM2U2MjA4ZWEzNjI2NjZiOWVlYjVmNDBjMjY0ZmM1ZmIxOWRhYTM2OTM5
scanned 1 barcode symbols from 1 images in 0.07 seconds
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP003/Challenge_03]
└─$ python3 solve.py
[-] Signing 'X-DOCUMENT-ID=flag,X-REQUEST-NONCE=25966b06a6d2c9195609fc6a5642a13fdeed98e78bef8d42b772cf4e3ed20fbf,X-TIMESTAMP=1665941119,X-USER-SUBSCRIBED=true'

[-] URL: https://corgis-web.h4ck.ctfcompetition.com/corgi?_mac=994224e088d5f14eedfa95970ce86c3547e4041cbceb110368b1f4107afe5e7b

[-] Headers: {'X-Auth-MAC': '994224e088d5f14eedfa95970ce86c3547e4041cbceb110368b1f4107afe5e7b', 'X-Document-ID': 'flag', 'X-Request-Nonce': '25966b06a6d2c9195609fc6a5642a13fdeed98e78bef8d42b772cf4e3ed20fbf', 'X-Timestamp': '1665941119', 'X-User-Subscribed': 'true'}

[-] Response: {"subscriberOnly":true,"text":"Secret message","title":"Secret flag data","url":"https://h4ck1ng.google/solve/c0rg15_4nd_th3ir_s3cr3ts_4r3_cu73"}

### exploitation: Solution (command 2)

Let's start from the QR code: We get a URL containing some base64 string, and visiting it doesn't really give anything ("You found a Corgi Code™️! Use the app to discover the cute corgi living at this link!"). Let's decode the base64 string: It's another URL. We try to access it and get blocked: So, on the the APK. We can disassemble it with jadx (or browse it with jadx-gui): Browsing around, we find the interesting stuff under sources\google\h4ck1ng\secretcorgis: We have a QR code, so let's see

```bash
┌──(user@kali)-[/media/…/h4ck1ng.google/EP003/Challenge_03/a]
└─$ echo aHR0cHM6Ly9jb3JnaXMtd2ViLmg0Y2suY3RmY29tcGV0aXRpb24uY29tL2NvcmdpP0RPQ0lEPWZsYWcmX21hYz1kZWQwOWZmMTUyOGYyOTgwMGIxZTczM2U2MjA4ZWEzNjI2NjZiOWVlYjVmNDBjMjY0ZmM1ZmIxOWRhYTM2OTM5 | base64 -d
https://corgis-web.h4ck.ctfcompetition.com/corgi?DOCID=flag&_mac=ded09ff1528f29800b1e733e6208ea362666b9eeb5f40c264fc5fb19daa36939
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP003/Challenge_03]
└─$ python3 solve.py
[-] Signing 'X-DOCUMENT-ID=flag,X-REQUEST-NONCE=25966b06a6d2c9195609fc6a5642a13fdeed98e78bef8d42b772cf4e3ed20fbf,X-TIMESTAMP=1665941119,X-USER-SUBSCRIBED=true'

[-] URL: https://corgis-web.h4ck.ctfcompetition.com/corgi?_mac=994224e088d5f14eedfa95970ce86c3547e4041cbceb110368b1f4107afe5e7b

[-] Headers: {'X-Auth-MAC': '994224e088d5f14eedfa95970ce86c3547e4041cbceb110368b1f4107afe5e7b', 'X-Document-ID': 'flag', 'X-Request-Nonce': '25966b06a6d2c9195609fc6a5642a13fdeed98e78bef8d42b772cf4e3ed20fbf', 'X-Timestamp': '1665941119', 'X-User-Subscribed': 'true'}

[-] Response: {"subscriberOnly":true,"text":"Secret message","title":"Secret flag data","url":"https://h4ck1ng.google/solve/c0rg15_4nd_th3ir_s3cr3ts_4r3_cu73"}

### exploitation: Solution (command 3)

Let's start from the QR code: We get a URL containing some base64 string, and visiting it doesn't really give anything ("You found a Corgi Code™️! Use the app to discover the cute corgi living at this link!"). Let's decode the base64 string: It's another URL. We try to access it and get blocked: So, on the the APK. We can disassemble it with jadx (or browse it with jadx-gui): Browsing around, we find the interesting stuff under sources\google\h4ck1ng\secretcorgis: We have a QR code, so let's see

```bash
┌──(user@kali)-[/media/…/h4ck1ng.google/EP003/Challenge_03/a]
└─$ curl "https://corgis-web.h4ck.ctfcompetition.com/corgi?DOCID=flag&_mac=ded09ff1528f29800b1e733e6208ea362666b9eeb5f40c264fc5fb19daa36939"

html

401 Unauthorized

The server could not verify that you are authorized to access the URL requested. You either supplied the wrong credentials (e.g. a bad password), or your browser doesn't understand how to supply the credentials required.
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP003/Challenge_03]
└─$ python3 solve.py
[-] Signing 'X-DOCUMENT-ID=flag,X-REQUEST-NONCE=25966b06a6d2c9195609fc6a5642a13fdeed98e78bef8d42b772cf4e3ed20fbf,X-TIMESTAMP=1665941119,X-USER-SUBSCRIBED=true'

[-] URL: https://corgis-web.h4ck.ctfcompetition.com/corgi?_mac=994224e088d5f14eedfa95970ce86c3547e4041cbceb110368b1f4107afe5e7b

[-] Headers: {'X-Auth-MAC': '994224e088d5f14eedfa95970ce86c3547e4041cbceb110368b1f4107afe5e7b', 'X-Document-ID': 'flag', 'X-Request-Nonce': '25966b06a6d2c9195609fc6a5642a13fdeed98e78bef8d42b772cf4e3ed20fbf', 'X-Timestamp': '1665941119', 'X-User-Subscribed': 'true'}

[-] Response: {"subscriberOnly":true,"text":"Secret message","title":"Secret flag data","url":"https://h4ck1ng.google/solve/c0rg15_4nd_th3ir_s3cr3ts_4r3_cu73"}

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_H4CK1NG_G00GL3/e03c03.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e03c03.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
