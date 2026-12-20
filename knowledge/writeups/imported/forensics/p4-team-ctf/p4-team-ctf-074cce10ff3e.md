# Ghost in the flash (forensics/stegano, 4 solved, 416p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C80428F99D6544E`
> Repository: p4-team/ctf
> Original path: 2018-07-21-ctfzone-quals/for_ghost/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-21-ctfzone-quals/for_ghost/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2018 07 21 Ctfzone Quals
**Difficulty:** 

## Description

Public 2018 07 21 ctfzone quals write-up for Ghost in the flash (forensics/stegano, 4 solved, 416p).

## Concept

Public 2018 07 21 ctfzone quals write-up for Ghost in the flash (forensics/stegano, 4 solved, 416p).

## Objective

Reproduce the documented solution for Ghost in the flash (forensics/stegano, 4 solved, 416p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, audacity

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Alice sent Bob a package with a flash drive.
Bob thinks there is a message hidden on it but he couldn't find it.
The only clue is the mysterious inscription on the envelope:
"Hear the voice of the future and remember: there are shadows because there are hills."
Help Bob read the message!

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** $ mkvinfo /media/GHOST_FLASH/Ghost_In_The_Shell_-_ Identity_in_Space.mkv
[...]
| + Track
|  + Track number: 3 (track ID for mkvmerge & mkvextract: 2)
|  + Track UID: 3
|  + Lacing flag: 0
|  + Language: und
|  + Default track flag: 0
|  + Codec ID: A_PCM/INT/LIT
|  + Track type: audio
|  + Audio track
|   + Channels: 1
|   + Sampling frequency: 2000
|   + Bit depth: 16
[...]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** $ mkvextract /media/GHOST_FLASH/Ghost_In_The_Shell_-_\ Identity_in_Space.mkv tracks 2:./track_2.wav

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
UEsDBDMAAQBjAAUcrUwAAAAAzgAAANoAAAASAAsAYW5vdGhlcl9jYXN0bGUudHh0AZkHAAIAQUUDDADtiBBDwn9aPh4PGNA5rPdc/hzpopn5YZ9wTG/+H1D/9PBlIYqQWVHs5DgCtgBVTsDIpK73Lw3QhJygDbqd0pkXPTjxKS7Vo8vUuIMyQddXnxFBe31X4dhRW+rIqQANSS24UtXsMYryWVCVBT+0A5qrfv87f+6afcN+zpmtLdlJ9Kep1ps7TfBEFSwyuVXxJjfYMwc27e4S+EoGkDjoSxc/32B9QG74mylR6bhyLJ/wexxSfBGXEL1V7bE+DccMGrBpdzZ6S+QLTWhf0tIuzVBLAQI/ADMAAQBjAAUcrUwAAAAAzgAAANoAAAASAC8AAAAAAAAAICAAAAAAAABhbm90aGVyX2Nhc3RsZS50eHQKACAAAAAAAAEAGAAF64PTUerTAede9Vk+6tMB5171WT7q0wEBmQcAAgBBRQMMAFBLBQYAAAAAAQABAG8AAAAJAQAAAAA=

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** 7h47'5_411_i7_i5:_inf0rm47i0n._3v3n_4_5imu1473d_3xp3ri3nc3_0r_4_dr34m;_5imu174n30u5_r341i7y_4nd_f4n745y._4ny_w4y_y0u_100k_47_i7,_411_7h3_inf0rm47i0n_7h47_4_p3r50n_4ccumu14735_in_4_1if37im3_i5_ju57_4_dr0p_in_7h3_buck37.

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-21-ctfzone-quals/for_ghost/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-21-ctfzone-quals/for_ghost/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
