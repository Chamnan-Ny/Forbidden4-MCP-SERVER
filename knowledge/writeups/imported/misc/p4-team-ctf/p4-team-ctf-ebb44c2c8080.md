# re1 (re, 100pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C308851F1D76BD3F`
> Repository: p4-team/ctf
> Original path: 2018-08-18-whitehat/re01/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/re01/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018 08 18 Whitehat
**Difficulty:** 

## Description

Public 2018 08 18 whitehat write-up for re1 (re, 100pts).

## Concept

Public 2018 08 18 whitehat write-up for re1 (re, 100pts).

## Objective

Reproduce the documented solution for re1 (re, 100pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
signed int __stdcall sub_40111D(int a1)
{
  HGLOBAL v1; // eax
  HRSRC v2; // eax
  HRSRC v3; // esi
  HGLOBAL v4; // eax
  const void *v5; // edi
  HANDLE v6; // esi
  signed int v7; // ecx
  signed int v8; // eax
  struct _STARTUPINFOA StartupInfo; // [esp+Ch] [ebp-80h]
  DWORD v11; // [esp+50h] [ebp-3Ch]
  DWORD NumberOfBytesWritten; // [esp+54h] [ebp-38h]
  struct _PROCESS_INFORMATION ProcessInformation; // [esp+58h] [ebp-34h]
  LPCVOID lpBuffer; // [esp+68h] [ebp-24h]
  HANDLE hObject; // [esp+6Ch] [ebp-20h]
  HRSRC hResInfo; // [esp+70h] [ebp-1Ch]
  char v17; // [esp+74h] [ebp-18h]
  char v18; // [esp+75h] [ebp-17h]
  CHAR b_dll; // [esp+178h] [ebp+ECh]
  char v20; // [esp+179h] [ebp+EDh]
  CHAR FileName; // [esp+27Ch] [ebp+1F0h]
  char v22; // [esp+27Dh] [ebp+1F1h]
  CHAR CommandLine; // [esp+380h] [ebp+2F4h]
  char v24; // [esp+381h] [ebp+2F5h]
  char v25[12]; // [esp+3E4h] [ebp+358h]

  b_dll = 0;
  memset(&v20, 0, 0x103u);
  FileName = 0;
  memset(&v22, 0, 0x103u);
  memset(&v18, 0, 0x103u);
  GetTempPathA(0x104u, &b_dll);
  GetTempPathA(0x104u, &FileName);
  strcat_s(&b_dll, 0x104u, "b.dll");
  strcat_s(&FileName, 0x104u, "2.exe");
  hResInfo = FindResourceA(0, (LPCSTR)0

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
signed int __stdcall sub_40111D(int a1)
{
  HGLOBAL v1; // eax
  HRSRC v2; // eax
  HRSRC v3; // esi
  HGLOBAL v4; // eax
  const void *v5; // edi
  HANDLE v6; // esi
  signed int v7; // ecx
  signed int v8; // eax
  struct _STARTUPINFOA StartupInfo; // [esp+Ch] [ebp-80h]
  DWORD v11; // [esp+50h] [ebp-3Ch]
  DWORD NumberOfBytesWritten; // [esp+54h] [ebp-38h]
  struct _PROCESS_INFORMATION ProcessInformation; // [esp+58h] [ebp-34h]
  LPCVOID lpBuffer; // [esp+68h] [ebp-24h]
  HANDLE hObject; // [esp+6Ch] [ebp-20h]
  HRSRC hResInfo; // [esp+70h] [ebp-1Ch]
  char v17; // [esp+74h] [ebp-18h]
  char v18; // [esp+75h] [ebp-17h]
  CHAR b_dll; // [esp+178h] [ebp+ECh]
  char v20; // [esp+179h] [ebp+EDh]
  CHAR FileName; // [esp+27Ch] [ebp+1F0h]
  char v22; // [esp+27Dh] [ebp+1F1h]
  CHAR CommandLine; // [esp+380h] [ebp+2F4h]
  char v24; // [esp+381h] [ebp+2F5h]
  char v25[12]; // [esp+3E4h] [ebp+358h]

  b_dll = 0;
  memset(&v20, 0, 0x103u);
  FileName = 0;
  memset(&v22, 0, 0x103u);
  memset(&v18, 0, 0x103u);
  GetTempPathA(0x104u, &b_dll);
  GetTempPathA(0x104u, &FileName);
  strcat_s(&b_dll, 0x104u, "b.dll");
  strcat_s(&FileName, 0x104u, "2.exe");
  hResInfo = FindResourceA(0, (LPCSTR)1

## Source

- Repository: `p4-team/ctf`
- Path: `2018-08-18-whitehat/re01/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-08-18-whitehat/re01/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
