# Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC0AD5FEE5044B02`
> Repository: 0xsyr0/Awesome-Cybersecurity-Handbooks
> Original path: handbooks/11_forensics.md
> Source: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/11_forensics.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Android bc binwalk capa cabextract dd emlAnalyzer exiftool file FOREMOST git-dumper Git HEX inetsim iOS Jamovi lnkparse ltrace memdump MemProcFS Microsoft Windows Monitor Filesystem Changes msiinfo oletools pngcheck steg_brute Steghide strings Sysinternals usbrip Volatility xxd zsteg

## Concept

Android bc binwalk capa cabextract dd emlAnalyzer exiftool file FOREMOST git-dumper Git HEX inetsim iOS Jamovi lnkparse ltrace memdump MemProcFS Microsoft Windows Monitor Filesystem Changes msiinfo oletools pngcheck steg_brute Steghide strings Sysinternals usbrip Volatility xxd zsteg

## Objective

Reproduce the documented solution for Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Extracting Backups
- bc
- binwalk
- capa

## Tools

curl, python, strings, file, binwalk, exiftool, steghide, zsteg, foremost, volatility, ltrace, sleuthkit, git, pngcheck

## Phases

### exfiltration: Extracting Backups

Perform the documented Extracting Backups step.

```bash
( printf "\x1f\x8b\x08\x00\x00\x00\x00\x00" ; tail -c +25 .ab ) |  tar xfvz -
```

### analysis: bc

Perform the documented bc step.

```bash
echo "obase=16; ibase=2; 00000000010...00000000000000" | bc | xxd -p -r
```

### analysis: binwalk

https://github.com/ReFirmLabs/binwalk

```bash
binwalk 
binwalk -e
```

### analysis: capa

Perform the documented capa step.

```bash
C:\> capa  -vv
```

### exfiltration: cabextract

Perform the documented cabextract step.

```bash
cabextract
```

### exfiltration: Remote Disk Dump

Perform the documented Remote Disk Dump step.

```bash
ssh root@ "dd if=/dev/sda1 status=progress" | dd of=sda1.dmp
```

### analysis: emlAnalyzer

Perform the documented emlAnalyzer step.

```bash
emlAnalyzer -i \:.eml --header --html -u --text --extract-all
```

### analysis: Changes Time and Date

Perform the documented Changes Time and Date step.

```bash
exiftool -AllDates='JJJJ:MM:TT HH:MM:SS' .ext
```

### exfiltration: Extracting Thumbnail

Perform the documented Extracting Thumbnail step.

```bash
exiftool -b -ThumbnailImage picture.ext > .jpg
```

### analysis: File Information

Perform the documented File Information step.

```bash
exiftool -p '$Filename $ImageSize' .jpg
```

### analysis: Removes all Metadata

Perform the documented Removes all Metadata step.

```bash
exiftool -all= .JPG
```

### analysis: Camera Serial Number

Perform the documented Camera Serial Number step.

```bash
exiftool -SerialNumber .ext
```

## Source

- Repository: `0xsyr0/Awesome-Cybersecurity-Handbooks`
- Path: `handbooks/11_forensics.md`
- Commit: `c5672bdd871a4f128abb237eaf677770874d5651`
- URL: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/11_forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
