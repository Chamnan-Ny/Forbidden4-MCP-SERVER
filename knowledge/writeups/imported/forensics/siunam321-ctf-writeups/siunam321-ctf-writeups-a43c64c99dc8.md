# SD Card

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DEBC871C2799D7F`
> Repository: siunam321/CTF-Writeups
> Original path: HKCERT-CTF-2022/Forensics/SD-Card/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2022/Forensics/SD-Card/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** HKCERT CTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆

## Objective

Reproduce the documented solution for SD Card and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

python, file, autopsy

## Phases

### flag_recovery: Find the flag

In this challenge, we can download an attachment: In here, we can just follow the solution! (It surprises me lol) Let's transfer this file to my Windows machine! Open it in Autopsy: We indeed saw a _lag.png file! Let's extract it! I'll use updog to transfer the picture to my Linux machine: Hmm... The size is 1x1, looks like it's corrupted! Let's upload this picture to https://www.nayuki.io/page/png-file-chunk-inspector to inspect the PNG chuncks! We can see that the has mulitple chuncks! Let's u

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# unzip sdcard_f88edd62fb9d6f66b9bcab4497ca23b9.zip 
Archive:  sdcard_f88edd62fb9d6f66b9bcab4497ca23b9.zip
  inflating: sdcard.dd

┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# file sdcard.dd 
sdcard.dd: DOS/MBR boot sector, code offset 0x3c+2, OEM-ID "MSDOS5.0", sectors/cluster 8, reserved sectors 8, root entries 512, sectors 31680 (volumes <=32 MB), Media descriptor 0xf8, sectors/FAT 12, sectors/track 63, heads 255, serial number 0x385844de, unlabeled, FAT (12 bit)

**Expected:** ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# updog
[+] Serving /root/ctf/HKCERT-CTF-2022/Forensics/SD-Card...
 * Running on all addresses (0.0.0.0)
   WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:9090
 * Running on http://{target_ip}:9090 (Press CTRL+C to quit)
...
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# file lag.png                        
lag.png: PNG image data, 1 x 1, 1-bit grayscale, non-interlaced
...
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# eog /home/nam/Downloads/lag\(1\).png

### flag_recovery: Find the flag (command 2)

In this challenge, we can download an attachment: In here, we can just follow the solution! (It surprises me lol) Let's transfer this file to my Windows machine! Open it in Autopsy: We indeed saw a _lag.png file! Let's extract it! I'll use updog to transfer the picture to my Linux machine: Hmm... The size is 1x1, looks like it's corrupted! Let's upload this picture to https://www.nayuki.io/page/png-file-chunk-inspector to inspect the PNG chuncks! We can see that the has mulitple chuncks! Let's u

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# python3 -m http.server 80
Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ...

PS C:\Users\siunam\Desktop> Invoke-WebRequest -Uri http://{target_ip}/sdcard.dd -OutFile .\sdcard.dd

**Expected:** ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# updog
[+] Serving /root/ctf/HKCERT-CTF-2022/Forensics/SD-Card...
 * Running on all addresses (0.0.0.0)
   WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:9090
 * Running on http://{target_ip}:9090 (Press CTRL+C to quit)
...
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# file lag.png                        
lag.png: PNG image data, 1 x 1, 1-bit grayscale, non-interlaced
...
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Forensics/SD-Card]
└─# eog /home/nam/Downloads/lag\(1\).png

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HKCERT-CTF-2022/Forensics/SD-Card/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2022/Forensics/SD-Card/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
