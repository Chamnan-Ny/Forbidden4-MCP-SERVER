# Shark Attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60FFECE56C241ABA`
> Repository: ZeroDaysCTF/ZeroDaysCTF_2025_Public
> Original path: Warmup/Forensics/Shark Attack/solution.md
> Source: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Warmup/Forensics/Shark%20Attack/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** ZeroDaysCTF 2025 Public
**Difficulty:** 

## Description

Since this is a pcapng file we can utilize a very famous tool like wireshark to open it. The network capture is quite tiny, reading the challenge description it mentions something about images. If we take a look at http packets we can see 4 images being downloaded from a server one being named flag.png, to extract it we can go to File -> Export Objects -> HTTP and extract the flag.

## Concept

Since this is a pcapng file we can utilize a very famous tool like wireshark to open it. The network capture is quite tiny, reading the challenge description it mentions something about images. If we take a look at http packets we can see 4 images being downloaded from a server one being named flag.png, to extract it we can go to File -> Export Objects -> HTTP and extract the flag.

## Objective

Reproduce the documented solution for Shark Attack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, wireshark

## Phases

### exploitation: Solution

Since this is a pcapng file we can utilize a very famous tool like wireshark to open it. The network capture is quite tiny, reading the challenge description it mentions something about images. If we take a look at http packets we can see 4 images being downloaded from a server one being named flag.png, to extract it we can go to File -> Export Objects -> HTTP and extract the flag.

## Source

- Repository: `ZeroDaysCTF/ZeroDaysCTF_2025_Public`
- Path: `Warmup/Forensics/Shark Attack/solution.md`
- Commit: `5cd356dda8f8fd43c467819821f199347cd6bb27`
- URL: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Warmup/Forensics/Shark%20Attack/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
