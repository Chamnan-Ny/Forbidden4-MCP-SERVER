# Crypto CTFs Tricks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04A934E17C6A77A4`
> Repository: shishirsub10/hacktricks
> Original path: crypto-and-stego/crypto-ctfs-tricks.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/crypto-and-stego/crypto-ctfs-tricks.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

_Google it_ http://hashtoolkit.com/reverse-hash?hash=4d186321c1a7f0f354b297e8914ab240 https://www.onlinehashcrack.com/ https://crackstation.net/ https://md5decrypt.net/ https://www.onlinehashcrack.com https://gpuhash.me/ https://hashes.org/search.php https://www.cmd5.org/ https://hashkiller.co.uk/Cracker/MD5 https://www.md5online.org/md5-decrypt.html

## Concept

_Google it_ http://hashtoolkit.com/reverse-hash?hash=4d186321c1a7f0f354b297e8914ab240 https://www.onlinehashcrack.com/ https://crackstation.net/ https://md5decrypt.net/ https://www.onlinehashcrack.com https://gpuhash.me/ https://hashes.org/search.php https://www.cmd5.org/ https://hashkiller.co.uk/Cracker/MD5 https://www.md5online.org/md5-decrypt.html

## Objective

Reproduce the documented solution for Crypto CTFs Tricks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HackerizeXS \[_╫Λ↻├☰┏_]
- Morse
- UUencoder
- XXEncoder

## Tools

python, strings, file, openssl, cyberchef, dcode

## Phases

### analysis: HackerizeXS \[_╫Λ↻├☰┏_]

http://k4.cba.pl/dw/crypo/tools/eng\_hackerize.html - 404 Dead: https://web.archive.org/web/20190228181208/http://k4.cba.pl/dw/crypo/tools/eng\_hackerize.html

**Expected:** ╫☐↑Λ↻Λ┏Λ↻☐↑Λ

### analysis: Morse

http://k4.cba.pl/dw/crypo/tools/eng\_morse-encode.html - 404 Dead: https://gchq.github.io/CyberChef/

**Expected:** .... --- .-.. -.-. .- .-. .- -.-. --- .-.. .-

### analysis: UUencoder

http://www.webutils.pl/index.php?idx=uu

Documented artifact:
begin 644 webutils_pl
M2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(
M3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/
F3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$$`
`
end

### analysis: XXEncoder

www.webutils.pl/index.php?idx=xx

Documented artifact:
begin 644 webutils_pl
hG2xAEIVDH236Hol-G2xAEIVDH236Hol-G2xAEIVDH236Hol-G2xAEIVDH236
5Hol-G2xAEE++
end

### analysis: YEncoder

http://www.webutils.pl/index.php?idx=yenc

Documented artifact:
=ybegin line=128 size=28 name=webutils_pl
ryvkryvkryvkryvkryvkryvkryvk
=yend size=28 crc32=35834c86

### analysis: BinHex

http://www.webutils.pl/index.php?idx=binhex

**Expected:** (This file must be converted with BinHex 4.0)
:#hGPBR9dD@acAh"X!$mr2cmr2cmr!!!!!!!8!!!!!-ka5%p-38K26%&)6da"5%p
-38K26%'d9J!!:

### analysis: ASCII85

http://www.webutils.pl/index.php?idx=ascii85

Documented artifact:

### analysis: Dvorak keyboard

https://www.geocachingtoolbox.com/index.php?lang=en\&page=dvorakKeyboard

**Expected:** drnajapajrna

### analysis: A1Z26

Letters to their numerical value

**Expected:** 8 15 12 1 3 1 18 1 3 15 12 1

### analysis: Affine Cipher Encode

Letter to num (ax+b)%26 (_a_ and _b_ are the keys and _x_ is the letter) and the result back to letter

**Expected:** krodfdudfrod

### analysis: Bacon Code

Substitude each letter for 4 As or Bs (or 1s and 0s)

**Expected:** 00111 01101 01010 00000 00010 00000 10000 00000 00010 01101 01010 00000
AABBB ABBAB ABABA AAAAA AAABA AAAAA BAAAA AAAAA AAABA ABBAB ABABA AAAAA

### analysis: Bifid

A keywork is needed

**Expected:** fgaargaamnlunesuneoa

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `crypto-and-stego/crypto-ctfs-tricks.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/crypto-and-stego/crypto-ctfs-tricks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
