# ctf.infosecinstitute.com

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67154E3383655D8D`
> Repository: mzet-/ctf-writeups
> Original path: ctf.infosecinstitute.com/README.md
> Source: https://github.com/mzet-/ctf-writeups/blob/064909ec5c7f2efd92b7d3a78744dddf7d91b8af/ctf.infosecinstitute.com/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ctf.infosecinstitute.com
**Difficulty:** 

## Description

Dependencies: zbar-tools bsdgames flag: INFOSECFLAGISMORSING

## Concept

Dependencies: zbar-tools bsdgames flag: INFOSECFLAGISMORSING

## Objective

Reproduce the documented solution for ctf.infosecinstitute.com and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Level 1
- Level 2
- Level 3
- Level 4

## Tools

curl, wget, python, strings, file, steghide, wireshark, openssl, audacity

## Phases

### analysis: Level 1

flag: infosec_flagis_welcome

```bash
curl -s http://ctf.infosecinstitute.com/levelone.php | grep flag
```

### analysis: Level 2

flag: infosec_flagis_wearejuststarting

```bash
curl -s http://ctf.infosecinstitute.com/leveltwo.php | grep img
curl -s http://ctf.infosecinstitute.com/img/leveltwo.jpeg | openssl base64 -d
```

### analysis: Level 3

Dependencies: zbar-tools bsdgames flag: INFOSECFLAGISMORSING

```bash
curl -s http://ctf.infosecinstitute.com/levelthree.php | grep img
wget http://ctf.infosecinstitute.com/img/qrcode.png
zbarimg -q --raw qrcode.png | morse -ds
```

### analysis: Level 4

flag: infosec_flagis_welovecookies

Documented artifact:
$ alias rot13="tr '[A-Za-z]' '[N-ZA-Mn-za-m]'"; curl -vvv http://ctf.infosecinstitute.com/levelfour.php 2>&1 | grep Set-Cookie | awk '{print $3}' | rot13

### analysis: Level 5

Dependencies: steghide flag: infosec_flagis_stegaliens

```bash
curl -s http://ctf.infosecinstitute.com/levelfive.php | grep img
wget http://ctf.infosecinstitute.com/img/aliens.jpg
steghide --extract -q -p '' -sf aliens.jpg -xf - | python3 -c "import binascii; x=int(input(),2); print(binascii.unhexlify('%x' % x))"
```

### analysis: Level 6

flag: infosec_flagis_sniffed

```bash
wget http://ctf.infosecinstitute.com/misc/sharkfin.pcap
strings sharkfin.pcap | head -1 | xxd -p -r
```

### analysis: Level 7

flag: infosec_flagis_youfoundit

```bash
curl -s -v http://ctf.infosecinstitute.com/levelseven.php 2>&1 | grep 200 | awk '{print $4}' | openssl base64 -d
```

### analysis: Level 8

flag: infosec_flagis_0x1a

```bash
wget http://ctf.infosecinstitute.com/misc/app.exe
strings app.exe | grep flag
```

### analysis: Level 9

Perform the documented Level 9 step.

Documented artifact:
$ lynx -dump -listonly http://www.google.com/search?q='Cisco IDS default password' | grep cisco | head -1 | awk '{print $2}' | lynx -dump - | grep 'default password'
$ curl -s --data 'username=root&password=<REDACTED_SECRET>' http://ctf.infosecinstitute.com/levelnine.php | grep alert | grep -o "'.*'" | sed "s/'//g" | rev

### analysis: Level 10

Dependencies: audacity flag: infosec_flagis_found

```bash
wget http://ctf.infosecinstitute.com/misc/Flag.wav
audacity Flag.wav
(audacity GUI) Adjust 'Playback speed' to hear recognizable audio
```

### analysis: Level 11

flag: infosec_flagis_powerslide

```bash
curl -s http://ctf.infosecinstitute.com/leveleleven.php | grep img
wget http://ctf.infosecinstitute.com/img/php-logo-virus.jpg
strings php-logo-virus.jpg | head -3 | tail -1 | awk -F'_' '{print $3}' | base64 -d
```

### analysis: Level 12

flag: infosec_flagis_heyimnotacolor

Documented artifact:
$ diff -u <(curl -s http://ctf.infosecinstitute.com/leveleleven.php) <(curl -s http://ctf.infosecinstitute.com/leveltwelve.php) | grep design | grep -o '".*"' | awk '{print $1}' | sed 's/"//g'
$ curl -s 'http://ctf.infosecinstitute.com/css/design.css' | grep color | awk '{print $2}' | xxd -r -p

## Source

- Repository: `mzet-/ctf-writeups`
- Path: `ctf.infosecinstitute.com/README.md`
- Commit: `064909ec5c7f2efd92b7d3a78744dddf7d91b8af`
- URL: https://github.com/mzet-/ctf-writeups/blob/064909ec5c7f2efd92b7d3a78744dddf7d91b8af/ctf.infosecinstitute.com/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
