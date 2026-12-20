# 3xF1ltr4t0r

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FF65278A0D8D923`
> Repository: Phreaks-2600/PwnMeCTF-2025-finals
> Original path: Hardware/3xF1ltr4t0r/README.md
> Source: https://github.com/Phreaks-2600/PwnMeCTF-2025-finals/blob/933c4e8c3d03f1ec4a5b24562563f9c626ef9738/Hardware/3xF1ltr4t0r/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** PwnMeCTF 2025 Finals
**Difficulty:** 

## Description

Some strange access point with a web server is open, named: PWNME_APX. I suspect it might be a rogue access point because I tried to log in, but I dont get my WiFi ! It’s up to you to investigate and find out how it exfiltrates your data! This 3xF1ltr4t0r is build for esp32 Searc OTA :wink:

## Concept

Some strange access point with a web server is open, named: PWNME_APX. I suspect it might be a rogue access point because I tried to log in, but I dont get my WiFi ! It’s up to you to investigate and find out how it exfiltrates your data! This 3xF1ltr4t0r is build for esp32 Searc OTA :wink:

## Objective

Reproduce the documented solution for 3xF1ltr4t0r and recover the flag.

## Prerequisites

- Install: pip install esptool

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
cd build/
pip install esptool
7z x 3xFilt.7z
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
esptool.py --chip esp32 --port /dev/ttyUSB0 --baud 460800 write_flash \
  0x1000   AP.ino.bootloader.bin \
  0x8000   AP.ino.partitions.bin \
  0x10000  AP.ino.bin
```

## Source

- Repository: `Phreaks-2600/PwnMeCTF-2025-finals`
- Path: `Hardware/3xF1ltr4t0r/README.md`
- Commit: `933c4e8c3d03f1ec4a5b24562563f9c626ef9738`
- URL: https://github.com/Phreaks-2600/PwnMeCTF-2025-finals/blob/933c4e8c3d03f1ec4a5b24562563f9c626ef9738/Hardware/3xF1ltr4t0r/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
