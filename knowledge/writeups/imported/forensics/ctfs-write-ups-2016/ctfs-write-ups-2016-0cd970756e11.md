# Sharif University CTF 2016 : Kick Tort Teen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B14A508E6787B53`
> Repository: ctfs/write-ups-2016
> Original path: su-ctf-2016/forensics/kick-tort-teen-50/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/su-ctf-2016/forensics/kick-tort-teen-50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Su CTF 2016
**Difficulty:** 

## Description

by Jashan Bhoora Upon opening the Excel file we are given, we are presented with a 23x14747 spreadsheet of integers. I notice the Excel warning that Macros have been disabled, so I open the Macro Editor (Alt + F11) and find the following macro. I haven't done any VBA, but I figure it's writing a file to the Windows environment variable %USERPROFILE%. I enable and run the macro, and upon checking %USERPROFILE% I find fileXYZ.data Analysing under Ubuntu: Flag: <REDACTED_FLAG>

## Concept

by Jashan Bhoora Upon opening the Excel file we are given, we are presented with a 23x14747 spreadsheet of integers. I notice the Excel warning that Macros have been disabled, so I open the Macro Editor (Alt + F11) and find the following macro. I haven't done any VBA, but I figure it's writing a file to the Windows environment variable %USERPROFILE%. I enable and run the macro, and upon checking %USERPROFILE% I find fileXYZ.data Analysing under Ubuntu: Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Sharif University CTF 2016 : Kick Tort Teen and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file

## Phases

### analysis: Write-up

by Jashan Bhoora Upon opening the Excel file we are given, we are presented with a 23x14747 spreadsheet of integers. I notice the Excel warning that Macros have been disabled, so I open the Macro Editor (Alt + F11) and find the following macro. I haven't done any VBA, but I figure it's writing a file to the Windows environment variable %USERPROFILE%. I enable and run the macro, and upon checking %USERPROFILE% I find fileXYZ.data Analysing under Ubuntu: Flag: <REDACTED_FLAG>

Documented artifact:
Function FileExists(ByVal FileToTest As String) As Boolean
   FileExists = (Dir(FileToTest) <> "")
End Function
Sub DeleteFile(ByVal FileToDelete As String)
   If FileExists(FileToDelete) Then 'See above
      SetAttr FileToDelete, vbNormal
      Kill FileToDelete
   End If
End Sub
Sub DoIt()
    Dim filename As String
    filename = Environ("USERPROFILE") & "\fileXYZ.data"
    DeleteFile (filename)

    Open filename For Binary Lock Read Write As #2
    For i = 1 To 14747
        For j = 1 To 23
            Put #2, , CByte((Cells(i, j).Value - 78) / 3)
        Next
    Next

    Put #2, , CByte(98)
    Put #2, , CByte(13)
    Put #2, , CByte(0)
    Put #2, , CByte(73)
    Put #2, , CByte(19)
    Put #2, , CByte(0)
    Put #2, , CByte(94)
    Put #2, , CByte(188)
    Put #2, , CByte(0)
    Put #2, , CByte(0)
    Put #2, , CByte(0)

    Close #2
End Sub

### analysis: Write-up (command 2)

by Jashan Bhoora Upon opening the Excel file we are given, we are presented with a 23x14747 spreadsheet of integers. I notice the Excel warning that Macros have been disabled, so I open the Macro Editor (Alt + F11) and find the following macro. I haven't done any VBA, but I figure it's writing a file to the Windows environment variable %USERPROFILE%. I enable and run the macro, and upon checking %USERPROFILE% I find fileXYZ.data Analysing under Ubuntu: Flag: <REDACTED_FLAG>

```bash
file fileXYZ.data
fileXYZ.data: ELF 64-bit LSB  executable, x86-64, version 1 (GNU/Linux), statically linked, stripped

chmod +x fileXYZ.data
./fileXYZ.data
<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `su-ctf-2016/forensics/kick-tort-teen-50/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/su-ctf-2016/forensics/kick-tort-teen-50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
