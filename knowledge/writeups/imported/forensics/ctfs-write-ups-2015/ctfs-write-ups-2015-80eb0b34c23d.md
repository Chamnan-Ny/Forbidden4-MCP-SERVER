# MMA-CTF-2015: stream

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0840F7FCC7A22BA3`
> Repository: ctfs/write-ups-2015
> Original path: mma-ctf-2015/forensics/stream-100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/forensics/stream-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Mma CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: We are given a pcap-ng file that contains several TCP requests, as well as HTTP and others: Looking at the TCP Stream in wireshark (Analyze -> Follow -> TCP Stream), we see that someone watched a mms stream (Content-Type application/x-mms-framed) via a Media Player (User-Agent NSPlayer - NetShow Media Player): We can extract this stream using wireshark - File -> Export Objects -> HTTP and e.g. save it as stream.afs. Afterwards, we can watch the stream using vlc by doing following steps: Move the stream stream.afs to a new folder, e.g. streamcontent. cd to it. Host the content locally using php -S 127.0.0.1:8080 -t . Start vlc, open a netw

## Concept

by polym This writeup is based on following writeups: We are given a pcap-ng file that contains several TCP requests, as well as HTTP and others: Looking at the TCP Stream in wireshark (Analyze -> Follow -> TCP Stream), we see that someone watched a mms stream (Content-Type application/x-mms-framed) via a Media Player (User-Agent NSPlayer - NetShow Media Player): We can extract this stream using wireshark - File -> Export Objects -> HTTP and e.g. save it as stream.afs. Afterwards, we can watch the stream using vlc by doing following steps: Move the stream stream.afs to a new folder, e.g. streamcontent. cd to it. Host the content locally using php -S 127.0.0.1:8080 -t . Start vlc, open a netw

## Objective

Reproduce the documented solution for MMA-CTF-2015: stream and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, wireshark, tshark

## Phases

### analysis: Write-up

by polym This writeup is based on following writeups: We are given a pcap-ng file that contains several TCP requests, as well as HTTP and others: Looking at the TCP Stream in wireshark (Analyze -> Follow -> TCP Stream), we see that someone watched a mms stream (Content-Type application/x-mms-framed) via a Media Player (User-Agent NSPlayer - NetShow Media Player): We can extract this stream using wireshark - File -> Export Objects -> HTTP and e.g. save it as stream.afs. Afterwards, we can watch t

```bash
tshark -r stream-ae909d8550c45e47b3c888c3c35ce5a6699de5390968e91b53a718d73c237718 | awk '{print $7}' | sort | uniq -c | sort -n
   2 HTTP
   3 NBNS
  33 STP
 516 TCP
```

**Expected:** we see that someone watched a mms stream (Content-Type application/x-mms-framed) via a Media Player (User-Agent NSPlayer - NetShow Media Player): We can extract this stream using wireshark - File -> Export Objects -> HTTP and e.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `mma-ctf-2015/forensics/stream-100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/mma-ctf-2015/forensics/stream-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
