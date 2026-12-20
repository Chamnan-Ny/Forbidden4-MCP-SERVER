# crypto-100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2AA82ECBE7EBC0F`
> Repository: ByteBandits/writeups
> Original path: trend-micro-ctf-2015/crypto/crypto-100/chaitan94/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/trend-micro-ctf-2015/crypto/crypto-100/chaitan94/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Trend Micro CTF 2015
**Difficulty:** 

## Description

Public trend micro ctf 2015 write-up for crypto-100.

## Concept

Reproduce the documented solution for crypto-100 and recover the flag.

## Objective

Reproduce the documented solution for crypto-100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2

## Tools

openssl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
openssl rsa -pubin -inform PEM -text -noout < PublicKey.pem
Public-Key: (256 bit)
Modulus:
    00:b6:2d:ce:9f:25:81:63:57:23:db:6b:18:8f:12:
    f0:46:9c:be:e0:cb:c5:da:cb:36:c3:6e:0c:96:b6:
    ea:7b:fc
Exponent: 65537 (0x10001)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python2 rsatool.py -f PEM -o private.pem -p 279125332373073513017147096164124452877 -q 295214597363242917440342570226980714417
echo "kPmDFLk5b/torG53sThWwEeNm0AIpEQek0rVG3vCttc=" > flag.enc
base64 -d flag.enc | openssl rsautl -decrypt -inkey private.pem
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `trend-micro-ctf-2015/crypto/crypto-100/chaitan94/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/trend-micro-ctf-2015/crypto/crypto-100/chaitan94/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
