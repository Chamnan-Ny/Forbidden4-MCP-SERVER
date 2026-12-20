---
id: challenge-crypto-ctfs-tricks-d52d6d
name: Crypto CTFs Tricks
description: _Google it_ http://hashtoolkit.com/reverse-hash?hash=4d186321c1a7f0f354b297e8914ab240 https://www.onlinehashcrack.com/ https://crackstation.net/ https://md5decrypt.net/ https://www.onlinehashcrack.com https://gpuhash.me/ https://hashes.org/search.php https://www.cmd5.org/ https://hashkiller.co.uk/Cracker/MD5 https://www.md5online.org/md5-decrypt.html
category: stego
triggers: [crypto ctfs tricks, general, unknown, crypto, ctfs, tricks]
tools: [python, strings, file, openssl, cyberchef]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-02935902d133
source_type: challenge
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [dcode]
---
# Crypto CTFs Tricks

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-02935902d133.json` (`TECH-04A934E17C6A77A4`)
**Source validation:** `imported`

## When to use

- Crypto CTFs Tricks
- general
- Unknown

## Steps

### 1. HackerizeXS \[_╫Λ↻├☰┏_]

http://k4.cba.pl/dw/crypo/tools/eng\_hackerize.html - 404 Dead: https://web.archive.org/web/20190228181208/http://k4.cba.pl/dw/crypo/tools/eng\_hackerize.html

**Expected:** ╫☐↑Λ↻Λ┏Λ↻☐↑Λ

### 2. Morse

http://k4.cba.pl/dw/crypo/tools/eng\_morse-encode.html - 404 Dead: https://gchq.github.io/CyberChef/

**Expected:** .... --- .-.. -.-. .- .-. .- -.-. --- .-.. .-

### 3. UUencoder

http://www.webutils.pl/index.php?idx=uu Documented artifact: begin 644 webutils_pl M2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$%( M3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/ F3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$%(3TQ!2$],04A/3$$` ` end

### 4. XXEncoder

www.webutils.pl/index.php?idx=xx Documented artifact: begin 644 webutils_pl hG2xAEIVDH236Hol-G2xAEIVDH236Hol-G2xAEIVDH236Hol-G2xAEIVDH236 5Hol-G2xAEE++ end

### 5. YEncoder

http://www.webutils.pl/index.php?idx=yenc Documented artifact: =ybegin line=128 size=28 name=webutils_pl ryvkryvkryvkryvkryvkryvkryvk =yend size=28 crc32=35834c86

### 6. BinHex

http://www.webutils.pl/index.php?idx=binhex

**Expected:** (This file must be converted with BinHex 4.0) :#hGPBR9dD@acAh"X!$mr2cmr2cmr!!!!!!!8!!!!!-ka5%p-38K26%&)6da"5%p -38K26%'d9J!!:

### 7. ASCII85

http://www.webutils.pl/index.php?idx=ascii85 Documented artifact:

### 8. Dvorak keyboard

https://www.geocachingtoolbox.com/index.php?lang=en\&page=dvorakKeyboard

**Expected:** drnajapajrna

### 9. A1Z26

Letters to their numerical value

**Expected:** 8 15 12 1 3 1 18 1 3 15 12 1

### 10. Affine Cipher Encode

Letter to num (ax+b)%26 (_a_ and _b_ are the keys and _x_ is the letter) and the result back to letter

**Expected:** krodfdudfrod

### 11. Bacon Code

Substitude each letter for 4 As or Bs (or 1s and 0s)

**Expected:** 00111 01101 01010 00000 00010 00000 10000 00000 00010 01101 01010 00000 AABBB ABBAB ABABA AAAAA AAABA AAAAA BAAAA AAAAA AAABA ABBAB ABABA AAAAA

### 12. Bifid

A keywork is needed

**Expected:** fgaargaamnlunesuneoa

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
