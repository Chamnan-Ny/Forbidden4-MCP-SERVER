# 02 SANDY

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-010EDA46A094512F`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 03/02 - SANDY.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2003/02%20-%20SANDY.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Malware Author: John Hammond The challenge ZIP contained a Windows executable named SANDY.exe. Initial analysis revealed that it was packed with UPX. Examining this file in IDA quickly revealed that it was a compiled AutoIt script. I used this project from GitHub to decompile it. Starting on line 521 of the decompiled script was an array named $base64Chunks which contained nearly 1,400 base64 strings. I wrote a Python script to extract and decode those strings, revealing a PowerShell script that itself decoded multiple base64 strings before passing them to Invoke-Expression. I wrote another script to extract those and ended up with a third PowerShell script again decoding base64, but this time also employing AES encryption and GZIP compression. Continuing to decode the stages wasn't necessary at this point, however, as stage3.ps1 also contained a JSON object named $pathdata, wh

## Concept

Category: Malware Author: John Hammond The challenge ZIP contained a Windows executable named SANDY.exe. Initial analysis revealed that it was packed with UPX. Examining this file in IDA quickly revealed that it was a compiled AutoIt script. I used this project from GitHub to decompile it. Starting on line 521 of the decompiled script was an array named $base64Chunks which contained nearly 1,400 base64 strings. I wrote a Python script to extract and decode those strings, revealing a PowerShell script that itself decoded multiple base64 strings before passing them to Invoke-Expression. I wrote another script to extract those and ended up with a third PowerShell script again decoding base64, but this time also employing AES encryption and GZIP compression. Continuing to decode the stages wasn't necessary at this point, however, as stage3.ps1 also contained a JSON object named $pathdata, wh

## Objective

Reproduce the documented solution for 02 SANDY and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file, john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
$ upx -d -o SANDY_unpacked.exe SANDY.exe
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2024
UPX 4.2.4       Markus Oberhumer, Laszlo Molnar & John Reiser    May 9th 2024

        File size         Ratio      Format      Name
   --------------------   ------   -----------   -----------
    567872 <-    342592   60.33%    win32/pe     SANDY_unpacked.exe

Unpacked 1 file.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
int __stdcall wWinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPWSTR lpCmdLine, int nShowCmd)
{
  ::hInstance = hInstance;
  dword_4679DC = 0;
  dword_4679D8 = 0;
  dword_467A04 = 0;
  sub_401904();
  _set_new_handler(sub_4144F7);
  _set_new_mode(1);
  sub_412124();
  sub_401961(&unk_47BCF4, lpCmdLine);
  sub_40109D();
  sub_412178();
  return dword_4679DC;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
void __cdecl __noreturn sub_4144F7()
{
  MessageBoxW(0, L"Error allocating memory.", L"AutoIt", 0x10u);
  exit(1);
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
...

"root": "%localappdata%\\Google\\Chrome\\User Data\\Default\\Extensions",
"targets": [
    ...
    
    {
        "name": "XMRpt-C",
        "path": "eigblbgjknlfbajkfhopmcojidlgcehm"
     },
     {
        "name": "Flag",
        "path": "<REDACTED_FLAG>"
     }
     
...

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 03/02 - SANDY.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2003/02%20-%20SANDY.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
