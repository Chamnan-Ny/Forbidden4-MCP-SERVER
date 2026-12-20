# Hackcon 2015: Watch me surf the internet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-155BC5BE0DD78A49`
> Repository: ctfs/write-ups-2015
> Original path: hackcon-2015/forensics/WatchMeSurfTheInternet/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hackcon-2015/forensics/WatchMeSurfTheInternet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Hackcon 2015
**Difficulty:** 

## Description

by polym This writeup is based on a very good writeup by vimvaders. We are given a gzip compressed pcap that we first uncompress using gunzip spying.pcapng.gz. Looing at the traffic conversation with wireshark or tshark, we notice nothing that stands out. However, the author hid the flag in the source port of some TCP requests. There are several tcp requests that originate from ports such as 10102 or 10114 - all slightly over 10000. If one subtracts 10000 from each of these ports, you'll get a decimal ASCII character string: 102 for f, 114 for r. As the writeup by vimvader suggests, you can solve this programmatically using a simple combination of tshark and python: The flag is IJustMadeYouW

## Concept

by polym This writeup is based on a very good writeup by vimvaders. We are given a gzip compressed pcap that we first uncompress using gunzip spying.pcapng.gz. Looing at the traffic conversation with wireshark or tshark, we notice nothing that stands out. However, the author hid the flag in the source port of some TCP requests. There are several tcp requests that originate from ports such as 10102 or 10114 - all slightly over 10000. If one subtracts 10000 from each of these ports, you'll get a decimal ASCII character string: 102 for f, 114 for r. As the writeup by vimvader suggests, you can solve this programmatically using a simple combination of tshark and python: The flag is IJustMadeYouW

## Objective

Reproduce the documented solution for Hackcon 2015: Watch me surf the internet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python, file, wireshark, tshark

## Phases

### analysis: Write-up

by polym This writeup is based on a very good writeup by vimvaders. We are given a gzip compressed pcap that we first uncompress using gunzip spying.pcapng.gz. Looing at the traffic conversation with wireshark or tshark, we notice nothing that stands out. However, the author hid the flag in the source port of some TCP requests. There are several tcp requests that originate from ports such as 10102 or 10114 - all slightly over 10000. If one subtracts 10000 from each of these ports, you'll get a d

```bash
tshark -r spying.pcapng -Y 'ip.dst == {target_ip}' -T fields -e tcp.srcport | python -c 'import sys; print "".join(chr(int(port) - 10000) for port in sys.stdin.readlines())'
fl46: IJustMadeYouWatchMeSurfTheInternet
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `hackcon-2015/forensics/WatchMeSurfTheInternet/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hackcon-2015/forensics/WatchMeSurfTheInternet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
