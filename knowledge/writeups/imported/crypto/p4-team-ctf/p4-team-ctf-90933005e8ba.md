# equation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-54E42465B6704807`
> Repository: p4-team/ctf
> Original path: 2016-03-12-0ctf/equation/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/equation/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2016 03 12 0 CTF
**Difficulty:** 

## Description

Here is a RSA private key with its upper part masked. Can your recover the private key and decrypt the file? ENG PL We have the picture: from which we can extract the base64 of the private key part: Next we read a bit about ANS1 DER ( https://en.wikipedia.org/wiki/Abstract_Syntax_Notation_One#Example_encoded_in_DER ) format and what are the values in the rsa private key file. It turns out that that the file contains: And the extraction is quite simple - we need to find byte 02 which denotes start of an integer and then the next byte specifies number of bytes that follow. We wrap this in a short script: And thus we get 3 integers, which are (accoring for private key der format): dp, dq and qi

## Concept

Here is a RSA private key with its upper part masked. Can your recover the private key and decrypt the file? ENG PL We have the picture: from which we can extract the base64 of the private key part: Next we read a bit about ANS1 DER ( https://en.wikipedia.org/wiki/Abstract_Syntax_Notation_One#Example_encoded_in_DER ) format and what are the values in the rsa private key file. It turns out that that the file contains: And the extraction is quite simple - we need to find byte 02 which denotes start of an integer and then the next byte specifies number of bytes that follow. We wrap this in a short script: And thus we get 3 integers, which are (accoring for private key der format): dp, dq and qi

## Objective

Reproduce the documented solution for equation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- equation (Crypto, 2p)
- equation (Crypto, 2p) (command 2)
- equation (Crypto, 2p) (command 3)

## Tools

python, file

## Phases

### analysis: equation (Crypto, 2p)

Here is a RSA private key with its upper part masked. Can your recover the private key and decrypt the file? ENG PL We have the picture: from which we can extract the base64 of the private key part: Next we read a bit about ANS1 DER ( https://en.wikipedia.org/wiki/Abstract_Syntax_Notation_One#Example_encoded_in_DER ) format and what are the values in the rsa private key file. It turns out that that the file contains: And the extraction is quite simple - we need to find byte 02 which denotes star

Documented artifact:
Os9mhOQRdqW2cwVrnNI72DLcAXpXUJ1HGwJBANWiJcDUGxZpnERxVw7s0913WXNt
V4GqdxCzG0pG5EHThtoTRbyX0aqRP4U/hQ9tRoSoDmBn+3HPITsnbCy67VkCQBM4
xZPTtUKM6Xi+16VTUnFVs9E4rqwIQCDAxn9UuVMBXlX2Cl0xOGUF4C5hItrX2woF
7LVS5EizR63CyRcPovMCQQDVyNbcWD7N88MhZjujKuSrHJot7WcCaRmTGEIJ6TkU
8NWt9BVjR4jVkZ2EqNd0KZWdQPukeynPcLlDEkIXyaQx

### analysis: equation (Crypto, 2p) (command 2)

Here is a RSA private key with its upper part masked. Can your recover the private key and decrypt the file? ENG PL We have the picture: from which we can extract the base64 of the private key part: Next we read a bit about ANS1 DER ( https://en.wikipedia.org/wiki/Abstract_Syntax_Notation_One#Example_encoded_in_DER ) format and what are the values in the rsa private key file. It turns out that that the file contains: And the extraction is quite simple - we need to find byte 02 which denotes star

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

### analysis: equation (Crypto, 2p) (command 3)

Here is a RSA private key with its upper part masked. Can your recover the private key and decrypt the file? ENG PL We have the picture: from which we can extract the base64 of the private key part: Next we read a bit about ANS1 DER ( https://en.wikipedia.org/wiki/Abstract_Syntax_Notation_One#Example_encoded_in_DER ) format and what are the values in the rsa private key file. It turns out that that the file contains: And the extraction is quite simple - we need to find byte 02 which denotes star

```python
def get_dp_dq_qinv(key64):
    result = []
    key_tab = list(b64decode(key64))
    print(key_tab)
    i = 0
    while i < len(key_tab):
        x = key_tab[i]
        if x == 0x2:  # integer start
            length = key_tab[i + 1]
            octets = key_tab[i + 2: i + 2 + length]
            value = int.from_bytes(octets, byteorder="big")
            result.append(value)
            print(value)
            i += 2 + length
        else:
            i += 1
    return tuple(result)

dp, dq, qinv = get_dp_dq_qinv(key64)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-12-0ctf/equation/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/equation/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
