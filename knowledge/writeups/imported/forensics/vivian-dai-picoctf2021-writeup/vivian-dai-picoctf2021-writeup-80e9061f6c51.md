# MacroHard WeakEdge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EC6A6C7C4ED1CAF`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Forensics/MacroHard WeakEdge/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/MacroHard%20WeakEdge/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I've hidden a flag in this file. Can you find it? Forensics is fun.pptm

## Concept

I've hidden a flag in this file. Can you find it? Forensics is fun.pptm

## Objective

Reproduce the documented solution for MacroHard WeakEdge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach
- Approach (command 2)

## Tools

python, file, binwalk

## Phases

### analysis: Approach

The best approach to finding files hidden inside other files is binwalk If we perform binwalk "Forensics is fun.pptm" we'll see there's a bunch of .zip) files. We can extract it using binwalk -e "Forensics is fun.pptm" (-e or --extract for extract) Now there's _Forensics is fun.pptm.extracted folder which I will navigate using 7zip. Since there's too many things in 0.zip I decided I might as well automate the search process. I extracted 0.zip then navigated to it in the terminal. The rest was ve

```bash
./ppt/slideMasters/hidden
```

**Expected:** Z m x h Z z o g c G l j b 0 N U R n t E M W R f d V 9 r b j B 3 X 3 B w d H N f c l 9 6 M X A 1 f Q

### analysis: Approach (command 2)

The best approach to finding files hidden inside other files is binwalk If we perform binwalk "Forensics is fun.pptm" we'll see there's a bunch of .zip) files. We can extract it using binwalk -e "Forensics is fun.pptm" (-e or --extract for extract) Now there's _Forensics is fun.pptm.extracted folder which I will navigate using 7zip. Since there's too many things in 0.zip I decided I might as well automate the search process. I extracted 0.zip then navigated to it in the terminal. The rest was ve

```python
s = "Z m x h Z z o g c G l j b 0 N U R n t E M W R f d V 9 r b j B 3 X 3 B w d H N f c l 9 6 M X A 1 f Q"
s = s.split(" ")
print("".join(s))
```

**Expected:** Z m x h Z z o g c G l j b 0 N U R n t E M W R f d V 9 r b j B 3 X 3 B w d H N f c l 9 6 M X A 1 f Q

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Forensics/MacroHard WeakEdge/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/MacroHard%20WeakEdge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
