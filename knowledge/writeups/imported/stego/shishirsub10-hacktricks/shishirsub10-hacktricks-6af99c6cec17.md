# Stego Tricks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CD086E241675E1F`
> Repository: shishirsub10/hacktricks
> Original path: crypto-and-stego/stego-tricks.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/crypto-and-stego/stego-tricks.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

A tool for searching binary files for embedded hidden files and data. It's installed via apt and its source is available on GitHub.

## Concept

To analyze PNG files or to validate their authenticity, use:

## Objective

Reproduce the documented solution for Stego Tricks and recover the flag.

## Prerequisites

- Install: apt-get install pngcheck

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Binwalk
- Foremost
- Exiftool
- Exiv2

## Tools

python, strings, file, binwalk, exiftool, steghide, zsteg, foremost, dcode, git, pngcheck, sonic-visualiser

## Phases

### analysis: **Binwalk**

A tool for searching binary files for embedded hidden files and data. It's installed via apt and its source is available on GitHub.

```bash
binwalk file # Displays the embedded data
binwalk -e file # Extracts the data
binwalk --dd ".*" file # Extracts all data
```

### analysis: **Foremost**

Recovers files based on their headers and footers, useful for png images. Installed via apt with its source on GitHub.

```bash
foremost -i file # Extracts data
```

### analysis: **Exiftool**

Helps to view file metadata, available here.

```bash
exiftool file # Shows the metadata
```

### analysis: **Exiv2**

Similar to exiftool, for metadata viewing. Installable via apt, source on GitHub, and has an official website.

```bash
exiv2 file # Shows the metadata
```

### analysis: **Strings**

Extracts readable strings from files, using various encoding settings to filter the output.

```bash
strings -n 6 file # Extracts strings with a minimum length of 6
strings -n 6 file | head -n 20 # First 20 strings
strings -n 6 file | tail -n 20 # Last 20 strings
strings -e s -n 6 file # 7bit strings
strings -e S -n 6 file # 8bit strings
strings -e l -n 6 file # 16bit strings (little-endian)
strings -e b -n 6 file # 16bit strings (big-endian)
strings -e L -n 6 file # 32bit strings (little-endian)
strings -e B -n 6 file # 32bit strings (big-endian)
```

**Expected:** output.

### analysis: **Comparison (cmp)**

Useful for comparing a modified file with its original version found online.

```bash
cmp original.jpg stego.jpg -b -l
```

### analysis: **Identifying Image Details with GraphicMagick**

GraphicMagick serves to determine image file types and identify potential corruption. Execute the command below to inspect an image: To attempt repair on a damaged image, adding a metadata comment might help:

```bash
./magick identify -verbose stego.jpg
```

### analysis: **Identifying Image Details with GraphicMagick** (command 2)

GraphicMagick serves to determine image file types and identify potential corruption. Execute the command below to inspect an image: To attempt repair on a damaged image, adding a metadata comment might help:

```bash
./magick mogrify -set comment 'Extraneous bytes removed' stego.jpg
```

### analysis: **Steghide for Data Concealment**

Steghide facilitates hiding data within JPEG, BMP, WAV, and AU files, capable of embedding and extracting encrypted data. Installation is straightforward using apt, and its source code is available on GitHub. Commands: steghide info file reveals if a file contains hidden data. steghide extract -sf file [--passphrase password] extracts the hidden data, password optional. For web-based extraction, visit this website. Bruteforce Attack with Stegcracker: To attempt password cracking on Steghide, use

```bash
stegcracker  []
```

**Expected:** reveals if a file contains hidden data.

### analysis: **Pngcheck for PNG File Analysis**

To analyze PNG files or to validate their authenticity, use:

```bash
apt-get install pngcheck
pngcheck stego.png
```

### analysis: **ffmpeg**

ffmpeg is crucial for assessing the integrity of audio files, highlighting detailed information and pinpointing any discrepancies.

```bash
ffmpeg -v info -i stego.mp3 -f null -
```

### analysis: **WavSteg (WAV)**

WavSteg excels in concealing and extracting data within WAV files using the least significant bit strategy. It is accessible on GitHub. Commands include:

```bash
python3 WavSteg.py -r -b 1 -s soundfile -o outputfile

python3 WavSteg.py -r -b 2 -s soundfile -o outputfile
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `crypto-and-stego/stego-tricks.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/crypto-and-stego/stego-tricks.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
