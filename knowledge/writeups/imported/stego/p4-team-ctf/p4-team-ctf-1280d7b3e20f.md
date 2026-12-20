# misc02

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B34E0AA4A3951A23`
> Repository: p4-team/ctf
> Original path: 2018-08-18-whitehat/misc02/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/misc02/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** 2018 08 18 Whitehat
**Difficulty:** 

## Description

After mounting the ISO file Hacker.iso, we can start looking for interesting files. We're looking for the key with fingerprint D332E256F0EE4293 Now we can import the key and decrypt the picture: It's time to use the second hint: outguess - steganography tool.

## Concept

After mounting the ISO file Hacker.iso, we can start looking for interesting files. We're looking for the key with fingerprint D332E256F0EE4293 Now we can import the key and decrypt the picture: It's time to use the second hint: outguess - steganography tool.

## Objective

Reproduce the documented solution for misc02 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, uncompyle6

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
Find the private key and decrypt the secret inside the picture
material.grandprix.whitehatvn.com/misc02
MD5: 2cad267bb17d5f31551c0d8713e41a77

Hint:
saintgiong.jpg.pgp
outguess
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
grep -ri "saintgiong" .
./maildir/cur/15334499.com:Content-Type: application/octet-stream; name="SaintGiong.jpg.pgp"
./maildir/cur/15334499.com:Content-Disposition: attachment; filename="SaintGiong.jpg.pgp"
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
$ gpg --decrypt ./SaintGiong.jpg.pgp
gpg: encrypted with 512-bit ELG key, ID D332E256F0EE4293, created 2018-08-05
      "whitehat "
gpg: decryption failed: No secret key

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
grep -r -e "PGP" -e "PRIVATE"
[...]
etc/mail/private.asc:-----BEGIN PGP PRIVATE KEY BLOCK-----
etc/mail/private.asc:-----END PGP PRIVATE KEY BLOCK-----
[...]
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
$ gpg --keyid-format 0xlong private.asc
pub   dsa2048/0x1C15C0A34BA9AFA0 2018-08-05 [SCA]
      99B0DC8EB1942ACC4F5306561C15C0A34BA9AFA0
uid                             whitehat 
sub   elg512/0xD332E256F0EE4293 2018-08-05 [E]

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```text
$ uncompyle6 /media/Hacker.iso/etc/mail/encrypt.pyc
import struct, sys, base64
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
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-08-18-whitehat/misc02/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/misc02/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
