# MacroHard WeakEdge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FBBD69A5652641D`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/MacroHard_WeakEdge.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/MacroHard_WeakEdge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

I've hidden a flag in this file. Can you find it? A *.pptm file was attached.

## Concept

I've hidden a flag in this file. Can you find it? A *.pptm file was attached.

## Objective

Reproduce the documented solution for MacroHard WeakEdge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### exploitation: Solution

The attached file is a PowerPoint presentation: Let's start with oletools to check for macros, as the title suggests: Close, but not it. A PowerPoint file is basically just a ZIP file with a different extension and specific content. Let's see what we can find inside: We can't help but notice that the last file is called ppt/slideMasters/hidden. What's that? Looks like base64. The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ olevba Forensics_is_fun.pptm
olevba 0.56.1 on Python 3.9.2 - http://decalage.info/python/oletools
===============================================================================
FILE: Forensics_is_fun.pptm
Type: OpenXML
WARNING  For now, VBA stomping cannot be detected for files in memory
-------------------------------------------------------------------------------
VBA MACRO Module1.bas
in file: ppt/vbaProject.bin - OLE stream: 'VBA/Module1'
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
Sub not_flag()
    Dim not_flag As String
    not_flag = "sorry_but_this_isn't_it"
End Sub
No suspicious keyword or IOC found.
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ file Forensics_is_fun.pptm
Forensics_is_fun.pptm: Microsoft PowerPoint 2007+
...
┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ cat ppt/slideMasters/hidden
Z m x h Z z o g c G l j b 0 N U R n t E M W R f d V 9 r b j B 3 X 3 B w d H N f c l 9 6 M X A 1 f Q

### exploitation: Solution (command 2)

The attached file is a PowerPoint presentation: Let's start with oletools to check for macros, as the title suggests: Close, but not it. A PowerPoint file is basically just a ZIP file with a different extension and specific content. Let's see what we can find inside: We can't help but notice that the last file is called ppt/slideMasters/hidden. What's that? Looks like base64. The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ unzip Forensics_is_fun.pptm
Archive:  Forensics_is_fun.pptm
  inflating: [Content_Types].xml
  inflating: _rels/.rels
  inflating: ppt/presentation.xml
  inflating: ppt/slides/_rels/slide46.xml.rels
  inflating: ppt/slides/slide1.xml
  inflating: ppt/slides/slide2.xml
  inflating: ppt/slides/slide3.xml
  inflating: ppt/slides/slide4.xml
  inflating: ppt/slides/slide5.xml
  inflating: ppt/slides/slide6.xml
  inflating: ppt/slides/slide7.xml
  inflating: ppt/slides/slide8.xml
  inflating: ppt/slides/slide9.xml
  inflating: ppt/slides/slide10.xml
  inflating: ppt/slides/slide11.xml
  inflating: ppt/slides/slide12.xml
  inflating: ppt/slides/slide13.xml
  inflating: ppt/slides/slide14.xml
  inflating: ppt/slides/slide15.xml
  inflating: ppt/slides/slide16.xml
  inflating: ppt/slides/slide17.xml
  inflating: ppt/slides/slide18.xml
  inflating: ppt/slides/slide19.xml
  inflating: ppt/slides/slide20.xml
  inflating: ppt/slides/slide21.xml
  inflating: ppt/slides/slide22.xml
  inflating: ppt/slides/slide23.xml
  inflating: ppt/slides/slide24.xml
  inflating: ppt/slides/slide25.xml
  inflating: ppt/slides/slide26.xml
  inflating: ppt/slides/slide27.xml
  inflating: ppt/slides/slide28.xml
  inflating: ppt/slides/slide29.xml
  inflating: ppt/slides/slide30.xml
  inflating: ppt/slides/slide31.xml
  inflating: ppt/slides/slide32.xml
  inflating: ppt/slides/slide33.xml
  inflating: ppt/slides/slide34.xml
  inflating: ppt/slides/slide35.xml
  inflating: ppt/slides/slide36.xml
  inflating: ppt/slides/slide37.xml
  inflating: ppt/slides/slide38.xml
  inflating: ppt/slides/slide39.xml
  inflating: ppt/slides/slide40.xml
  inflating: ppt/slides/slide41.xml
  inflating: ppt/slides/slide42.xml
  inflating: ppt/slides/slide43.xml
  inflating: ppt/slides/slide44.xml
  inflating: ppt/slides/slide45.xml
  inflating: ppt/slides/slide46.xml
  inflating: ppt/slides/slide47.xml
  inflating: ppt/slides/slide48.xml
  inflating: ppt/slides/slide49.xml
  inflating: ppt/slides/slide50.xml
  inflating: ppt/slides/slide51.xml
  inflating: ppt/slides/slide52.xml
  inflating: ppt/slides/slide53.xml
  inflating: ppt/slides/slide54.xml
  inflating: ppt/slides/slide55.xml
  inflating: ppt/slides/slide56.xml
  inflating: ppt/slides/slide57.xml
  inflating: ppt/slides/slide58.xml
  inflating: ppt/slides/_rels/slide47.xml.rels
  inflating: ppt/slides/_rels/slide48.xml.rels
  inflating: ppt/slides/_rels/slide49.xml.rels
  inflating: ppt/slides/_rels/slide50.xml.rels
  inflating: ppt/slides/_rels/slide32.xml.rels
  inflating: ppt/slides/_rels/slide52.xml.rels
  inflating: ppt/slides/_rels/slide53.xml.rels
  inflating: ppt/slides/_rels/slide54.xml.rels
  inflating: ppt/slides/_rels/slide55.xml.rels
  inflating: ppt/slides/_rels/slide56.xml.rels
  inflating: ppt/slides/_rels/slide57.xml.rels
  inflating: ppt/slides/_rels/slide58.xml.rels
  inflating: ppt/slides/_rels/slide51.xml.rels
  inflating: ppt/slides/_rels/slide13.xml.rels
  in
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ file Forensics_is_fun.pptm
Forensics_is_fun.pptm: Microsoft PowerPoint 2007+
...
┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ cat ppt/slideMasters/hidden
Z m x h Z z o g c G l j b 0 N U R n t E M W R f d V 9 r b j B 3 X 3 B w d H N f c l 9 6 M X A 1 f Q

### exploitation: Solution (command 3)

The attached file is a PowerPoint presentation: Let's start with oletools to check for macros, as the title suggests: Close, but not it. A PowerPoint file is basically just a ZIP file with a different extension and specific content. Let's see what we can find inside: We can't help but notice that the last file is called ppt/slideMasters/hidden. What's that? Looks like base64. The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ cat ppt/slideMasters/hidden | tr -d " " | base64 -d
flag: <REDACTED_FLAG>base64: invalid input
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ file Forensics_is_fun.pptm
Forensics_is_fun.pptm: Microsoft PowerPoint 2007+
...
┌──(user@kali)-[/media/sf_CTFs/pico/MacroHard_WeakEdge]
└─$ cat ppt/slideMasters/hidden
Z m x h Z z o g c G l j b 0 N U R n t E M W R f d V 9 r b j B 3 X 3 B w d H N f c l 9 6 M X A 1 f Q

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/MacroHard_WeakEdge.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/MacroHard_WeakEdge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
