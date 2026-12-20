# Binwalk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6A6E02830246620`
> Repository: thezakman/CTF-Heaven
> Original path: Toolz/binwalk/README.md
> Source: https://github.com/thezakman/CTF-Heaven/blob/c745137481e79cb59b193fe95865d50a70957975/Toolz/binwalk/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Heaven
**Difficulty:** 

## Description

Installation API Supported Platforms Getting Started Binwalk Command Line Usage Binwalk IDA Plugin Usage More information on Wiki

## Concept

Installation API Supported Platforms Getting Started Binwalk Command Line Usage Binwalk IDA Plugin Usage More information on Wiki

## Objective

Reproduce the documented solution for Binwalk and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Installation (command 2)
- Usage

## Tools

python, binwalk

## Phases

### analysis: Installation

Binwalk follows the standard Python installation procedure: If you're running Python 2.x, installing the optional Python lzma module is strongly recommended (but not required): For instructions on installing other optional dependencies, see installation guide.

```bash
sudo python setup.py install
```

### analysis: Installation (command 2)

Binwalk follows the standard Python installation procedure: If you're running Python 2.x, installing the optional Python lzma module is strongly recommended (but not required): For instructions on installing other optional dependencies, see installation guide.

```bash
sudo apt-get install python-lzma
```

### analysis: Usage

Basic usage is simple: For additional examples and descriptions of advanced options, see the wiki.

```bash
binwalk firmware.bin

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             TRX firmware header, little endian, header size: 28 bytes, image size: 14766080 bytes, CRC32: 0x6980E553 flags: 0x0, version: 1
28            0x1C            LZMA compressed data, properties: 0x5D, dictionary size: 65536 bytes, uncompressed size: 5494368 bytes
2319004       0x23629C        Squashfs filesystem, little endian, version 4.0, compression: xz, size: 12442471 bytes, 3158 inodes, blocksize: 131072 bytes, blocksize: 131072 bytes, created: 2014-05-21 22:38:47
```

## Source

- Repository: `thezakman/CTF-Heaven`
- Path: `Toolz/binwalk/README.md`
- Commit: `c745137481e79cb59b193fe95865d50a70957975`
- URL: https://github.com/thezakman/CTF-Heaven/blob/c745137481e79cb59b193fe95865d50a70957975/Toolz/binwalk/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
