# Zoonn Recording

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF59A1F41EB4EA2D`
> Repository: siunam321/CTF-Writeups
> Original path: HKCERT-CTF-2022/Misc/Zoonn-Recording/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2022/Misc/Zoonn-Recording/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HKCERT CTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆ Challenge difficulty: ★☆☆☆☆

## Objective

Reproduce the documented solution for Zoonn Recording and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download an attachment: If you look closely, the flag is being reflected on his glass! Let's use ffmeg to flip video horizontally: Now, we can barely see the flag. (Flag format: hkcert22{.*?}) We can also use ffmeg to extract every frames! Now we can view the flag frame by frame: Flag: <REDACTED_FLAG>

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Misc/Zoonn-Recording]
└─# unzip zoonn-recording_010be3c3eae392244bb7390a56118972.zip   
Archive:  zoonn-recording_010be3c3eae392244bb7390a56118972.zip
  inflating: 2022-02-02 22.22.22 Zzz 22222222222.mp4

**Expected:** ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Misc/Zoonn-Recording]
└─# ffmpeg -i 2022-02-02\ 22.22.22\ Zzz\ 22222222222.mp4 -vf hflip -c:a copy OUTPUT.mp4

### flag_recovery: Find the flag (command 2)

In this challenge, we can download an attachment: If you look closely, the flag is being reflected on his glass! Let's use ffmeg to flip video horizontally: Now, we can barely see the flag. (Flag format: hkcert22{.*?}) We can also use ffmeg to extract every frames! Now we can view the flag frame by frame: Flag: <REDACTED_FLAG>

Documented artifact:
┌──(root🌸siunam)-[~/…/HKCERT-CTF-2022/Misc/Zoonn-Recording/output]
└─# mkdir output;cd output

┌──(root🌸siunam)-[~/…/HKCERT-CTF-2022/Misc/Zoonn-Recording/output]
└─# ffmpeg -i ../output.mp4 '%04d.png'

**Expected:** ┌──(root🌸siunam)-[~/ctf/HKCERT-CTF-2022/Misc/Zoonn-Recording]
└─# ffmpeg -i 2022-02-02\ 22.22.22\ Zzz\ 22222222222.mp4 -vf hflip -c:a copy OUTPUT.mp4

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HKCERT-CTF-2022/Misc/Zoonn-Recording/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2022/Misc/Zoonn-Recording/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
