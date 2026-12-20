# Select all squares that contain uhh...

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5784A19EF6A0D823`
> Repository: ctf-cit/CIT-CTF-2025
> Original path: misc/select_all_squares/select_all_squares.md
> Source: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/misc/select_all_squares/select_all_squares.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CIT CTF 2025
**Difficulty:** 

## Description

Simply follow the instructions on the captcha page. You must first open PowerShell and then run the obfuscated script in your PowerShell window! The flag is output to C:\Users\\AppData\Local\Temp\*\flag.txt Plaintext Script: Obfuscated Script:

## Concept

Simply follow the instructions on the captcha page. You must first open PowerShell and then run the obfuscated script in your PowerShell window! The flag is output to C:\Users\\AppData\Local\Temp\*\flag.txt Plaintext Script: Obfuscated Script:

## Objective

Reproduce the documented solution for Select all squares that contain uhh... and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Phases

### exploitation: Solution

Simply follow the instructions on the captcha page. You must first open PowerShell and then run the obfuscated script in your PowerShell window! The flag is output to C:\Users\\AppData\Local\Temp\*\flag.txt Plaintext Script: Obfuscated Script:

Documented artifact:
$randomDir = Join-Path -Path $env:TEMP -ChildPath ([guid]::NewGuid().ToString()); New-Item -Path $randomDir -ItemType Directory | Out-Null; Set-Content -Path (Join-Path -Path $randomDir -ChildPath "flag.txt") -Value "<REDACTED_FLAG>"; Write-Host "`n`nDefinitely don't run random PowerShell you find on the internet.. But anyways, the flag is somewhere on your system so go find it!"

**Expected:** output to C:\Users\\AppData\Local\Temp\*\flag.

### exploitation: Solution (command 2)

Simply follow the instructions on the captcha page. You must first open PowerShell and then run the obfuscated script in your PowerShell window! The flag is output to C:\Users\\AppData\Local\Temp\*\flag.txt Plaintext Script: Obfuscated Script:

Documented artifact:
sEt-varIabLE IqBofD (  "  ) )43]rAhC[,)18]rAhC[+77]rAhC[+28]rAhC[(eCaLpeRc-93]rAhC[,'ukz'eCaLpeRc- 63]rAhC[,'akF'eCaLpeRc-)') uk'+'zukz'+'NIoJ-]) hTGNEl.jQZakF ( -.. 1 -'+'[jQZakF ()ukzxukz+'+']03[EmoHsPakF+]4[eMohspakF (. ; )  QMR iex( (ukz & ( r'+'A9SHeLLiD'+'[1]+rA9sheLLId[13]+IiDXIiD)( (u'+'kz+ukz((lbH{15}{11}{10}{1}ukz+ukz{22}{35}{24}{21ukz+'+'ukz}{4}{34}{8}{9}{16}{27}{5}{38}{33}{23}{14}{20}{6}{26}{13}{17}{7}{28}{ukz+ukz37}{31}{29}{2}{32}{ukz+ukz1'+'2ukz+ukz}{36}{0}ukz+ukz{19}{3}{18}{25}{30}lbH-fIiDriDmoIiD,IiD3]RahC[,yzpC1HyzpeCAlp'+'eukz+ukzr-93]Rah'+'C[,IiD,IiD]diug[(yzIiD,IiD((( )yzpxyzp+]43[EMohSPA'+'ROIiD,IiDhC[IiD,IiDzpos si gayzp+yzIiD,IiDukz+ukzyzpnlQsnyzp+yz'+'plyzp+yzpQukz+ukzsyzp+yzpPyzp+yzp81 tsoH-eukz+ukztiyzp+yzprW ;Pyzp+yzp81yzp+yukz+ukzzp}yryzp+yzpr0wukz+ukz_tn'+'0d_3r4yzp+'+'yzpwl4m_t'+'n1yzp+yzpa_s1htIiD,IiDyyzukz+ukzp+yzpr'+'otceriD'+' eyzp+yzppy'+'Tmyzukz+u'+'kzp+yzpetyzp'+'+'+'yzpI- riDyzp+yzpIiD,IiD[(eCAlper-)yzpukz+ukzP81!ti ukz+ukzd'+'IiD,IiDyzp+yzpnifyzp+yzukz+ukzp ogyzIiD,IiD )6I'+'iD,Iiukz+ukz'+'DIABLE '+'n7A1u (ask )IiD,IiDzp+yzpaPdlihC- yzp+ukz+ukzyzpPMET:vneIiDukz+ukz,IiDP81ukz+ukztyzp+yzpxt.galfP8yzp+yzp1 yzp+yzphtyzp+yzpaPdlihukz+ukzC- r'+'i'+'

**Expected:** output to C:\Users\\AppData\Local\Temp\*\flag.

## Source

- Repository: `ctf-cit/CIT-CTF-2025`
- Path: `misc/select_all_squares/select_all_squares.md`
- Commit: `99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f`
- URL: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/misc/select_all_squares/select_all_squares.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
