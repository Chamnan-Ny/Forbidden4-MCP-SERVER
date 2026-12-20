# steg170 gife up now

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD320D50BE5562C1`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/steg170-gife-up-now/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/steg170-gife-up-now/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

gife up now is an animated gif with QR codes, the frames themselves are used to encode two different messages in two different ways.

## Concept

gife up now is an animated gif with QR codes, the frames themselves are used to encode two different messages in two different ways.

## Objective

Reproduce the documented solution for steg170 gife up now and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Phases

### exploitation: Solution

To start off, we read off the QR codes in the images, and get something like the following: The first thing we recovered was the tap code, which the youtube link and word faucet presumably hinted towards. There are 89 total frames in the image, but only 26 unique QR codes, looking at the repeated QR codes: dotdootdotdyt. After a few hints and poking the organizers, we were also able to get the first part of the key, which was simply Morse code. Each frame is on the screen for 400ms or 500ms, so

Documented artifact:
two parts all lower
add 9447{ to start and { to the end
first looks like '7do'
cut off 450ms
second like https://www.youtube.com/watch?v=5xxTkB5bGy4
like faucet script

**Expected:** identify -format "%T\n" gife-f97a0c3eb838999e25dbda2d1f469674.gif | tr -d '\n' | tr -d '0' | tr '54' '-.'

### exploitation: Solution (command 2)

To start off, we read off the QR codes in the images, and get something like the following: The first thing we recovered was the tap code, which the youtube link and word faucet presumably hinted towards. There are 89 total frames in the image, but only 26 unique QR codes, looking at the repeated QR codes: dotdootdotdyt. After a few hints and poking the organizers, we were also able to get the first part of the key, which was simply Morse code. Each frame is on the screen for 400ms or 500ms, so

Documented artifact:
for x in `seq 0 88`; do zbarimg gif_$(printf "%02d" $x).gif 2>/dev/null; done  | cut -d ':' -f 2-100 | uniq -c | awk '{print $1}' | tr -d '\n' | perl -p -e 's/(..)/\1 /g'

**Expected:** identify -format "%T\n" gife-f97a0c3eb838999e25dbda2d1f469674.gif | tr -d '\n' | tr -d '0' | tr '54' '-.'

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/steg170-gife-up-now/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/steg170-gife-up-now/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
