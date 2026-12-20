# Weird File

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8794284573554956`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Weird_File.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Weird_File.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

What could go wrong if we let Word documents run programs? (aka "in-the-clear"). A word file was attached.

## Concept

What could go wrong if we let Word documents run programs? (aka "in-the-clear"). A word file was attached.

## Objective

Reproduce the documented solution for Weird File and recover the flag.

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

Letting Word documents run programs is a direct reference to macros, so let's search for macros in the file: We can see that there's a macro attempting to run: This looks like a base64-encoded string. Let's decode it: The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Weird_File]
└─$ olevba weird.docm
olevba 0.56.1 on Python 3.9.2 - http://decalage.info/python/oletools
===============================================================================
FILE: weird.docm
Type: OpenXML
WARNING  For now, VBA stomping cannot be detected for files in memory
-------------------------------------------------------------------------------
VBA MACRO ThisDocument.cls
in file: word/vbaProject.bin - OLE stream: 'VBA/ThisDocument'
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
Sub AutoOpen()
    MsgBox "Macros can run any program", 0, "Title"
    Signature

End Sub

 Sub Signature()
    Selection.TypeText Text:="some text"
    Selection.TypeParagraph

 End Sub

 Sub runpython()

Dim Ret_Val
Args = """" '"""
Ret_Val = Shell("python -c 'print(\"cGljb0NURnttNGNyMHNfcl9kNG5nM3IwdXN9\")'" & " " & Args, vbNormalFocus)
If Ret_Val = 0 Then
   MsgBox "Couldn't run python script!", vbOKOnly
End If
End Sub
+----------+--------------------+---------------------------------------------+
|Type      |Keyword             |Description                                  |
+----------+--------------------+---------------------------------------------+
|AutoExec  |AutoOpen            |Runs when the Word document is opened        |
|Suspicious|Shell               |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|vbNormalFocus       |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|run                 |May run an executable file or a system       |
|          |                    |command                                      |
+----------+--------------------+---------------------------------------------+
```

### exploitation: Solution (command 2)

Letting Word documents run programs is a direct reference to macros, so let's search for macros in the file: We can see that there's a macro attempting to run: This looks like a base64-encoded string. Let's decode it: The flag: <REDACTED_FLAG>

```bash
python -c 'print(\"python -c 'print(\"cGljb0NURnttNGNyMHNfcl9kNG5nM3IwdXN9\")'\")'
```

### exploitation: Solution (command 3)

Letting Word documents run programs is a direct reference to macros, so let's search for macros in the file: We can see that there's a macro attempting to run: This looks like a base64-encoded string. Let's decode it: The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Weird_File]
└─$ echo cGljb0NURnttNGNyMHNfcl9kNG5nM3IwdXN9 | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Weird_File.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Weird_File.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
