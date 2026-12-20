# ASIS Cyber Security Contest Finals 2014: Important day!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA9CA8DDF8C3F96D`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/important-day/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/important-day/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc impday unxz impday Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

## Concept

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc impday unxz impday Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Important day! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analyzing the provided file
- Analyzing the provided file (command 2)
- Analyzing the provided file (command 3)
- Alternate solution using brute force

## Tools

python, file, wireshark, tcpdump

## Phases

### analysis: Analyzing the provided file

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc impday unxz impday Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
file impday_92fe19a8b4b2ad415e9d8e1e6aba67aa
impday_92fe19a8b4b2ad415e9d8e1e6aba67aa: xz compressed data
```

### analysis: Analyzing the provided file (command 2)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc impday unxz impday Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
7z x impday_92fe19a8b4b2ad415e9d8e1e6aba67aa
```

### analysis: Analyzing the provided file (command 3)

Let’s see what the provided file could be: So, we extract the file using the built-in xz or unxz commands: xz -dc impday unxz impday Alternatively, extract the provided file using p7zip: Let’s find out what the extracted file is:

```bash
file impday
impday: tcpdump capture file (little-endian) - version 2.4 (Ethernet, capture length 1514)
```

### exploitation: Alternate solution using brute force

From the ASIS Quals 2014 we remembered that checking a flag was done on the client side, in JavaScript. The flag submission page contained a hidden field called id_check which was used to check the flag: A quick look at the flag submission code tells us the same mechanism is used for this CTF. This is interesting, because it gives us the power to brute force flags locally. The challenge suggests we needed a date in the format +%Y:%m:%d:%H:%M. This means we don’t care about seconds, which makes t

```js
if (sha256(sha256(flag)) == id_check) {
  // flag is correct
}
```

**Expected:** gives us the power to brute force flags locally.

### exploitation: Alternate solution using brute force (command 2)

From the ASIS Quals 2014 we remembered that checking a flag was done on the client side, in JavaScript. The flag submission page contained a hidden field called id_check which was used to check the flag: A quick look at the flag submission code tells us the same mechanism is used for this CTF. This is interesting, because it gives us the power to brute force flags locally. The challenge suggests we needed a date in the format +%Y:%m:%d:%H:%M. This means we don’t care about seconds, which makes t

```python
#!/usr/bin/env python
# coding=utf-8

import datetime
import hashlib

def check_flag(flag):
  hash1 = hashlib.sha256(flag)
  hex1 = hash1.hexdigest()
  hash2 = hashlib.sha256(hex1)
  hex2 = hash2.hexdigest()

  return hex2 == '5ed2645dfc6752f1b105c422d07dcd73807758d259c5783c10bea8b0426b77df'

time = 1412157562
flag_found = False

while not flag_found:
  time -= 60
  time_str = datetime.datetime.fromtimestamp(time).strftime('%Y:%m:%d:%H:%M')
  md5hash = hashlib.md5(time_str)
  md5hex = md5hash.hexdigest()
  flag = 'ASIS_%s' % md5hex
  if check_flag(flag):
    print flag
    flag_found = True
```

**Expected:** gives us the power to brute force flags locally.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/important-day/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/important-day/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
