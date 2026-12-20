# ASIS Cyber Security Contest Finals 2014: RSA in real world!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-324BD4AD451C481D`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/rsa-in-real-world/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/rsa-in-real-world/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Write-up by HacknamStyle. Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc rsa unxz rsa Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The rabbit hole goes deeper… We have a public key pubkey.pem and an encrypted file flag.enc. How to obtain the private key to decrypt the flag?

## Concept

Write-up by HacknamStyle. Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc rsa unxz rsa Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The rabbit hole goes deeper… We have a public key pubkey.pem and an encrypted file flag.enc. How to obtain the private key to decrypt the flag?

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: RSA in real world! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)
- Factoring the Public Key

## Tools

python, file, openssl, pycryptodome

## Phases

### analysis: Write-up

Write-up by HacknamStyle. Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc rsa unxz rsa Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The rabbit hole goes deeper… We have a public key pubkey.pem and an encrypted file flag.enc. How to obtain the private key to decrypt the flag?

```bash
file rsa_20bdc0fc3b3b06f7a5f920abb4dddfca
rsa_20bdc0fc3b3b06f7a5f920abb4dddfca: xz compressed data
```

### analysis: Write-up (command 2)

Write-up by HacknamStyle. Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc rsa unxz rsa Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The rabbit hole goes deeper… We have a public key pubkey.pem and an encrypted file flag.enc. How to obtain the private key to decrypt the flag?

```bash
7z x rsa_20bdc0fc3b3b06f7a5f920abb4dddfca
```

### analysis: Write-up (command 3)

Write-up by HacknamStyle. Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc rsa unxz rsa Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is: The rabbit hole goes deeper… We have a public key pubkey.pem and an encrypted file flag.enc. How to obtain the private key to decrypt the flag?

```bash
file rsa
rsa: gzip compressed data, from Unix, last modified: Sun Oct 12 12:02:01 2014
```

### analysis: Factoring the Public Key

Let's use openssl to see the public key we are dealing with. That modulus contains a lot of zeros. Interestingly, last year there was a similar RSA challenge in ASIS CTF. In that challenge they used the bit patterns to guess how the modulus was generated, and relied on that formula to efficiently factorize the modulus. Let's convert the modulus to binary and try to spot all the patterns: We can spot 14 "chunks" of 1's and 0's separated by many zeros. These form interesting patterns: 1. 10101111

```bash
openssl rsa -in pubkey.pem -pubin -text -modulus
Public-Key: (1024 bit)
Modulus:
    00:80:00:00:00:20:00:00:00:00:00:00:00:00:00:
    00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:
    00:00:00:00:00:00:00:00:00:00:00:08:00:00:00:
    02:00:08:00:00:00:02:00:00:00:00:00:00:08:00:
    00:00:00:01:0c:80:00:00:15:e0:00:00:00:00:00:
    00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:
    00:00:00:00:00:00:00:00:00:80:00:00:00:00:0b:
    d0:00:00:00:00:0b:50:00:00:00:00:00:00:00:00:
    00:05:78:00:00:00:00:7b:bb
Exponent: 65537 (0x10001)
Modulus=8000000020000000000000000000000000000000000000000000000000000000000000000000000008000000020008000000020000000000000800000000010C80000015E0000000000000000000000000000000000000000000000000000000000080000000000BD0000000000B500000000000000000000578000000007BBB
```

### analysis: Factoring the Public Key (command 2)

Let's use openssl to see the public key we are dealing with. That modulus contains a lot of zeros. Interestingly, last year there was a similar RSA challenge in ASIS CTF. In that challenge they used the bit patterns to guess how the modulus was generated, and relied on that formula to efficiently factorize the modulus. Let's convert the modulus to binary and try to spot all the patterns: We can spot 14 "chunks" of 1's and 0's separated by many zeros. These form interesting patterns: 1. 10101111

```bash
python -c 'print bin(0x8000000020000000000000000000000000000000000000000000000000000000000000000000000008000000020008000000020000000000000800000000010C80000015E0000000000000000000000000000000000000000000000000000000000080000000000BD0000000000B500000000000000000000578000000007BBB)'
0b10000000000000000000000000000000001000000000000000000000000000000000000000000
0000000000000000000000000000000000000000000000000000000000000000000000000000000
0000000000000000000000000000000000000000000000000000000000000000000000000000000
0000000000000000000000000000000000000000000000000000000000000000000000000000000
0000000000100000000000000000000000000000000010000000000000100000000000000000000
0000000000000100000000000000000000000000000000000000000000000000000100000000000
0000000000000000000000000000000100001100100000000000000000000000000101011110000
0000000000000000000000000000000000000000000000000000000000000000000000000000000
0000000000000000000000000000000000000000000000000000000000000000000000000000000
0000000000000000000000000000000000000000000000000000000000000000000000000001000
0000000000000000000000000000000000000000101111010000000000000000000000000000000
0000000001011010100000000000000000000000000000000000000000000000000000000000000
000000000000000000010101111000000000000000000000000000000000000111101110111011
```

### analysis: Factoring the Public Key (command 3)

Let's use openssl to see the public key we are dealing with. That modulus contains a lot of zeros. Interestingly, last year there was a similar RSA challenge in ASIS CTF. In that challenge they used the bit patterns to guess how the modulus was generated, and relied on that formula to efficiently factorize the modulus. Let's convert the modulus to binary and try to spot all the patterns: We can spot 14 "chunks" of 1's and 0's separated by many zeros. These form interesting patterns: 1. 10101111

```python
A = 0b10110101
B = 0b10101111
(2**a + 2**b + 2**c + A) * (2**d + 2**e + 2**f + B)
```

### exploitation: Generating Private Key and Decrypting

Using rsatool.py we generate a private key from p and q: And we decrypt flag.enc, which contains a base64 encoded string, using the following python script: Let's run this:

```bash
./rsatool.py -p 6703903965361517118576511528025622717463828698514771456694902115718276634989944955753407851598489976727952425488221391817052769267904281935379659980013749 -q 13407807929942597099574024998205846127479365820592393377723561443721764030073546976801874298166903820008890319855427587165500997237443558735689450602365103 -o private.pem
[...]
Saving PEM as private.pem
cat private.pem
<REDACTED_PRIVATE_KEY>
```

### exploitation: Generating Private Key and Decrypting (command 2)

Using rsatool.py we generate a private key from p and q: And we decrypt flag.enc, which contains a base64 encoded string, using the following python script: Let's run this:

```python
def decrypt_RSA(private_key_loc, package):
    from Crypto.PublicKey import RSA 
    from Crypto.Cipher import PKCS1_OAEP 
    from base64 import b64decode 
    key = open(private_key_loc, "r").read() 
    rsakey = RSA.importKey(key) 
    rsakey = PKCS1_OAEP.new(rsakey) 
    decrypted = rsakey.decrypt(b64decode(package)) 
    return decrypted
flag = "eItbvkj78nP6H1H5M1vE9HIJwP/yNuSHsLUQyiEsvISZkQsdHvHa6TUgMNcn11QRrkKaLoDIjyBxTRMi+eTJA27ojvpmfTTRUmWn1f8Yo+yBrnaUTEDKf911R4c614SwvMOdv2wQjRDnVQ2s5nxSvW8q3/FzTOgBaWDkp0Qko54="
print decrypt_RSA('private.pem', flag)
```

### exploitation: Generating Private Key and Decrypting (command 3)

Using rsatool.py we generate a private key from p and q: And we decrypt flag.enc, which contains a base64 encoded string, using the following python script: Let's run this:

```bash
python decrypt.py
We setup private server somewhere, can you find the url of it: ASIS_md5(url)
```

### recon: Oh hell naw?! RECON?!?!

So we have to find the URL of a private server which is located somewhere. In this case a private server means a hidden Tor service/server. The URL we have to find is a .onion address. The Tor documentation explains how such addresses are generated: If you decide to run a hidden service Tor generates an ​RSA-1024 keypair. The .onion name is computed as follows: first the ​SHA1 hash of the ​DER-encoded ​ASN.1 public key is calculated. Afterwards the first half of the hash is encoded to ​Base32 an

```bash
openssl rsa -in private.pem -pubout -outform DER |python -c 'import sys,hashlib,base64;\
print base64.b32encode(hashlib.sha1(sys.stdin.read()[22:]).digest()[:10]).lower()'
writing RSA key
2ekrevuoueus267z
echo -n "2ekrevuoueus267z.onion" | md5sum
f4fa90d969aab09c660a774303d7cd77
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/rsa-in-real-world/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/rsa-in-real-world/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
