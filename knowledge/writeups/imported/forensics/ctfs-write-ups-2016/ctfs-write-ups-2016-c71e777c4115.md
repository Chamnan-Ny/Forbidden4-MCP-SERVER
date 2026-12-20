# CSAW CTF 2016 Quals: Yaar Haar Fiddle Dee Dee

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-219BAE9D6CA7FF97`
> Repository: ctfs/write-ups-2016
> Original path: csaw-ctf-2016-quals/forensics/yaar-haar-fiddle-dee-dee-150/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/csaw-ctf-2016-quals/forensics/yaar-haar-fiddle-dee-dee-150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CSAW CTF 2016 Quals
**Difficulty:** 

## Description

The challenge name, "YAAR HAAR FIDDLE DEE DEE" is a reference to a viral youtube video, as well as a hint. The description is just some of the lyrics of the viral song. The challenge is a pcap of a "conversation" created with python sockets. There 3 base 64 encoded strings, one is just a blob of 100x100 grayscale images, one is an encrypted zip file, and one is an xml file which is formatted to opencv's haar cascade format. Players must seperate out the images, load the haar cascade file with opencv and run it against the images in the file, all of this, as well as the parameters required, are alluded to in the dialog that is also in the pcap. They will also need to draw a square over the ob

## Concept

The challenge name, "YAAR HAAR FIDDLE DEE DEE" is a reference to a viral youtube video, as well as a hint. The description is just some of the lyrics of the viral song. The challenge is a pcap of a "conversation" created with python sockets. There 3 base 64 encoded strings, one is just a blob of 100x100 grayscale images, one is an encrypted zip file, and one is an xml file which is formatted to opencv's haar cascade format. Players must seperate out the images, load the haar cascade file with opencv and run it against the images in the file, all of this, as well as the parameters required, are alluded to in the dialog that is also in the pcap. They will also need to draw a square over the ob

## Objective

Reproduce the documented solution for CSAW CTF 2016 Quals: Yaar Haar Fiddle Dee Dee and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Condensed Solution

## Tools

python, strings, file, binwalk

## Phases

### exploitation: Condensed Solution

extract base64 strings, decode into 3 different files binwalk -e the image blob use opencv python docs to write a haar cascade script identify the jollyroger and use that as the password for the zip cat flag.txt

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `csaw-ctf-2016-quals/forensics/yaar-haar-fiddle-dee-dee-150/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/csaw-ctf-2016-quals/forensics/yaar-haar-fiddle-dee-dee-150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
