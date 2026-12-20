# 9447 CTF 2015: Super Turbo Atomic GIF Converter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FFD74E308B3C2F42`
> Repository: ctfs/write-ups-2015
> Original path: 9447-ctf-2015/web/super-turbo-atomic-gif-converter/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/9447-ctf-2015/web/super-turbo-atomic-gif-converter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

by f0rki When I started working on the challenge, the source was already released and we were give the hint that the flag is in /home/ctf/flag.txt. The first thing I did was take a look at the source code. It's a pretty small web service written in python using flask. It converts a .gif file you send it to a webm file and sends it back to the client. The converted file is removed after the client received it. Actually you can upload any file that ffmpeg can read and ends with .gif and ffmpeg will happily convert it for you. ffmpeg probes the files for certain magic values to detect the filetype. The first thing I noticed was that they use a custom compiled version of ffmpeg: vulnerabilities.

## Concept

by f0rki When I started working on the challenge, the source was already released and we were give the hint that the flag is in /home/ctf/flag.txt. The first thing I did was take a look at the source code. It's a pretty small web service written in python using flask. It converts a .gif file you send it to a webm file and sends it back to the client. The converted file is removed after the client received it. Actually you can upload any file that ffmpeg can read and ends with .gif and ffmpeg will happily convert it for you. ffmpeg probes the files for certain magic values to detect the filetype. The first thing I noticed was that they use a custom compiled version of ffmpeg: vulnerabilities.

## Objective

Reproduce the documented solution for 9447 CTF 2015: Super Turbo Atomic GIF Converter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file

## Phases

### analysis: Write-up

by f0rki When I started working on the challenge, the source was already released and we were give the hint that the flag is in /home/ctf/flag.txt. The first thing I did was take a look at the source code. It's a pretty small web service written in python using flask. It converts a .gif file you send it to a webm file and sends it back to the client. The converted file is removed after the client received it. Actually you can upload any file that ffmpeg can read and ends with .gif and ffmpeg wil

Documented artifact:
FFMPEG = "ffmpeg-2.8.2-64bit-static/ffmpeg"

**Expected:** ffconcat version 1.0
file '/home/ctf/flag.txt'

### analysis: Write-up (command 2)

by f0rki When I started working on the challenge, the source was already released and we were give the hint that the flag is in /home/ctf/flag.txt. The first thing I did was take a look at the source code. It's a pretty small web service written in python using flask. It converts a .gif file you send it to a webm file and sends it back to the client. The converted file is removed after the client received it. Actually you can upload any file that ffmpeg can read and ends with .gif and ffmpeg wil

Documented artifact:
#EXTM3U
#EXT-X-PLAYLIST-TYPE:VOD
#EXT-X-TARGETDURATION:1
#EXT-X-VERSION:3
#EXT-X-MEDIA-SEQUENCE:0
#EXTINF:10.0,
file:///home/ctf/flag.txt
#EXT-X-ENDLIST

**Expected:** ffconcat version 1.0
file '/home/ctf/flag.txt'

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `9447-ctf-2015/web/super-turbo-atomic-gif-converter/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/9447-ctf-2015/web/super-turbo-atomic-gif-converter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
