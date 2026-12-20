# Internetwache CTF 2016 : Procrastination

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C782A5F43AE89B6`
> Repository: ctfs/write-ups-2016
> Original path: internetwache-ctf-2016/crypto/procrastination-80/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/crypto/procrastination-80/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Internetwache CTF 2016
**Difficulty:** 

## Description

by LosFuzzys Given was a website including a song.webm file. Running mediainfo got us the hint, that there is a second audio trace inside the file. We used ffmpeg to receive the audio file in wav format: After listening to it, we concluded that it must be some dial-up noise. So we ran some DTMF analysis. This gave us some numbers separated by zeros: We knew that it must be something like IW{..}. So we looked in the ASCII Table and saw that this must be some OCT representation. So the flag was <REDACTED_FLAG>.

## Concept

by LosFuzzys Given was a website including a song.webm file. Running mediainfo got us the hint, that there is a second audio trace inside the file. We used ffmpeg to receive the audio file in wav format: After listening to it, we concluded that it must be some dial-up noise. So we ran some DTMF analysis. This gave us some numbers separated by zeros: We knew that it must be something like IW{..}. So we looked in the ASCII Table and saw that this must be some OCT representation. So the flag was <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for Internetwache CTF 2016 : Procrastination and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

by LosFuzzys Given was a website including a song.webm file. Running mediainfo got us the hint, that there is a second audio trace inside the file. We used ffmpeg to receive the audio file in wav format: After listening to it, we concluded that it must be some dial-up noise. So we ran some DTMF analysis. This gave us some numbers separated by zeros: We knew that it must be something like IW{..}. So we looked in the ASCII Table and saw that this must be some OCT representation. So the flag was IW

**Expected:** ffmpeg -i song.webm -map 0:2 out.wav
...
multimon-ng -t wav -a DTMF out.wav
...
111 127 173 104 122 60 116 63 123 137 127 61 124 110 137 120 110 60 116 63 123

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `internetwache-ctf-2016/crypto/procrastination-80/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/crypto/procrastination-80/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
