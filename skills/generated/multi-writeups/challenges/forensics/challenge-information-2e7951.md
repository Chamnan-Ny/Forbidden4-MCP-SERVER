---
id: challenge-information-2e7951
name: Information
description: Here is our cute little cat: Whenever I get an image file, I go and run file (to make sure it's an image), binwalk (to see if there are hidden files), strings and usually I pair that with grep and lastly I check the image in a hexeditor, just to check the header and such.
category: forensics
triggers: [information, general, unknown]
tools: [strings, file, binwalk, exiftool]
artifacts: [.jpg]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-0ea24f94f07a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Information

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-0ea24f94f07a.json` (`TECH-3894A007CCD712B8`)
**Source validation:** `imported`

## When to use

- Information
- general
- Unknown

## Steps

### 1. The image

Here is our cute little cat: Whenever I get an image file, I go and run file (to make sure it's an image), binwalk (to see if there are hidden files), strings and usually I pair that with grep and lastly I check the image in a hexeditor, just to check the header and such.

```bash
root@kali:~/CTFs/Picoctf-2021/information-solved# file cat.jpg
cat.jpg: JPEG image data, JFIF standard 1.02, aspect ratio, density 1x1, segment length 16, baseline, precision 8, 2560x1598, components 3
root@kali:~/CTFs/Picoctf-2021/information-solved# binwalk cat.jpg

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             JPEG image data, JFIF standard 1.02

root@kali:~/CTFs/Picoctf-2021/information-solved# strings cat.jpg | grep <REDACTED_FLAG>
root@kali:~/CTFs/Picoctf-2021/information-solved#
```

### 2. The image (command 2)

Here is our cute little cat: Whenever I get an image file, I go and run file (to make sure it's an image), binwalk (to see if there are hidden files), strings and usually I pair that with grep and lastly I check the image in a hexeditor, just to check the header and such. Documented artifact: ......JFIF...... .......0Photosho p 3.0.8BIM...... ....t..PicoCTF.. ..........http:/ /ns.adobe.com/xa p/1.0/..... . . .. . . . Pico CTF. . . ...

### 3. Linux

Just echo W5M0MpCehiHzreSzNTczkc9d | base64 -d and we get beautiful nonsense [�42���!��573��]r. So maybe try the next string:

```bash
echo cGljb0NURnt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9 | base64 -d

<REDACTED_FLAG>
```

### 4. Windows (PowerShell)

This looks a little bit more dawnting

**Expected:** [System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String('cGljb0NURnt0aGVfbTN0YWRhdGFfMXNfbW9kaWZpZWR9')) <REDACTED_FLAG>

## Placeholders to review

`JFIF`, `DECIMAL`, `HEXADECIMAL`, `DESCRIPTION`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
