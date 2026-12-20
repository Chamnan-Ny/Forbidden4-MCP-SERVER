# 0CTF : equation-2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0957418B48D1F27A`
> Repository: ctfs/write-ups-2016
> Original path: 0ctf-2016/crypto/equation-2/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/0ctf-2016/crypto/equation-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 0 CTF 2016
**Difficulty:** 

## Description

We are given the following picture of a fragment of the RSA private key. which displays the following bse64 string: In order to determine what information we have and what we don't, we need to figure out the structure through which the components of an RSA Private key are encoded. I began with a Google search for RSA private key encoding, and was able to establish these keys are encoded under the ISO (International Standards Organization) standard Abstract Syntax Notation One (ASN.1). The same Google results show RSA private keys (and most cryptographics) use a specific syntax form named Distinguished Encoding Rules (DER). In order to ascertain the specific structure of RSA private keys, I m

## Concept

We are given the following picture of a fragment of the RSA private key. which displays the following bse64 string: In order to determine what information we have and what we don't, we need to figure out the structure through which the components of an RSA Private key are encoded. I began with a Google search for RSA private key encoding, and was able to establish these keys are encoded under the ISO (International Standards Organization) standard Abstract Syntax Notation One (ASN.1). The same Google results show RSA private keys (and most cryptographics) use a specific syntax form named Distinguished Encoding Rules (DER). In order to ascertain the specific structure of RSA private keys, I m

## Objective

Reproduce the documented solution for 0CTF : equation-2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file

## Phases

### analysis: Write-up

We are given the following picture of a fragment of the RSA private key. which displays the following bse64 string: In order to determine what information we have and what we don't, we need to figure out the structure through which the components of an RSA Private key are encoded. I began with a Google search for RSA private key encoding, and was able to establish these keys are encoded under the ISO (International Standards Organization) standard Abstract Syntax Notation One (ASN.1). The same G

Documented artifact:
RSAPrivateKey ::= SEQUENCE {
  version           Version,
  modulus           INTEGER,  -- n
  publicExponent    INTEGER,  -- e
  privateExponent   INTEGER,  -- d
  prime1            INTEGER,  -- p
  prime2            INTEGER,  -- q
  exponent1         INTEGER,  -- d mod (p-1)
  exponent2         INTEGER,  -- d mod (q-1)
  coefficient       INTEGER,  -- (inverse of q) mod p
  otherPrimeInfos   OtherPrimeInfos OPTIONAL
}

**Expected:** Os9mhOQRdqW2cwVrnNI72DLcAXpXUJ1HGwJBANWiJcDUGxZpnERxVw7s0913WXNtV4GqdxCzG0pG5EHThtoTRbyX0aqRP4U/hQ9tRoSoDmBn+3HPITsnbCy67VkCQBM4xZPTtUKM6Xi+16VTUnFVs9E4rqwIQCDAxn9UuVMBXlX2Cl0xOGUF4C5hItrX2woF7LVS5EizR63CyRcPovMCQQDVyNbcWD7N88MhZjujKuSrHJot7WcCaRmTGEIJ6TkU8NWt9BVjR4jVkZ2EqNd0KZWdQPukeynPcLlDEkIXyaQx
...
<REDACTED_PRIVATE_KEY>

### analysis: Write-up (command 2)

We are given the following picture of a fragment of the RSA private key. which displays the following bse64 string: In order to determine what information we have and what we don't, we need to figure out the structure through which the components of an RSA Private key are encoded. I began with a Google search for RSA private key encoding, and was able to establish these keys are encoded under the ISO (International Standards Organization) standard Abstract Syntax Notation One (ASN.1). The same G

Documented artifact:
00111010 11001111 01100110 10000100 11100100 00010001 01110110 10100101 10110110 01110011 00000101 01101011 10011100 11010010 00111011 11011000 00110010 11011100 00000001 01111010 01010111 01010000 10011101 01000111
00011011 00000010 01000001 00000000 11010101 10100010 00100101 11000000 11010100 00011011 00010110 01101001
10011100 01000100 01110001 01010111 00001110 11101100 11010011 11011101 01110111 01011001 01110011 01101101
01010111 10000001 10101010 01110111 00010000 10110011 00011011 01001010 01000110 11100100 01000001 11010011
10000110 11011010 00010011 01000101 10111100 10010111 11010001 10101010 10010001 00111111 10000101 00111111
10000101 00001111 01101101 01000110 10000100 10101000 00001110 01100000 01100111 11111011 01110001 11001111
00100001 00111011 00100111 01101100 00101100 10111010 11101101 01011001 00000010 01000000 00010011 00111000
11000101 10010011 11010011 10110101 01000010 10001100 11101001 01111000 10111110 11010111 10100101 01010011
01010

**Expected:** Os9mhOQRdqW2cwVrnNI72DLcAXpXUJ1HGwJBANWiJcDUGxZpnERxVw7s0913WXNtV4GqdxCzG0pG5EHThtoTRbyX0aqRP4U/hQ9tRoSoDmBn+3HPITsnbCy67VkCQBM4xZPTtUKM6Xi+16VTUnFVs9E4rqwIQCDAxn9UuVMBXlX2Cl0xOGUF4C5hItrX2woF7LVS5EizR63CyRcPovMCQQDVyNbcWD7N88MhZjujKuSrHJot7WcCaRmTGEIJ6TkU8NWt9BVjR4jVkZ2EqNd0KZWdQPukeynPcLlDEkIXyaQx
...
<REDACTED_PRIVATE_KEY>

### analysis: Write-up (command 3)

We are given the following picture of a fragment of the RSA private key. which displays the following bse64 string: In order to determine what information we have and what we don't, we need to figure out the structure through which the components of an RSA Private key are encoded. I began with a Google search for RSA private key encoding, and was able to establish these keys are encoded under the ISO (International Standards Organization) standard Abstract Syntax Notation One (ASN.1). The same G

```python
def recover_parameters(dp, dq, qinv, e):
    results = []
    d1p = dp * e - 1
    for k in range(3, e):
        if d1p % k == 0:
            hp = d1p // k
            p = hp + 1
            if is_prime(p):
                d1q = dq * e - 1
                for m in range(3, e):
                    if d1q % m == 0:
                        hq = d1q // m
                        q = hq + 1
                        if is_prime(q):
                            if (qinv * q) % p == 1 or (qinv * p) % q == 1:
                                results.append((p, q, e))
                                print(p, q, e)
    return results
```

**Expected:** Os9mhOQRdqW2cwVrnNI72DLcAXpXUJ1HGwJBANWiJcDUGxZpnERxVw7s0913WXNtV4GqdxCzG0pG5EHThtoTRbyX0aqRP4U/hQ9tRoSoDmBn+3HPITsnbCy67VkCQBM4xZPTtUKM6Xi+16VTUnFVs9E4rqwIQCDAxn9UuVMBXlX2Cl0xOGUF4C5hItrX2woF7LVS5EizR63CyRcPovMCQQDVyNbcWD7N88MhZjujKuSrHJot7WcCaRmTGEIJ6TkU8NWt9BVjR4jVkZ2EqNd0KZWdQPukeynPcLlDEkIXyaQx
...
<REDACTED_PRIVATE_KEY>

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `0ctf-2016/crypto/equation-2/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/0ctf-2016/crypto/equation-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
