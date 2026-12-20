# Insomni'hack CTF 2015: iBadMovie Season 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3569687D93516E9`
> Repository: ctfs/write-ups-2015
> Original path: insomni-hack-ctf-2015/mobile/iBadMovie-part1/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/insomni-hack-ctf-2015/mobile/iBadMovie-part1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Insomni Hack CTF 2015
**Difficulty:** 

## Description

by cryptax We are given a zip file which contains an iOS application and 'a copy of folders on the device' (iExplorer path): The strings are base64 encoded. We decode:

## Concept

by cryptax We are given a zip file which contains an iOS application and 'a copy of folders on the device' (iExplorer path): The strings are base64 encoded. We decode:

## Objective

Reproduce the documented solution for Insomni'hack CTF 2015: iBadMovie Season 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file

## Phases

### analysis: Write-up

by cryptax We are given a zip file which contains an iOS application and 'a copy of folders on the device' (iExplorer path): The strings are base64 encoded. We decode:

Documented artifact:
39836648  2015-03-07 00:26   iBadMovie.ipa
        0  2015-03-12 15:12   iExplorer/
        0  2015-03-12 15:12   iExplorer/Documents/
        0  2015-03-12 15:12   iExplorer/Library/
        0  2015-03-12 15:12   iExplorer/Library/Caches/
        0  2015-03-12 15:12   iExplorer/Library/Caches/LaunchImages/
        0  2015-03-12 15:07   iExplorer/Library/Caches/LaunchImages/ch.scrt.iBadMovie/
        0  2015-03-12 15:12   iExplorer/Library/Caches/Snapshots/
        0  2015-03-12 15:12   iExplorer/Library/Caches/Snapshots/ch.scrt.iBadMovie/
        0  2015-03-12 15:12   iExplorer/Library/Caches/Snapshots/ch.scrt.iBadMovie/ch.scrt.iBadMovie/
        0  2015-03-12 15:07   iExplorer/Library/Caches/Snapshots/ch.scrt.iBadMovie/ch.scrt.iBadMovie/downscaled/
        0  2015-03-12 15:07   iExplorer/Library/Preferences/
      103  2015-03-06 16:09   iExplorer/Library/Preferences/ch.scrt.iBadMovie.plist
        0  2015-03-12 15:12   iExplorer/tmp/
        0  2015-03-12 15:07   iExplorer/tmp/MediaCache/

### analysis: Write-up (command 2)

by cryptax We are given a zip file which contains an iOS application and 'a copy of folders on the device' (iExplorer path): The strings are base64 encoded. We decode:

Documented artifact:

	key
	QmxhY2toYXQ=
	password
	SU5Te1RBWUxPUl9TV0lGVH0=

### analysis: Write-up (command 3)

by cryptax We are given a zip file which contains an iOS application and 'a copy of folders on the device' (iExplorer path): The strings are base64 encoded. We decode:

```bash
echo "SU5Te1RBWUxPUl9TV0lGVH0=" | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `insomni-hack-ctf-2015/mobile/iBadMovie-part1/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/insomni-hack-ctf-2015/mobile/iBadMovie-part1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
