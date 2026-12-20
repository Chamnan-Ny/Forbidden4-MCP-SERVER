# CSAW CTF 2016 Quals: Watchword

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6758AA72747F05D3`
> Repository: ctfs/write-ups-2016
> Original path: csaw-ctf-2016-quals/forensics/watchword-250/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/csaw-ctf-2016-quals/forensics/watchword-250/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CSAW CTF 2016 Quals
**Difficulty:** 

## Description

The description "canned" hints toward the file having more files within it. powpow.mp4 has a png appended to it. The description "epic hidden snek flavored" hints at the module stepic. Using stepic to write the output to a different file reveals a jpg. powpow.mp4 's properties show that the Artist is Stefan Hetzl, the Title is aHR0cDovL3N0ZWdoaWRlLnNvdXJjZWZvcmdlLm5ldC8=, and the file was last modified October 09, 2003 (the last update to the steghide website). This points to steghide, since the title is base64 for steghide's website. The title of the challenge is "Watchword", which is a synonym for password. Using steghide and the password "password" on the jpg reveals a text file. The text

## Concept

The description "canned" hints toward the file having more files within it. powpow.mp4 has a png appended to it. The description "epic hidden snek flavored" hints at the module stepic. Using stepic to write the output to a different file reveals a jpg. powpow.mp4 's properties show that the Artist is Stefan Hetzl, the Title is aHR0cDovL3N0ZWdoaWRlLnNvdXJjZWZvcmdlLm5ldC8=, and the file was last modified October 09, 2003 (the last update to the steghide website). This points to steghide, since the title is base64 for steghide's website. The title of the challenge is "Watchword", which is a synonym for password. Using steghide and the password "password" on the jpg reveals a text file. The text

## Objective

Reproduce the documented solution for CSAW CTF 2016 Quals: Watchword and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Condensed Solution

## Tools

python, file, steghide, foremost

## Phases

### exploitation: Condensed Solution

Perform the documented Condensed Solution step.

```bash
foremost powpow.mp4
stepic -i output/png/00001069.png -d > thing
steghide extract -sf thing.jpg -p password
cat base64.txt
python3
>>> import base64
>>> base64.b85decode(b'W^7?+dsk&3VRB_4W^-?2X=QYIEFgDfAYpQ4AZBT9VQg%9AZBu9Wh@|fWgua4Wgup0ZeeU}c_3kTVQXa}eE')
b'<REDACTED_FLAG>'
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `csaw-ctf-2016-quals/forensics/watchword-250/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/csaw-ctf-2016-quals/forensics/watchword-250/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
