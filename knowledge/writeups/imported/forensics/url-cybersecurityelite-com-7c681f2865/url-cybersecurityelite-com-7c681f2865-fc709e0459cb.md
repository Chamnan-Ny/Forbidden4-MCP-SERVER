# LYKNCTF 2026 Forensics Writeup: 4 Challenges Solved

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4EFABB7751AC1F60`
> Repository: url/cybersecurityelite-com-7c681f2865
> Original path: https://cybersecurityelite.com/ctf-writeups/lyknctf-2026-forensics-writeup/
> Source: https://cybersecurityelite.com/ctf-writeups/lyknctf-2026-forensics-writeup/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Lyknctf 2026 Forensics Writeup.html
**Difficulty:** 

## Description

LYKNCTF 2026 Forensics writeup with step-by-step solutions for four challenges. July 11, 2026 · 22 min · 4512 words · CyberSecurity Elite Team Suggest changes Table of Contents LYKNCTF 2026’s forensics track is small but well-shaped, and this CyberSecurity Elite writeup walks all four solves — challenges that cover the whole spectrum of file-format triage, from PNG chunk parsing and repeating-key XOR through steganographic LSB extraction and polyglot ZIP appending to a real on-chain USDT trace on TRON that ends at an OFAC-sanctioned wallet before landing in a Bitget hot wallet. Each challenge deliberately ships a decoy layer (an EXIF cover story, an IEND trailer with a fake “password hint,” a .png extension that lies about the container format, a suggestive first hop) that looks like the answer if you stop reading too early. This writeup walks all four forensics solves in the order they

## Concept

LYKNCTF 2026 Forensics writeup with step-by-step solutions for four challenges. July 11, 2026 · 22 min · 4512 words · CyberSecurity Elite Team Suggest changes Table of Contents LYKNCTF 2026’s forensics track is small but well-shaped, and this CyberSecurity Elite writeup walks all four solves — challenges that cover the whole spectrum of file-format triage, from PNG chunk parsing and repeating-key XOR through steganographic LSB extraction and polyglot ZIP appending to a real on-chain USDT trace on TRON that ends at an OFAC-sanctioned wallet before landing in a Bitget hot wallet. Each challenge deliberately ships a decoy layer (an EXIF cover story, an IEND trailer with a fake “password hint,” a .png extension that lies about the container format, a suggestive first hop) that looks like the answer if you stop reading too early. This writeup walks all four forensics solves in the order they

## Objective

Reproduce the documented solution for LYKNCTF 2026 Forensics Writeup: 4 Challenges Solved and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Walk the PNG chunks
- Step 3 — Read the ciphertext structure
- Step 4 — Known-plaintext attack
- Step 2 — Recognise the post-IEND trailer as decoy

## Tools

curl, python, strings, file, binwalk

## Phases

### analysis: Step 1 — Walk the PNG chunks

The pixels are visually inert (no LSB static, no obvious watermark, no compression artifacts). Two chunks stand out from a struct-based walk: Two unusual things: an eXIf chunk on a PNG (PNGs pick up EXIF far less often than JPEGs), and a Description tEXt whose payload is 90-character hex.

Documented artifact:
IHDR  at 0x0008    13 bytes

eXIf  at 0x0021   322 bytes   ← EXIF on a PNG is unusual

tEXt  at 0x016f   110 bytes   ← Description = long hex string

iCCP  at 0x01e9   354 bytes

...

IDAT ×6 ...

IEND

### analysis: Step 3 — Read the ciphertext structure

The Description tEXt payload (after stripping the Description\x00 key) decodes from hex to 49 bytes: Two structural observations kick the door in: Length is 49 bytes, exactly <REDACTED_FLAG> (1). This is likely the raw flag, encrypted 1-for-1. 0x7e at offsets 0x10, 0x18, 0x20, 0x28, every 8 bytes from offset 16 onward. Not a coincidence: this is a repeating-key XOR with an 8-byte period, and the plaintext at those positions is the same character (a space or an underscore, most li

Documented artifact:
00: 6d 14 16 68 42 b6 ec b6

08: 76 22 28 4a 65 bd e8 a8

10: 7e 03 34 45 64 bd e3 ab

18: 7e 1e 32 4b 64 8d c4 a8

20: 7e 0a 2f 49 76 bd ff bd

28: 7e 02 33 43 5e a6 cb b4

30: 5c

### exploitation: Step 4 — Known-plaintext attack

If the key is 8 bytes and the plaintext starts with LYKNCTF{, the key drops out for free: The key 21 4d 5d 26 01 e2 aa cd starts with !M]& and then goes non-printable, which is why searching for a “password-shaped” key earlier turned up nothing. Repeated 0x7e in the ciphertext at offsets 16, 24, 32, 40 corresponds to _ (0x5f) in the plaintext at those positions (the word separators in Would_Be_Nice_If_Someone_Grow_Up_One_Day), because 0x5f XOR 0x21 = 0x7e. Self-consistent. Per-challenge README +

```python
ct
 
=
 
bytes
.
fromhex
(

    
"6d14166842b6ecb67622284a65bde8a8"

    
"7e03344564bde3ab7e1e324b648dc4a8"

    
"7e0a2f4976bdffbd7e0233435ea6cbb4"

    
"5c"

)

prefix
 
=
 
b
"<REDACTED_FLAG>"

key
 
=
 
bytes
(
c
 
^
 
p
 
for
 
c
,
 
p
 
in
 
zip
(
ct
[:
8
],
 
prefix
))

# key = 21 4d 5d 26 01 e2 aa cd

pt
 
=
 
bytes
(
ct
[
i
]
 
^
 
key
[
i
 
%
 
8
]
 
for
 
i
 
in
 
range
(
len
(
ct
)))

print
(
pt
.
decode
(
"ascii"
))

# <REDACTED_FLAG>
```

### analysis: Step 2 — Recognise the post-IEND trailer as decoy

Sixty-nine bytes appear after the IEND chunk: That’s the whole trailer. There’s no HIDDEN_DATA_END, and there’s no ciphertext after HIDDEN_DATA_START; just the “password hint.” The trailer is staging a puzzle (“figure out the score, that’s the password to decrypt the blob”) that doesn’t exist because there is no blob. Any solver who chases the “figure out the password” thread burns time on a non-existent decryption step.

Documented artifact:
HIDDEN_DATA_STARTPassword hint: What was the final score? Format: X-Y

### exfiltration: Step 3 — Extract red-channel LSB

The reflex for “hidden in the red channel” is to pull the low bit of each red byte and pack into bytes. At 512×640 the red channel has 327 680 bits available, plenty for a flag: The flag is the first 30 bytes of the stream. Everything after byte 30 is the natural noise in the un-modified red-channel LSBs; the author only wrote the flag string and left the rest of the image alone.

```python
from
 
PIL
 
import
 
Image

import
 
numpy
 
as
 
np

arr
 
=
 
np
.
array
(
Image
.
open
(
"worldcup1_challenge.png"
)
.
convert
(
"RGB"
))

bits
 
=
 
(
arr
[:,
 
:,
 
0
]
.
flatten
()
 
&
 
1
)
               
# red-channel LSBs

# Pack MSB-first (most common convention for hand-written LSB stego).

first_bytes
 
=
 
bytes
(

    
int
(
""
.
join
(
str
(
b
)
 
for
 
b
 
in
 
bits
[
i
:
i
 
+
 
8
]),
 
2
)

    
for
 
i
 
in
 
range
(
0
,
 
30
 
*
 
8
,
 
8
)

)

print
(
first_bytes
.
decode
())

# <REDACTED_FLAG>
```

### analysis: Step 1 — Identify the real container

Extension lies. The file is JPEG. Every downstream tool that keys on extension (image viewers, browsers, PNG chunk parsers) reads this correctly as JPEG at the byte level while displaying it under a name that suggests PNG.

```bash
file worldcup2_challenge.png

worldcup2_challenge.png: JPEG image data, JFIF standard 1.01, ..., 1536x2048
```

### analysis: Step 2 — Read the tail

An xxd of the last 200 bytes shows: Three tells stack. FFD9 is JPEG EOI, so anything after it is not part of the image. PK\x03\x04 two bytes later is a ZIP local file header. PK\x05\x06 a hundred bytes further is the ZIP End-of-Central-Directory signature. The trailing plaintext Check the file structure is the intended solver nudge.

Documented artifact:
0004 53de  ... 1f ff d9         ; JPEG stream ends (FFD9)

0004 53e4  50 4b 03 04           ; ZIP local file header (PK\x03\x04)

                                  ;   flag_hidden.txt, 27 bytes stored

0004 5451  50 4b 05 06           ; ZIP End-of-Central-Directory (PK\x05\x06)

0004 54a1  RESPECT_TO_CABO_VERDE

0004 54c6  The warriors fought bravely

0004 54f1  Check the file structure

**Expected:** shows: Three tells stack.

### exfiltration: Step 3 — Extract without carving

ZIP’s EOCD locates itself by scanning backward from EOF for the signature PK\x05\x06, then follows offsets recorded in that record to find the central directory and local file headers. The scan doesn’t care about anything preceding the ZIP; it starts at the file’s end and works backward. So: binwalk -e works identically. Carving from the PK\x03\x04 offset and piping into funzip also works: Per-challenge README + one-line extractor: forensics/worldcup2. The trick is old but reliable: any file for

```bash
unzip -p worldcup2_challenge.png flag_hidden.txt

<REDACTED_FLAG>
```

### exfiltration: Step 3 — Extract without carving (command 2)

ZIP’s EOCD locates itself by scanning backward from EOF for the signature PK\x05\x06, then follows offsets recorded in that record to find the central directory and local file headers. The scan doesn’t care about anything preceding the ZIP; it starts at the file’s end and works backward. So: binwalk -e works identically. Carving from the PK\x03\x04 offset and piping into funzip also works: Per-challenge README + one-line extractor: forensics/worldcup2. The trick is old but reliable: any file for

Documented artifact:
$ tail -c +$((0x453e4 + 1)) worldcup2_challenge.png | funzip

<REDACTED_FLAG>

### analysis: Step 1 — Identify the chain

The starting hash is 64 hex characters, which could be Ethereum, TRON, BSC, or any of a dozen other chains. Trying TronGrid’s transaction-info endpoint returns immediately: TRON, TRC-20 USDT, 2 700 USDT sent on 2025-02-27 13:04 UTC. The two addresses are the first hop’s parties.

```bash
curl -s "https://apilist.tronscanapi.com/api/transaction-info?hash=d4500023..." | jq .

{

  "trc20TransferInfo": [{

    "symbol":"USDT",

    "contract_address":"TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t",

    "from_address":"TXk7Dor9GeRRpR5hbCGd4rBieM21v4BcwX",

    "to_address":"TNmRfnSUXZoWWzxcDDbf95eGQYXt1mJDt8",

    "amount_str":"2700000000"

  }],

  "timestamp": 1740661449000,

  ...

}
```

**Expected:** returns immediately: TRON, TRC-20 USDT, 2 700 USDT sent on 2025-02-27 13:04 UTC.

### analysis: Step 3 — Screen every wallet against OFAC SDN

OFAC publishes the SDN list as XML directly from Treasury: The hit is on hop 1’s recipient. The SDN entry: FUNNULL TECHNOLOGY INC is a Filipino CDN operator designated by OFAC on 2025-05-29 as the CDN backbone behind tens of thousands of “pig-butchering” (romance-crypto-scam) domains, under the CYBER3 program. The challenge’s mention of an “online scam operation” resolves exactly to this designation.

Documented artifact:
$
 
curl
 
-
o
 
sdn
.
xml
 
https
:
//
www
.
treasury
.
gov
/
ofac
/
downloads
/
sdn
.
xml

$
 
grep
 
-
c
 
TNmRfnSUXZoWWzxcDDbf95eGQYXt1mJDt8
 
sdn
.
xml

1

### analysis: Step 3 — Screen every wallet against OFAC SDN (command 2)

OFAC publishes the SDN list as XML directly from Treasury: The hit is on hop 1’s recipient. The SDN entry: FUNNULL TECHNOLOGY INC is a Filipino CDN operator designated by OFAC on 2025-05-29 as the CDN backbone behind tens of thousands of “pig-butchering” (romance-crypto-scam) domains, under the CYBER3 program. The challenge’s mention of an “online scam operation” resolves exactly to this designation.

Documented artifact:

  

FUNNULL TECHNOLOGY INC

  

Entity

  

CYBER3

  

    

Digital Currency Address - TRX

        

TNmRfnSUXZoWWzxcDDbf95eGQYXt1mJDt8

  

  

    

FUNNULL

    

FANG NENG CDN

## Source

- Repository: `url/cybersecurityelite-com-7c681f2865`
- Path: `https://cybersecurityelite.com/ctf-writeups/lyknctf-2026-forensics-writeup/`
- Commit: ``
- URL: https://cybersecurityelite.com/ctf-writeups/lyknctf-2026-forensics-writeup/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
