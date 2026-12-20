# XPYMWR = [ZQCUW]::GetProcAddress($BBWHVWQ, "$([systeM.neT.webUtility]::HtMldECoDE('&#102;&#108;&#97;&#103;&#123;&#98;&#51;&#49;&#51;&#55;&#57;&#52;&#100;&#99;&#101;&#102;&#51;&#51;

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7969DDB640C23F86`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 02/02 - Spaghetti.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2002/02%20-%20Spaghetti.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: Malware Author: John Hammond 01 - MainFileSettings The challenge ZIP contained two files: AYGIW.tmp and spaghetti. I ended up backtracking to get this flag because presumably the main file would be the PowerShell malware named spaghetti, so naturally I started there. However, *apparently* the "main file" was instead the AYGIW.tmp file that spaghetti loaded, as seen here: A bit further down in spaghetti: AYGIW.tmp looked like a bunch of hexadecimal with WT mixed in. I decoded and dumped it using Python: with open("MainSettingsFile.bin", "wb") as fout: ... fout.write(bytes.fromhex(open("AYGIW.tmp").read().replace("WT","00"))) ... $ strings MainSettingsFile.bin | grep flag Function FonatozQZ($monoTXtak) { $byTZlist = [System.Collections.Generic.List[Byte]]::new() for ($i = 0; $i -lt $monoTXtak.Length; $i +=8) { $byTZlist.Add([Convert]::ToByte([String] $monoTXtak.Substring($i, 8),

## Concept

Category: Malware Author: John Hammond 01 - MainFileSettings The challenge ZIP contained two files: AYGIW.tmp and spaghetti. I ended up backtracking to get this flag because presumably the main file would be the PowerShell malware named spaghetti, so naturally I started there. However, *apparently* the "main file" was instead the AYGIW.tmp file that spaghetti loaded, as seen here: A bit further down in spaghetti: AYGIW.tmp looked like a bunch of hexadecimal with WT mixed in. I decoded and dumped it using Python: with open("MainSettingsFile.bin", "wb") as fout: ... fout.write(bytes.fromhex(open("AYGIW.tmp").read().replace("WT","00"))) ... $ strings MainSettingsFile.bin | grep flag Function FonatozQZ($monoTXtak) { $byTZlist = [System.Collections.Generic.List[Byte]]::new() for ($i = 0; $i -lt $monoTXtak.Length; $i +=8) { $byTZlist.Add([Convert]::ToByte([String] $monoTXtak.Substring($i, 8),

## Objective

Reproduce the documented solution for XPYMWR = [ZQCUW]::GetProcAddress($BBWHVWQ, "$([systeM.neT.webUtility]::HtMldECoDE('&#102;&#108;&#97;&#103;&#123;&#98;&#51;&#49;&#51;&#55;&#57;&#52;&#100;&#99;&#101;&#102;&#51;&#51;&#53;&#100;&#97;&#54;&#50;&#48;&#54;&#100;&#53;&#52;&#97;&#102;&#56;&#49;&#98;&#54;&#50;&#48;&#51;&#125;'))") and recover the flag.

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

```bash
$currentDirectory = Get-Location
$fileName = "AYGIW.tmp"
$filePath = Join-Path -Path $currentDirectory -ChildPath $fileName
$MainFileSettings = Get-Content -Path $filePath
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [byte[]]$WULC4 = HombaAmigo($MainFileSettings.replace('WT','00'))

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** It turned out to be a Windows executable, but reverse engineering it wasn't even necessary.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Flag: **<REDACTED_FLAG>**

---

**02 - My Fourth Oasis**

The `spaghetti` file was aptly named and filled with 4,000 lines PowerShell comments and `Write-Host` commands that output random integers. Buried in the middle of all that were two huge strings that got their elements swapped out before being fed into a decoding function, like so:

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** This was clearly forming strings of binary. The decoding function further confirmed this:

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 02/02 - Spaghetti.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2002/02%20-%20Spaghetti.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
