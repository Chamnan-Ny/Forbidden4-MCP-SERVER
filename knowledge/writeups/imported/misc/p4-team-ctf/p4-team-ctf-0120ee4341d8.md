# misc 04

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F5334C07FFF96CC`
> Repository: p4-team/ctf
> Original path: 2020-01-04-whitehat/misc04/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-01-04-whitehat/misc04/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020 01 04 Whitehat
**Difficulty:** 

## Description

Public 2020 01 04 whitehat write-up for misc 04.

## Concept

Public 2020 01 04 whitehat write-up for misc 04.

## Objective

Reproduce the documented solution for misc 04 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

strings, file, volatility, dig

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file kevin_mitnick.raw
kevin_mitnick.raw: data
ls -lah kevin_mitnick.raw
-rw-r--r-- 1 chivay chivay 2.0G Jan  4 18:21 kevin_mitnick.raw
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
strings kevin_mitnick.raw -n 10| grep -i "windows 10"
Windows 10
Windows 10 Pro 6.3
      
Windows 10, 64-bit  (Build 10240)
[...]
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
export VOLATILITY_PROFILE=Win10x64_10240_17770
export VOLATILITY_LOCATION=file://kevin_mitnick.raw
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
volatility pstree
[...]
... 0xffffe001e0270080:chrome.exe      5344   3188     26      0 2019-12-04 17:27:41 UTC+0000
.... 0xffffe001e0a66080:chrome.exe     4128   5344     10      0 2019-12-22 14:50:51 UTC+0000
.... 0xffffe001e303d300:chrome.exe     4144   5344     10      0 2019-12-22 14:49:41 UTC+0000
.... 0xffffe001e1ccc840:chrome.exe     6324   5344     10      0 2019-12-22 14:51:15 UTC+0000
.... 0xffffe001e3142840:chrome.exe     7008   5344     10      0 2019-12-22 14:53:51 UTC+0000
.... 0xffffe001e031c840:chrome.exe     6332   5344     10      0 2019-12-22 14:51:16 UTC+0000
.... 0xffffe001e1583080:chrome.exe     6256   5344     11      0 2019-12-22 14:53:19 UTC+0000
.... 0xffffe001e0bd63c0:chrome.exe     2220   5344     10      0 2019-12-22 14:49:57 UTC+0000
.... 0xffffe001e0a79080:chrome.exe     2172   5344      7      0 2019-12-04 17:33:48 UTC+0000
[...]
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
volatility --plugins ./volatility-plugins/ chromehistory | grep -i necsoft
Volatility Foundation Volatility Framework 2.6.1
[...]
72 ftp://necsoftwares.com/ Index of /
73 ftp://necsoftwares.com/sourcecode/  Index of /sourcecode/
[...]
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
volatility memdump -p 5344 -D ./chrome-dump
```

## Source

- Repository: `p4-team/ctf`
- Path: `2020-01-04-whitehat/misc04/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-01-04-whitehat/misc04/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
