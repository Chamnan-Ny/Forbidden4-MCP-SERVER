# 28. thread.sock

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AD0A0BD30108926`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 28_thread.sock/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/28_thread.sock/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

Your journey into Daedalus' ex-sanctuary didn't lead to any information about his potential whereabouts. However, you do find a series of chambers which seem different from the rest. You decide to investigate. There are three chambers. The first two are not the real challenge. However, the third will test your mettle. That is if you do manage to reach it.

## Concept

Your journey into Daedalus' ex-sanctuary didn't lead to any information about his potential whereabouts. However, you do find a series of chambers which seem different from the rest. You decide to investigate. There are three chambers. The first two are not the real challenge. However, the third will test your mettle. That is if you do manage to reach it.

## Objective

Reproduce the documented solution for 28. thread.sock and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- RSASSA-PKCS1-v1_5
- RSASSA-PKCS1-v1_5 (command 2)
- RSASSA-PKCS1-v1_5 (command 3)

## Tools

netcat, python, pwntools, file, gmpy2

## Phases

### exploitation: Solve

From the first look, there's 3 chambers mentioned at the top as written in the description aswell, its a normal looking web interface: So looking at it there's two things THE THREAD and THE RITE, The rite expects an input as it says _The altar is bare. Bring it what it asks for_, 2 fields separated by a colon, one would try to type random stuff like guest admin etc. as it says _whisper a name_ It gave an output for guest, role and username. It says there's nothing for admin. Then one would type

```text
import hashlib
DIGESTINFO_SHA256=bytes.fromhex('3031300d060960864801650304020105000420')
SECRET_BYTES=b'???'
def verify(sig,e,n,nonce):
    k=(n.bit_length()+7)//8
    m=pow(sig,e,n)
    mb=m.to_bytes(k,'big')
    if not mb.startswith(b'\x00\x01'):return False
    i=2
    while i=len(mb):return False
    if mb[i]!=0x00:return False
    i+=1
    expected=DIGESTINFO_SHA256+hashlib.sha256(nonce).digest()+SECRET_BYTES
    return mb[i:i+len(expected)]==expected
```

**Expected:** [connected]
D A E D A L U S   F O R G E
beyond the vault stands one door left unopened.
it answers to no name but his, and no word but a
signature only he could make.
signing exponent e: 
> -1
the forge refuses so weak a hand.
[closed]
[connected]
D A E D A L U S   F O R G E
beyond the vault stands one door left unopened.
it answers to no name but his, and no word but a
signature only he could make.
signing exponent e: 
> 2
the forge refuses so weak a hand.
[closed]
...
[connected]
D A E D A L U S   F O R G E
beyond the vault stands one door left unopened.
it answers to no name but his, and no word but a
signature only he could make.
signing exponent e: 
> 3
challenge: a7d83f48fa5e1075d87ab089b2e3201a
send one or more signature guesses (hex), one per line, per message.
> 45671234
no match in 1 attempts. the bull is not convinced.
> 12345678321
no match in 1 attempts. the bull is not convinced.
> 2345678987654323456789876543456789
no match in 1 attempts. the bull is not convinced.
> -1
no match in 1 attempts. the bull is not convinced.

### analysis: RSASSA-PKCS1-v1_5

Its a legacy digital signature scheme, that formats and signs a message hash using the RSA algorithm. Signing process: Hash the message: Sender creates a message digest using a hash function like sha256. Format with ASN.1: The hash is prefixed with an ASN.1 structure that identifies the specific hash algorithm used. Apply passing: After we have the prefixed hash we need to create the bit length same as that of rsa modulus(n), for that we use a deterministic padding string(0x00, 0x01, a block of

Documented artifact:
mb=m.to_bytes(k,'big')
if not mb.startswith(b'\x00\x01'):return False

### analysis: RSASSA-PKCS1-v1_5 (command 2)

Its a legacy digital signature scheme, that formats and signs a message hash using the RSA algorithm. Signing process: Hash the message: Sender creates a message digest using a hash function like sha256. Format with ASN.1: The hash is prefixed with an ASN.1 structure that identifies the specific hash algorithm used. Apply passing: After we have the prefixed hash we need to create the bit length same as that of rsa modulus(n), for that we use a deterministic padding string(0x00, 0x01, a block of

Documented artifact:
i=2
while i=len(mb):return False
if mb[i]!=0x00:return False
i+=1

### analysis: RSASSA-PKCS1-v1_5 (command 3)

Its a legacy digital signature scheme, that formats and signs a message hash using the RSA algorithm. Signing process: Hash the message: Sender creates a message digest using a hash function like sha256. Format with ASN.1: The hash is prefixed with an ASN.1 structure that identifies the specific hash algorithm used. Apply passing: After we have the prefixed hash we need to create the bit length same as that of rsa modulus(n), for that we use a deterministic padding string(0x00, 0x01, a block of

Documented artifact:
pad=k-len(prefix)
low=int.from_bytes(prefix+b'\x00'*pad,'big')

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `28_thread.sock/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/28_thread.sock/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
