# CONFidence DS CTF Teaser: Stegano50

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28D3C69940FD197A`
> Repository: ctfs/write-ups-2014
> Original path: confidence-ds-ctf-teaser/stegano50/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/confidence-ds-ctf-teaser/stegano50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Confidence Ds CTF Teaser
**Difficulty:** 

## Description

We’re provided with a PDF file that mostly contains some _lorem ipsum_ filler text. The document has a watermark saying “No Flag Here!” and also contains this teaser: In facilisis et tortor commodo aliquam[ Your flag is not here ]olestie bibendum, leo nisi porttitor massa, id accumsan sapien libero id tellus. Let’s take a look at the PDF’s meta data. The ‘keywords’ section seems interesting. Let’s base64-decode Tm9wZSAsIG5vdCBoZXJlIDspCg==: That would’ve been too easy! Moving on, the ‘title’ and ‘producer’ fields seem to hint that Morse code is somehow involved. The ‘subject’ field looks like an example of using the tr command: tr AB .- means “replace all instances of A with . and all instan

## Concept

We’re provided with a PDF file that mostly contains some _lorem ipsum_ filler text. The document has a watermark saying “No Flag Here!” and also contains this teaser: In facilisis et tortor commodo aliquam[ Your flag is not here ]olestie bibendum, leo nisi porttitor massa, id accumsan sapien libero id tellus. Let’s take a look at the PDF’s meta data. The ‘keywords’ section seems interesting. Let’s base64-decode Tm9wZSAsIG5vdCBoZXJlIDspCg==: That would’ve been too easy! Moving on, the ‘title’ and ‘producer’ fields seem to hint that Morse code is somehow involved. The ‘subject’ field looks like an example of using the tr command: tr AB .- means “replace all instances of A with . and all instan

## Objective

Reproduce the documented solution for CONFidence DS CTF Teaser: Stegano50 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, pdfinfo

## Phases

### analysis: Write-up

We’re provided with a PDF file that mostly contains some _lorem ipsum_ filler text. The document has a watermark saying “No Flag Here!” and also contains this teaser: In facilisis et tortor commodo aliquam[ Your flag is not here ]olestie bibendum, leo nisi porttitor massa, id accumsan sapien libero id tellus. Let’s take a look at the PDF’s meta data. The ‘keywords’ section seems interesting. Let’s base64-decode Tm9wZSAsIG5vdCBoZXJlIDspCg==: That would’ve been too easy! Moving on, the ‘title’ and

```bash
pdfinfo stegano50.pdf
Title:          polar bear during a snow storm
Subject:        
Keywords:       Could this be the flag? : Tm9wZSAsIG5vdCBoZXJlIDspCg==
Author:         KeiDii
Creator:        LaTeX /o/
Producer:       find mr.morse text
CreationDate:   Thu Mar 13 22:33:50 2014
ModDate:        Thu Mar 13 22:33:50 2014
Tagged:         no
Form:           none
Pages:          1
Encrypted:      no
Page size:      595.276 x 841.89 pts (A4)
File size:      38742 bytes
Optimized:      no
PDF version:    1.5
```

**Expected:** CONGRATULATIONS,FLAG:1NV151BL3M3554G3

### analysis: Write-up (command 2)

We’re provided with a PDF file that mostly contains some _lorem ipsum_ filler text. The document has a watermark saying “No Flag Here!” and also contains this teaser: In facilisis et tortor commodo aliquam[ Your flag is not here ]olestie bibendum, leo nisi porttitor massa, id accumsan sapien libero id tellus. Let’s take a look at the PDF’s meta data. The ‘keywords’ section seems interesting. Let’s base64-decode Tm9wZSAsIG5vdCBoZXJlIDspCg==: That would’ve been too easy! Moving on, the ‘title’ and

Documented artifact:
$ base64 --decode <<< 'Tm9wZSAsIG5vdCBoZXJlIDspCg=='
Nope , not here ;)

**Expected:** CONGRATULATIONS,FLAG:1NV151BL3M3554G3

### analysis: Write-up (command 3)

We’re provided with a PDF file that mostly contains some _lorem ipsum_ filler text. The document has a watermark saying “No Flag Here!” and also contains this teaser: In facilisis et tortor commodo aliquam[ Your flag is not here ]olestie bibendum, leo nisi porttitor massa, id accumsan sapien libero id tellus. Let’s take a look at the PDF’s meta data. The ‘keywords’ section seems interesting. Let’s base64-decode Tm9wZSAsIG5vdCBoZXJlIDspCg==: That would’ve been too easy! Moving on, the ‘title’ and

```bash
pdftotext stegano50.pdf
```

**Expected:** CONGRATULATIONS,FLAG:1NV151BL3M3554G3

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `confidence-ds-ctf-teaser/stegano50/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/confidence-ds-ctf-teaser/stegano50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
