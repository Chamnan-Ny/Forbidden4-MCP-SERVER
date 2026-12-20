---
id: challenge-sd-card-53a6d6
name: SD Card
description: Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆
category: forensics
triggers: [sd card, disk_forensics, hkcert ctf 2022, card]
tools: [python, file, autopsy]
artifacts: [.png, .zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-a43c64c99dc8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SD Card

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a43c64c99dc8.json` (`TECH-9DEBC871C2799D7F`)
**Source validation:** `imported`

## When to use

- SD Card
- disk_forensics
- HKCERT CTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download an attachment: In here, we can just follow the solution! (It surprises me lol) Let's transfer this file to my Windows machine! Open it in Autopsy: We indeed saw a _lag.png file! Let's extract it! I'll use updog to transfer the picture to my Linux machine: Hmm... The size is 1x1, looks like it's corrupted! Let's upload this picture to https://www.nayuki.io/page/png-file-chunk-inspector to inspect the PNG chuncks! We can see that the has mulitple chuncks! Let's u Documented artifact: ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card] └─# unzip sdcard_f88edd62fb9d6f66b9bcab4497ca23b9.zip Archive: sdcard_f88edd62fb9d6f66b9bcab4497ca23b9.zip inflating: sdcard.dd ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card] └─# file sdcard.dd sdcard.dd: DOS/MBR boot sector, code offset 0x3c+2, OEM-ID "MSDOS5.0", sectors/cluster 8, reserved sectors 8, root entries 512, sectors 31680 (volumes <=32 MB), Media descriptor 0xf8, sectors/FAT 12, sectors/track

**Expected:** ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card] └─# updog [+] Serving /root/ctf/HKCERT-CTF-2022/Forensics/SD-Card... * Running on all addresses (0.0.0.0) WARNING: This is a development server. Do not use it in a production deployment. * Running on http://127.0.0.1:9090 * Running on http://{target_ip}:9090 (Press CTRL+C to quit) ... ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card] └─# file lag.png lag.png: PNG image data, 1 x 1, 1-bit grayscale, non-interlaced ... ┌──(root🌸si

### 2. Find the flag (command 2)

In this challenge, we can download an attachment: In here, we can just follow the solution! (It surprises me lol) Let's transfer this file to my Windows machine! Open it in Autopsy: We indeed saw a _lag.png file! Let's extract it! I'll use updog to transfer the picture to my Linux machine: Hmm... The size is 1x1, looks like it's corrupted! Let's upload this picture to https://www.nayuki.io/page/png-file-chunk-inspector to inspect the PNG chuncks! We can see that the has mulitple chuncks! Let's u Documented artifact: ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card] └─# python3 -m http.server 80 Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ... PS C:\Users\siunam\Desktop> Invoke-WebRequest -Uri http://{target_ip}/sdcard.dd -OutFile .\sdcard.dd

**Expected:** ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card] └─# updog [+] Serving /root/ctf/HKCERT-CTF-2022/Forensics/SD-Card... * Running on all addresses (0.0.0.0) WARNING: This is a development server. Do not use it in a production deployment. * Running on http://127.0.0.1:9090 * Running on http://{target_ip}:9090 (Press CTRL+C to quit) ... ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card] └─# file lag.png lag.png: PNG image data, 1 x 1, 1-bit grayscale, non-interlaced ... ┌──(root🌸si

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
