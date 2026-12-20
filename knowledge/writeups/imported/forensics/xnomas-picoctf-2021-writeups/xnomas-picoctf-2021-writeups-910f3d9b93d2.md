# Weird File

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14C91B4F9B9B8F4C`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Weird_File/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Weird_File/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

After clicking the link a Word document weird.docm is downloaded. Now a little known fact (for some), almost everything that is MS proprietary is just XML and zip (some of you might be pulling your hair, but hey... I think the description works). So what could we do with this? Sure, you could just run file, binwalk and strings. Or! Just use 7z (you can even download it for WIndows). So what did we extract?

## Concept

After clicking the link a Word document weird.docm is downloaded. Now a little known fact (for some), almost everything that is MS proprietary is just XML and zip (some of you might be pulling your hair, but hey... I think the description works). So what could we do with this? Sure, you could just run file, binwalk and strings. Or! Just use 7z (you can even download it for WIndows). So what did we extract?

## Objective

Reproduce the documented solution for Weird File and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Word document
- Word document (command 2)
- Finding the weird stuff
- Finding the weird stuff (command 2)

## Tools

python, strings, file, binwalk

## Phases

### analysis: Word document

After clicking the link a Word document weird.docm is downloaded. Now a little known fact (for some), almost everything that is MS proprietary is just XML and zip (some of you might be pulling your hair, but hey... I think the description works). So what could we do with this? Sure, you could just run file, binwalk and strings. Or! Just use 7z (you can even download it for WIndows). So what did we extract?

```bash
7z x weird.docm
```

### analysis: Word document (command 2)

After clicking the link a Word document weird.docm is downloaded. Now a little known fact (for some), almost everything that is MS proprietary is just XML and zip (some of you might be pulling your hair, but hey... I think the description works). So what could we do with this? Sure, you could just run file, binwalk and strings. Or! Just use 7z (you can even download it for WIndows). So what did we extract?

```bash
ls
'[Content_Types].xml'   customXml   docProps   _rels   weird.docm   word
```

### analysis: Finding the weird stuff

In word, powerpoint and other documents you can use macros. This allows evil leet h4x0rs to embed code in your word document that will execute (unless you have macros switched off, which you should!). Maybe this is the case here as well?

```bash
ls *
'[Content_Types].xml'   weird.docm

customXml:
item1.xml  itemProps1.xml  _rels

docProps:
app.xml  core.xml

_rels:

word:
document.xml  fontTable.xml  _rels  settings.xml  styles.xml  theme  vbaData.xml  vbaProject.bin  webSettings.xml
```

### analysis: Finding the weird stuff (command 2)

In word, powerpoint and other documents you can use macros. This allows evil leet h4x0rs to embed code in your word document that will execute (unless you have macros switched off, which you should!). Maybe this is the case here as well?

```bash
strings vbaProject.bin
%RL9
Macros can run any program
Title
world!
some text
llow
Couldn't run python script!
Ret_Val = Shell("python -c 'print(\"cGljb0NURnttNGNyMHNfcl9kNG5nM3IwdXN9\")'" & " " & Args, vbNormalFocus)
Attribut
e VB_Nam
e = "Thi
sDocumen
1Normal.
...
...
...
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Weird_File/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Weird_File/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
