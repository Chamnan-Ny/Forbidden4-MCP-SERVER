# UIU CTF 2015: ovaltine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6C18348F857AEDC`
> Repository: ctfs/write-ups-2015
> Original path: uiuctf-2015/network/ovaltine/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/uiuctf-2015/network/ovaltine/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Uiuctf 2015
**Difficulty:** 

## Description

by bobbyblues The challenge consists in a pcap file containing network traffic. Most of it is encrypted, but a few TCP streams are here, and we quickly find emails exchanged about joining the Little Orphan Annie fanclub. By exporting the HTTP objects from the capture we can retrieve those emails and find two interesting ones. The first one is : The second interesting email does not give information on how the messages has been encrypted: Indeed, decoding the message using base46 yields:

## Concept

by bobbyblues The challenge consists in a pcap file containing network traffic. Most of it is encrypted, but a few TCP streams are here, and we quickly find emails exchanged about joining the Little Orphan Annie fanclub. By exporting the HTTP objects from the capture we can retrieve those emails and find two interesting ones. The first one is : The second interesting email does not give information on how the messages has been encrypted: Indeed, decoding the message using base46 yields:

## Objective

Reproduce the documented solution for UIU CTF 2015: ovaltine and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

by bobbyblues The challenge consists in a pcap file containing network traffic. Most of it is encrypted, but a few TCP streams are here, and we quickly find emails exchanged about joining the Little Orphan Annie fanclub. By exporting the HTTP objects from the capture we can retrieve those emails and find two interesting ones. The first one is : The second interesting email does not give information on how the messages has been encrypted: Indeed, decoding the message using base46 yields:

Documented artifact:
Ralphie,

Set your ring to shift 8!

The message is: ZMUMUJMZ BW LZQVS GWCZ WDITBQVM!

Annie

**Expected:** REMEMBER TO DRINK YOUR OVALTINE!

### analysis: Write-up (command 2)

by bobbyblues The challenge consists in a pcap file containing network traffic. Most of it is encrypted, but a few TCP streams are here, and we quickly find emails exchanged about joining the Little Orphan Annie fanclub. By exporting the HTTP objects from the capture we can retrieve those emails and find two interesting ones. The first one is : The second interesting email does not give information on how the messages has been encrypted: Indeed, decoding the message using base46 yields:

Documented artifact:
Ralphie,

The secret message this week uses a new type of encoding!

The message is: ZmxhZ3todHRwczovL3d3dy55b3V0dWJlLmNvbS93YXRjaD92PXpkQV9fMnRL
b0lVfQ==

Annie

**Expected:** REMEMBER TO DRINK YOUR OVALTINE!

### analysis: Write-up (command 3)

by bobbyblues The challenge consists in a pcap file containing network traffic. Most of it is encrypted, but a few TCP streams are here, and we quickly find emails exchanged about joining the Little Orphan Annie fanclub. By exporting the HTTP objects from the capture we can retrieve those emails and find two interesting ones. The first one is : The second interesting email does not give information on how the messages has been encrypted: Indeed, decoding the message using base46 yields:

Documented artifact:
<REDACTED_FLAG>

**Expected:** REMEMBER TO DRINK YOUR OVALTINE!

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `uiuctf-2015/network/ovaltine/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/uiuctf-2015/network/ovaltine/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
