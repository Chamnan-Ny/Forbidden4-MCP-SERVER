# Hashquines

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A20420141942D11D`
> Repository: corkami/collisions
> Original path: hashquines/README.html
> Source: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/hashquines/README.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

'Cheating' by just computing the hash value and displaying it. They don't rely on hash collisions. In Python: In Batch:

## Concept

'Cheating' by just computing the hash value and displaying it. They don't rely on hash collisions. In Python: In Batch:

## Objective

Reproduce the documented solution for Hashquines and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Self-check
- Abuse format parsing
- Examples
- Archive hashquines
- Self-check (command 2)

## Tools

python, file

## Phases

### analysis: Self-check

'Cheating' by just computing the hash value and displaying it. They don't rely on hash collisions. In Python: In Batch:

```python
import
 hashlib

import
 sys

print
(hashlib.md5(
open
(sys.argv[
0
],
"rb"
).read()).hexdigest())
```

**Expected:** md5sum %0

### analysis: Abuse format parsing

Abuse the format structure to make the parser display a digit or another while keeping the same hash value, repeat for each digit and for every value to be displayed (32*16=512). Like colliding 2 images or documents, but instead colliding the contents of many different elements at various positions, to display the right value of the actual hash file without changing the overall file hash. Depending on the format, a possible way is to use a collision as a switch to enable one character or another

**Expected:** -
| |
 -
| |
 -

### analysis: Examples

a PostScript 'encoding' hashquine by *Gregor Kopf* - cf Poc||GTFO 0x14:09 (article 9) (script) 2 PDF hashquines: one via JPG, one via text, by *Mako* - cf Poc||GTFO 0x14:10 (article 10) (scripts: jpg, txt) 2 GIF hashquines by *spq* - cf Poc||GTFO 0x14:11 (article 11) (scripts: segments, avp) a NES 'encoding' hashquine, by Evan Sultanik and Evan Teran, in PoC||GTFO 0x14 (here as a standalone file) - cf Poc||GTFO 0x14:12 (article 12) (script) Poc||GTFO 0x14 is a polyglot file: simultaneously a JPG

**Expected:** $ pdftotext -q md5text.pdf -
66DA5E07C0FD4C921679A65931FF8393

$ md5sum md5text.pdf
66da5e07c0fd4c921679a65931ff8393 *md5text.pdf

### analysis: Archive hashquines

Decompressing these archives gives the hash of the whole archive. a GZIP hashquine by *Ange Albertini* (script) an LZ4 hashquine by *Ange Albertini*, with 160 collisions. (script)

**Expected:** $ md5sum hashquine.gz
ad5de2581f4bd8f35051b789df379d36 *hashquine.gz

$ gzip -dck hashquine.gz
ad5de2581f4bd8f35051b789df379d36 is the hash of this archive.

This is a Gzip partial hashquine, made of many Gzip members chained together.
It's using 192 Unicoll MD5 collisions to display optionally each of the
16 hexadecimal characters '0123456789abcdef' 12 times (in that order).
This is not enough to display any MD5 digest (32 nibbles),
so an extra small member with bruteforced contents was appended to give the file
an MD5 that can be displayed with this limited input.

Thanks to Marc Stevens for creating Unicoll.
Thanks to David Buchanan for the constructive discussions.

Ange Albertini 2023
...
$ md5sum hashquine.lz4
1690738ac079d914645ade5693ab019b *hashquine.lz4
$ lz4 -c hashquine.lz4
1690738ac079d914645ade5693ab019b

### analysis: Retroid's Zstandard file

A clever Zstandard hashquine++ by *David 'Retr0id' Buchanan*. (scripts: zst, tar.zst) As a pure ZStandard file: As a Zstandard(tar) file: As a self-checked 'auto-manifest' Tar.zst (this is generic: make your own from any given Tar!): All these files are Zstandard-streams via the same prefix with 653 collisions (!): 1. Tar Header (entirely optional and generic for hash.md5 contents): 1 for the Tar header start hash.md5 [...] 0000644 0000000 0000000 (constant) 8*11 for the hash.md5 file size, in o

**Expected:** $ md5sum hashquine.zst
720ca7f6842f1a608fcb924f5811ebb9 *hashquine.zst

$ zstd -cd hashquine.zst
The MD5 of hashquine.zst is:
720ca7f6842f1a608fcb924f5811ebb9
...
$ md5sum hashquine.tar.zst
703911cf9e409965cebd05392acc1503 *hashquine.tar.zst

$ tar -Oxf hashquine.tar.zst hash.md5
The MD5 of hashquine.tar.zst is:
703911cf9e409965cebd05392acc1503
...
$ md5sum self.tar.zst
f068d54fabb12dbb1b359745a80d78fc *self.tar.zst
...
$ tar -xvf self.tar.zst
x hash.md5
x hello.txt
...
$ cat hash.md5
f068d54fabb12dbb1b359745a80d78fc *self.tar.zst
ed076287532e86365e841e92bfc50d8c *hello.txt
...
$ md5sum -c hash.md5
self.tar.zst: OK
hello.txt: OK
...
$ zstd -d empty.zst
empty.zst           : 0 bytes

### analysis: Misc

detectcoll in *unsafe mode* can enumerate all Fastcoll and Unicoll occurences are present in the file - cf logs. Knowing the offsets and the types of the collision just from one file, it's then possible to modify or reset the collisions and alter the display yourself of the files without changing their MD5 or recomputing any collision, whether it's an encoding-based, format-based or archive hashquine. Knowing the offsets and the types of the collision just from one file, it's then possible to mo

**Expected:** *
     *
*
       *
*
       *
  *
     *
*
       *
*
       *
  *
     *

### analysis: More than hash values

Many collisions can be used to encode or display a hash value, but they can be used to encode anything else, even bigger. Retr0id* combined parallelized Fastcoll with a linux 4kb shellcode loader, generating a hashquine (benign), a rickroll (fun) or a meterpreter (evil) or anything you want with the same final hash. pandoc -s -f gfm -t html README.md -o README.html

**Expected:** $ python3 monomorph.py bin/monomorph.linux.x86-64.benign benign
[...]
$ python3 monomorph.py bin/monomorph.linux.x86-64.benign hashquine sample_payloads/bin/hashquine.bin
[...]
$ benign
$ hashquine
My MD5 is: 3cebbe60d91ce760409bbe513593e401
$ md5sum benign hashquine
3cebbe60d91ce760409bbe513593e401  benign
3cebbe60d91ce760409bbe513593e401  hashquine

### analysis: Self-check

'Cheating' by just computing the hash value and displaying it. They don't rely on hash collisions. In Python: In Batch:

```python
import hashlib
import sys
print(hashlib.md5(open(sys.argv[0],"rb").read()).hexdigest())
```

### analysis: Self-check (command 2)

'Cheating' by just computing the hash value and displaying it. They don't rely on hash collisions. In Python: In Batch:

Documented artifact:
md5sum %0

### analysis: Abuse format parsing

Abuse the format structure to make the parser display a digit or another while keeping the same hash value, repeat for each digit and for every value to be displayed (32*16=512). Like colliding 2 images or documents, but instead colliding the contents of many different elements at various positions, to display the right value of the actual hash file without changing the overall file hash. Depending on the format, a possible way is to use a collision as a switch to enable one character or another

Documented artifact:
-
| |
 -
| |
 -

### analysis: Archive hashquines

Decompressing these archives gives the hash of the whole archive. a GZIP hashquine by *Ange Albertini* (script) an LZ4 hashquine by *Ange Albertini*, with 160 collisions. (script)

Documented artifact:
$ md5sum hashquine.gz
ad5de2581f4bd8f35051b789df379d36 *hashquine.gz

$ gzip -dck hashquine.gz
ad5de2581f4bd8f35051b789df379d36 is the hash of this archive.

This is a Gzip partial hashquine, made of many Gzip members chained together.
It's using 192 Unicoll MD5 collisions to display optionally each of the
16 hexadecimal characters '0123456789abcdef' 12 times (in that order).
This is not enough to display any MD5 digest (32 nibbles),
so an extra small member with bruteforced contents was appended to give the file
an MD5 that can be displayed with this limited input.

Thanks to Marc Stevens for creating Unicoll.
Thanks to David Buchanan for the constructive discussions.

Ange Albertini 2023

**Expected:** $ md5sum hashquine.lz4
1690738ac079d914645ade5693ab019b *hashquine.lz4
$ lz4 -c hashquine.lz4
1690738ac079d914645ade5693ab019b

### analysis: Retroid's Zstandard file

A clever Zstandard hashquine++ by *David 'Retr0id' Buchanan*. (scripts: zst, tar.zst) As a pure ZStandard file: As a Zstandard(tar) file: As a self-checked 'auto-manifest' Tar.zst (this is generic: make your own from any given Tar!): All these files are Zstandard-streams via the same prefix with 653 collisions (!): 1. Tar Header (entirely optional and generic for hash.md5 contents): 1. 1 for the Tar header start hash.md5 [...] 0000644 0000000 0000000 (constant) 2. 8*11 for the hash.md5 file size

```bash
tar -xvf self.tar.zst
x hash.md5
x hello.txt
```

**Expected:** $ md5sum hashquine.zst
720ca7f6842f1a608fcb924f5811ebb9 *hashquine.zst

$ zstd -cd hashquine.zst
The MD5 of hashquine.zst is:
720ca7f6842f1a608fcb924f5811ebb9
...
$ md5sum hashquine.tar.zst
703911cf9e409965cebd05392acc1503 *hashquine.tar.zst

$ tar -Oxf hashquine.tar.zst hash.md5
The MD5 of hashquine.tar.zst is:
703911cf9e409965cebd05392acc1503
...
$ md5sum self.tar.zst
f068d54fabb12dbb1b359745a80d78fc *self.tar.zst
...
$ md5sum -c hash.md5
self.tar.zst: OK
hello.txt: OK
...
$ zstd -d empty.zst
empty.zst           : 0 bytes

### analysis: Retroid's Zstandard file (command 2)

A clever Zstandard hashquine++ by *David 'Retr0id' Buchanan*. (scripts: zst, tar.zst) As a pure ZStandard file: As a Zstandard(tar) file: As a self-checked 'auto-manifest' Tar.zst (this is generic: make your own from any given Tar!): All these files are Zstandard-streams via the same prefix with 653 collisions (!): 1. Tar Header (entirely optional and generic for hash.md5 contents): 1. 1 for the Tar header start hash.md5 [...] 0000644 0000000 0000000 (constant) 2. 8*11 for the hash.md5 file size

```bash
cat hash.md5
f068d54fabb12dbb1b359745a80d78fc *self.tar.zst
ed076287532e86365e841e92bfc50d8c *hello.txt
```

**Expected:** $ md5sum hashquine.zst
720ca7f6842f1a608fcb924f5811ebb9 *hashquine.zst

$ zstd -cd hashquine.zst
The MD5 of hashquine.zst is:
720ca7f6842f1a608fcb924f5811ebb9
...
$ md5sum hashquine.tar.zst
703911cf9e409965cebd05392acc1503 *hashquine.tar.zst

$ tar -Oxf hashquine.tar.zst hash.md5
The MD5 of hashquine.tar.zst is:
703911cf9e409965cebd05392acc1503
...
$ md5sum self.tar.zst
f068d54fabb12dbb1b359745a80d78fc *self.tar.zst
...
$ md5sum -c hash.md5
self.tar.zst: OK
hello.txt: OK
...
$ zstd -d empty.zst
empty.zst           : 0 bytes

### analysis: Misc

detectcoll in *unsafe mode* can enumerate all Fastcoll and Unicoll occurences are present in the file - cf logs. Knowing the offsets and the types of the collision just from one file, it's then possible to modify or reset the collisions and alter the display yourself of the files without changing their MD5 or recomputing any collision, whether it's an encoding-based, format-based or archive hashquine. Since Unicoll only changes one byte, Retr0id's PNG font is made of one pixel per line: Since co

Documented artifact:
*
     *
*
       *
*
       *
  *
     *
*
       *
*
       *
  *
     *

**Expected:** revealing palette).

## Source

- Repository: `corkami/collisions`
- Path: `hashquines/README.html`
- Commit: `e3c2088246bdb2ce377e77fdd4742fc6adea0276`
- URL: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/hashquines/README.html
- Source: https://github.com/corkami/collisions/blob/e3c2088246bdb2ce377e77fdd4742fc6adea0276/hashquines/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
