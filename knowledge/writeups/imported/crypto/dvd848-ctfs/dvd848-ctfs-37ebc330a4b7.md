# 1994

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18E17FC9DBC03ABF`
> Repository: Dvd848/CTFs
> Original path: 2023_GoogleCTF_BQ/1994.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/1994.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2023 GoogleCTF BQ
**Difficulty:** 

## Description

QR codes were first developed in 1994 by Masahiro Hara of Denso Wave in Japan. They were originally designed to track auto parts in manufacturing plants. However, QR codes quickly found other uses, such as storing contact information, providing links to websites, and even making payments.In the early days, QR codes were used primarily in Japan. However, they began to gain popularity in Europe and the United States in the early 2000s. This was due in part to the release of smartphones with built-in QR code readers.

## Concept

QR codes were first developed in 1994 by Masahiro Hara of Denso Wave in Japan. They were originally designed to track auto parts in manufacturing plants. However, QR codes quickly found other uses, such as storing contact information, providing links to websites, and even making payments.In the early days, QR codes were used primarily in Japan. However, they began to gain popularity in Europe and the United States in the early 2000s. This was due in part to the release of smartphones with built-in QR code readers.

## Objective

Reproduce the documented solution for 1994 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0
- Challenge 1
- Challenge 1 (command 2)
- Challenge 1 (command 3)

## Tools

curl, python, john, openssl, pycryptodome

## Phases

### analysis: Challenge 0

Inspect the boarding pass and see what you find We decode the QR code to get the flag:

```bash
┌──(user@kali)-[/media/sf_CTFs/google/1994/0]
└─$ zbarimg 1994attachment0.png
QR-Code:M1JOHN/DOE            ECTFXYZ LHRLASCTF815  210U001A0002 158>2181WK9210BCTF1906V3KQ3NA2D2A6661234567890 0CTF                    20K <REDACTED_FLAG>
scanned 1 barcode symbols from 1 images in 0.02 seconds
```

### analysis: Challenge 1

It is 13:37 in the afternoon. A cup of coffee on your table is slowly getting cold. You are frantically clicking through various flight aggregators in a desperate attempt to find last remaining plane tickets from London Heathrow to Harry Reid International Airport in Las Vegas to get to DEFCON on time. Sadly, it seems to be too late. All the available tickets are gone. After a couple of minutes of pondering you finally decide that nothing can get between you and your desire to dive into the late

Documented artifact:
M1JOHN/DOE            ECTFXYZ LHRLASCTF815  210U001A0002 158>2181WK0210BCTF1906V3KQ3NA2D2A6661234567890 0CTF                    20K <REDACTED_FLAG>

**Expected:** Date of Issue of Boarding Pass: 9210
                                210th day of a year ending in 9 (29 Jul 2019)

### analysis: Challenge 1 (command 2)

It is 13:37 in the afternoon. A cup of coffee on your table is slowly getting cold. You are frantically clicking through various flight aggregators in a desperate attempt to find last remaining plane tickets from London Heathrow to Harry Reid International Airport in Las Vegas to get to DEFCON on time. Sadly, it seems to be too late. All the available tickets are gone. After a couple of minutes of pondering you finally decide that nothing can get between you and your desire to dive into the late

```bash
┌──(user@kali)-[/media/sf_CTFs/google/1994/1]
└─$ qr "M1JOHN/DOE            ECTFXYZ LHRLASCTF815  210U001A0002 158>2181WK0210BCTF1906V3KQ3NA2D2A6661234567890 0CTF                    20K <REDACTED_FLAG>" > output.png
```

**Expected:** Date of Issue of Boarding Pass: 9210
                                210th day of a year ending in 9 (29 Jul 2019)

### analysis: Challenge 1 (command 3)

It is 13:37 in the afternoon. A cup of coffee on your table is slowly getting cold. You are frantically clicking through various flight aggregators in a desperate attempt to find last remaining plane tickets from London Heathrow to Harry Reid International Airport in Las Vegas to get to DEFCON on time. Sadly, it seems to be too late. All the available tickets are gone. After a couple of minutes of pondering you finally decide that nothing can get between you and your desire to dive into the late

```bash
┌──(user@kali)-[/media/sf_CTFs/google/1994/1]
└─$ curl -X POST -F "qrcode=@output.png" https://qrcode-basic-dot-gctf-2023.uc.r.appspot.com/upload
<REDACTED_FLAG>
```

**Expected:** Date of Issue of Boarding Pass: 9210
                                210th day of a year ending in 9 (29 Jul 2019)

### analysis: Challenge 2

It seems they've figured out your tricks and hardened their boarding passes along with the airline service. Can you still make it in time? HINT: Hm... That public key. It doesn't seem to be too long. Perhaps FactorDB or RsaCtfTool could be of help? For this challenge we got a new QR: We also got a public key: As the hint implied, RsaCtfTool can easily recover the private key: Now, it makes sense that everything after the ^ is some kind of signature. The decoder we previously used marks it as "Se

```bash
┌──(user@kali)-[/media/sf_CTFs/google/1994/2]
└─$ zbarimg 1994attachment2.png
QR-Code:M1JOHN/DOE            ECTFXYZ LHRLASCTF815  210U001A0002 158>2181WK9210BCTF1906V3KQ3NA2D2A6661234567890 0CTF                    20K <REDACTED_FLAG>^18039BD6F5EC64B90019B541CC7322D9754EF9FFF0E0E046459E94F29331139BAB412D544C2A880C4ABD57232222B1DE07A907114C99386755A136EBD9D9CE342DC
scanned 1 barcode symbols from 1 images in 0.01 seconds
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/1994/2]
└─$ python3 ~/utils/crypto/RsaCtfTool/RsaCtfTool.py --publickey key.pem --private

[*] Testing key key.pem.
[*] Performing factordb attack on key.pem.
[*] Attack success with factordb method !

Results for key.pem:

Private key :
<REDACTED_PRIVATE_KEY>
...
Type      : 1 
Length    : 80
Signature : 39BD6F5EC64B90019B541CC7322D9754EF9FFF0E0E046459E94F29331139BAB412D544C2A880C4ABD57232222B1DE07A907114C99386755A136EBD9D9CE342DC

### analysis: Challenge 2 (command 2)

It seems they've figured out your tricks and hardened their boarding passes along with the airline service. Can you still make it in time? HINT: Hm... That public key. It doesn't seem to be too long. Perhaps FactorDB or RsaCtfTool could be of help? For this challenge we got a new QR: We also got a public key: As the hint implied, RsaCtfTool can easily recover the private key: Now, it makes sense that everything after the ^ is some kind of signature. The decoder we previously used marks it as "Se

```bash
┌──(user@kali)-[/media/sf_CTFs/google/1994/2]
└─$ cat key.pem
-----BEGIN PUBLIC KEY-----
MFowDQYJKoZIhvcNAQEBBQADSQAwRgJBALd7JXBhaBQxslqgLAwCpY/RqJWD4QS3
NJVSf59InvjVr8huPnviWOFn64N1r+DAcP0ss8WcOSfC3JeKC+emAlkCAQM=
-----END PUBLIC KEY-----
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/1994/2]
└─$ python3 ~/utils/crypto/RsaCtfTool/RsaCtfTool.py --publickey key.pem --private

[*] Testing key key.pem.
[*] Performing factordb attack on key.pem.
[*] Attack success with factordb method !

Results for key.pem:

Private key :
<REDACTED_PRIVATE_KEY>
...
Type      : 1 
Length    : 80
Signature : 39BD6F5EC64B90019B541CC7322D9754EF9FFF0E0E046459E94F29331139BAB412D544C2A880C4ABD57232222B1DE07A907114C99386755A136EBD9D9CE342DC

### analysis: Challenge 2 (command 3)

It seems they've figured out your tricks and hardened their boarding passes along with the airline service. Can you still make it in time? HINT: Hm... That public key. It doesn't seem to be too long. Perhaps FactorDB or RsaCtfTool could be of help? For this challenge we got a new QR: We also got a public key: As the hint implied, RsaCtfTool can easily recover the private key: Now, it makes sense that everything after the ^ is some kind of signature. The decoder we previously used marks it as "Se

```javascript
import { decode , encode } from "bcbp";

let output = decode(
  "M1JOHN/DOE            ECTFXYZ LHRLASCTF815  210U001A0002 158>2181WK9210BCTF1906V3KQ3NA2D2A6661234567890 0CTF                    20K <REDACTED_FLAG>^18039BD6F5EC64B90019B541CC7322D9754EF9FFF0E0E046459E94F29331139BAB412D544C2A880C4ABD57232222B1DE07A907114C99386755A136EBD9D9CE342DC"
);

console.log(output);
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/1994/2]
└─$ python3 ~/utils/crypto/RsaCtfTool/RsaCtfTool.py --publickey key.pem --private

[*] Testing key key.pem.
[*] Performing factordb attack on key.pem.
[*] Attack success with factordb method !

Results for key.pem:

Private key :
<REDACTED_PRIVATE_KEY>
...
Type      : 1 
Length    : 80
Signature : 39BD6F5EC64B90019B541CC7322D9754EF9FFF0E0E046459E94F29331139BAB412D544C2A880C4ABD57232222B1DE07A907114C99386755A136EBD9D9CE342DC

## Source

- Repository: `Dvd848/CTFs`
- Path: `2023_GoogleCTF_BQ/1994.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/1994.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
