# Weird File

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C068A4C9A486F688`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Forensics/Weird File/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/Weird%20File/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

What could go wrong if we let Word documents run programs? (aka "in-the-clear"). Download file.

## Concept

What could go wrong if we let Word documents run programs? (aka "in-the-clear"). Download file.

## Objective

Reproduce the documented solution for Weird File and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach

## Tools

python, file

## Phases

### analysis: Approach

I watched about 3 minutes of the video. The description and the video are both pointing towards macros which are potentially malicious programs which is a wonderful feature for hackers! After opening the file in Microsoft word, I navigated to view, and macros. Here is a better explanation on how to view macros. Inside the macros, this code is found: cGljb0NURnttNGNyMHNfcl9kNG5nM3IwdXN9 this string looks promising. It looks like base 64

Documented artifact:
Sub runpython()

Dim Ret_Val
Args = """" '"""
Ret_Val = Shell("python -c 'print(\"cGljb0NURnttNGNyMHNfcl9kNG5nM3IwdXN9\")'" & " " & Args, vbNormalFocus)
If Ret_Val = 0 Then
   MsgBox "Couldn't run python script!", vbOKOnly
End If

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Forensics/Weird File/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Forensics/Weird%20File/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
