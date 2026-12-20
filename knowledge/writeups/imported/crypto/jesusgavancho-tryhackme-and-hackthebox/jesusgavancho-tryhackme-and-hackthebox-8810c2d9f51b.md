# The Great Escape

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53E9937C637B93D7`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: The Great Escape.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/The%20Great%20Escape.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

Our devs have created an awesome new site. Can you break out of the sandbox?

## Concept

Our devs have created an awesome new site. Can you break out of the sandbox?

## Objective

Reproduce the documented solution for The Great Escape and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- A Simple Webapp
- Root! Root?
- The Great Escape

## Tools

nmap, feroxbuster, dirb, curl, python, strings, file, hydra, openssl, git, docker

## Phases

### analysis: A Simple Webapp

Start off with a simple webapp. Can you find the hidden flag? Answer the questions below Find the flag hidden in the webapp Some well known files may offer some help <REDACTED_FLAG>*

**Expected:** ┌──(witty㉿kali)-[~/Downloads]
└─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn
.----. .-. .-. .----..---.  .----. .---.   .--.  .-. .-.
| {}  }| { } |{ {__ {_   _}{ {__  /  ___} / {} \ |  `| |
| .-. \| {_} |.-._} } | |  .-._} }\     }/  /\  \| |\  |
`-' `-'`-----'`----'  `-'  `----'  `---' `-'  `-'`-' `-'
The Modern Day Port Scanner.
________________________________________
: https://discord.gg/GFrQsGy           :
: https://github.com/RustScan/RustScan :
 --------------------------------------
🌍HACK THE PLANET🌍

[~] The config file is expected to be at "/home/witty/.rustscan.toml"
[~] Automatically increasing ulimit value to 5500.
[!] File limit is lower than default batch size. Consider upping with --ulimit. May cause harm to sensitive servers
Open {target_ip}:22
Open {target_ip}:80
[~] Starting Script(s)
[>] Script to be run Some("nmap -vvv -p {{port}} {{ip}}")

Host discovery disabled (-Pn). All addresses will be marked 'up' and scan times may be slower.
[~] Starting

### analysis: Root! Root?

There's a flag hidden by root on one of the machines. Can you find it? Answer the questions below Find the root flag? Silly devs leaving their backups lying around... <REDACTED_FLAG>*

**Expected:** http://{target_ip}/exif-util/

uploading an img

        EXIF:
----------------------
[JPEG] Compression Type - Baseline
[JPEG] Data Precision - 8 bits
[JPEG] Image Height - 533 pixels
[JPEG] Image Width - 800 pixels
[JPEG] Number of Components - 3
[JPEG] Component 1 - Y component: Quantization table 0, Sampling factors 2 horiz/2 vert
[JPEG] Component 2 - Cb component: Quantization table 1, Sampling factors 1 horiz/1 vert
[JPEG] Component 3 - Cr component: Quantization table 1, Sampling factors 1 horiz/1 vert
[JFIF] Version - 1.1
[JFIF] Resolution Units - none
[JFIF] X Resolution - 1 dot
[JFIF] Y Resolution - 1 dot
[JFIF] Thumbnail Width Pixels - 0
[JFIF] Thumbnail Height Pixels - 0
[ICC Profile] Profile Size - 524
[ICC Profile] CMM Type - lcms
[ICC Profile] Version - 2.1.0
[ICC Profile] Class - Display Device
[ICC Profile] Color space - RGB 
[ICC Profile] Profile Connection Space - XYZ 
[ICC Profile] Profile Date/Time - 2012:01:25 03:41:57
[ICC Profile] Signature - acsp
[ICC Profile]

### analysis: The Great Escape

You thought you had root. But the root on a docker container isn't all that helpful. Find the secret flag Answer the questions below Find the real root flag <REDACTED_FLAG>* [[Lookback]]

**Expected:** ┌──(witty㉿kali)-[~/Downloads]
└─$ cat knock_port.sh
#! /bin/bash

curl http://{target_ip}:42 -m 1
sleep 1
curl http://{target_ip}:1337 -m 1
sleep 1
curl http://{target_ip}:10420 -m 1
sleep 1
curl http://{target_ip}:6969 -m 1
sleep 1
curl http://{target_ip}:63000 -m 1

┌──(witty㉿kali)-[~/Downloads]
└─$ man curl | grep '\--max-time'
              See also -m, --max-time.
              See also -m, --max-time and --connect-timeout. Added in 7.59.0.
              See also --no-keepalive and -m, --max-time.
       -m, --max-time 
              If -m, --max-time is provided several times, the last set value will be used.
               curl --max-time 10 https://example.com
               curl --max-time 2.92 https://example.com
              single request's maximum time, use -m, --max-time. Set this option  to  zero  to
              See also -y, --speed-time, --limit-rate and -m, --max-time.

┌──(witty㉿kali)-[~/Downloads]
└─$ bash knock_port.sh 
curl: (7) Failed t

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `The Great Escape.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/The%20Great%20Escape.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
