# PoliCTF 2015: It's Hungry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D0D40E990764017`
> Repository: ctfs/write-ups-2015
> Original path: polictf-2015/forensics/its-hungry/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/polictf-2015/forensics/its-hungry/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Polictf 2015
**Difficulty:** 

## Description

by polym This writeup is based on these writeups: We are given a FLAC audio bitstream: We can listen to it using mplayer or sox and hear a pleasant sounding track. Using metaflac or exiftool we find the first red herring (Exif data field Flag): Since this is a forensics challenge, we will first have a look at the spectrogram to find anything unusual. This can be done using sox's spectrogram effect: The spectrogram over all frequencies (here: 0-22000kHz) and the complete time range (here: 0-143s) is the following: It shows three interesting areas, in which the signal magnitude values (dBFS) are exceptionally high (yellow color). We can create an adjusted spectrogram for each of these areas us

## Concept

by polym This writeup is based on these writeups: We are given a FLAC audio bitstream: We can listen to it using mplayer or sox and hear a pleasant sounding track. Using metaflac or exiftool we find the first red herring (Exif data field Flag): Since this is a forensics challenge, we will first have a look at the spectrogram to find anything unusual. This can be done using sox's spectrogram effect: The spectrogram over all frequencies (here: 0-22000kHz) and the complete time range (here: 0-143s) is the following: It shows three interesting areas, in which the signal magnitude values (dBFS) are exceptionally high (yellow color). We can create an adjusted spectrogram for each of these areas us

## Objective

Reproduce the documented solution for PoliCTF 2015: It's Hungry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, exiftool

## Phases

### analysis: Write-up

by polym This writeup is based on these writeups: We are given a FLAC audio bitstream: We can listen to it using mplayer or sox and hear a pleasant sounding track. Using metaflac or exiftool we find the first red herring (Exif data field Flag): Since this is a forensics challenge, we will first have a look at the spectrogram to find anything unusual. This can be done using sox's spectrogram effect: The spectrogram over all frequencies (here: 0-22000kHz) and the complete time range (here: 0-143s)

```bash
file oldmcdonald.flac
oldmcdonald.flac: FLAC audio bitstream data, 16 bit, stereo, 44.1 kHz, 6323646 samples
```

**Expected:** shows three interesting areas, in which the signal magnitude values (dBFS) are exceptionally high (yellow color).

### analysis: Write-up (command 2)

by polym This writeup is based on these writeups: We are given a FLAC audio bitstream: We can listen to it using mplayer or sox and hear a pleasant sounding track. Using metaflac or exiftool we find the first red herring (Exif data field Flag): Since this is a forensics challenge, we will first have a look at the spectrogram to find anything unusual. This can be done using sox's spectrogram effect: The spectrogram over all frequencies (here: 0-22000kHz) and the complete time range (here: 0-143s)

```bash
+bash-4.3$ metaflac --list oldmcdonald.flac
METADATA block #0
  type: 0 (STREAMINFO)
  is last: false
  length: 34
  minimum blocksize: 4096 samples
  maximum blocksize: 4096 samples
  minimum framesize: 3729 bytes
  maximum framesize: 14093 bytes
  sample_rate: 44100 Hz
  channels: 2
  bits-per-sample: 16
  total samples: 6323646
  MD5 signature: 74cf7c267ccb4fbec7c6a38297808d8b
METADATA block #1
  type: 4 (VORBIS_COMMENT)
  is last: true
  length: 168
  vendor string: reference libFLAC 1.3.0 20130526
  comments: 7
    comment[0]: GENRE=Chiptune
    comment[1]: TRACKNUMBER=0
    comment[2]: ALBUM=PoliCTF15
    comment[3]: Flag=Yeah, dream on!
    comment[4]: TITLE=oldmcdonald
    comment[5]: DATE=2015
    comment[6]: ARTIST=rbino
+bash-4.3$ exiftool oldmcdonald.flac
ExifTool Version Number         : 9.99
File Name                       : oldmcdonald.flac
Directory                       : .
File Size                       : 18 MB
File Modification Date/Time     : 2015:12:25 14:16:40+01:00
File Access Date/Time           : 2015:12:25 15:23:10+01:00
File Inode Change Date/Time     : 2015:12:25 14:16:40+01:00
File Permissions                : rw-r--r--
File Type                       : FLAC
File Type Extension             : flac
MIME Type                       : audio/flac
Block Size Min                  : 4096
Block Size Max                  : 4096
Frame Size Min                  : 3729
Frame Size Max                  : 14093
Sample Rate                     : 44100
Channels                        : 2
Bits Per Sample                 : 16
Total Samples                   : 6323646
Vendor                          : reference libFLAC 1.3.0 20130526
Genre                           : Chiptune
Track Number                    : 0
Album                           : PoliCTF15
Flag                            : Yeah, dream on!
Title                           : oldmcdonald
Date                            : 2015
Artist                          : rbino
Duration                        : 0:02:23
```

**Expected:** shows three interesting areas, in which the signal magnitude values (dBFS) are exceptionally high (yellow color).

### analysis: Write-up (command 3)

by polym This writeup is based on these writeups: We are given a FLAC audio bitstream: We can listen to it using mplayer or sox and hear a pleasant sounding track. Using metaflac or exiftool we find the first red herring (Exif data field Flag): Since this is a forensics challenge, we will first have a look at the spectrogram to find anything unusual. This can be done using sox's spectrogram effect: The spectrogram over all frequencies (here: 0-22000kHz) and the complete time range (here: 0-143s)

```bash
+bash-4.3$ sox oldmcdonald.flac -n spectrogram
+bash-4.3$ file spectrogram.png
spectrogram.png: PNG image data, 944 x 593, 8-bit colormap, non-interlaced
```

**Expected:** shows three interesting areas, in which the signal magnitude values (dBFS) are exceptionally high (yellow color).

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `polictf-2015/forensics/its-hungry/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/polictf-2015/forensics/its-hungry/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
