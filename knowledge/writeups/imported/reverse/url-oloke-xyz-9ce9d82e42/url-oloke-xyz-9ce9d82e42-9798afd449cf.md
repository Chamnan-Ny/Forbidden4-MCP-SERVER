# CTF writeup: F1L3 M1X3R 2 - MP4 Identity Issue

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F624FB2F93DA2BFD`
> Repository: url/oloke-xyz-9ce9d82e42
> Original path: https://oloke.xyz:443/posts/ctf-writeup-f1l3-m1x3r-2/
> Source: https://oloke.xyz:443/posts/ctf-writeup-f1l3-m1x3r-2/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Writeup F 1 L 3 M 1 X 3 R 2.html
**Difficulty:** 

## Description

First thing I did was to check the downloaded file: Running strings we can see, there’s a message concatenated at the end. At first I thought that would be it but boy I was wrong… After trying to understand what the message is actually about, I decided to remove it from the end of .mp4 file just like it told me to. Not sure what was its purpose but maybe just to reassure people that the challenge is solvable. Next I tried to decode the file with ffmpeg and mpv: Now we know something is indeed wrong with our input file. The errors are from the aac decoder itself so it looks like the bitstream is corrupted. Now we have to go deeper.

## Concept

First thing I did was to check the downloaded file: Running strings we can see, there’s a message concatenated at the end. At first I thought that would be it but boy I was wrong… After trying to understand what the message is actually about, I decided to remove it from the end of .mp4 file just like it told me to. Not sure what was its purpose but maybe just to reassure people that the challenge is solvable. Next I tried to decode the file with ffmpeg and mpv: Now we know something is indeed wrong with our input file. The errors are from the aac decoder itself so it looks like the bitstream is corrupted. Now we have to go deeper.

## Objective

Reproduce the documented solution for CTF writeup: F1L3 M1X3R 2 - MP4 Identity Issue and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What we’re dealing with
- What we’re dealing with (command 2)
- What we’re dealing with (command 3)
- MP4 container structure

## Tools

python, strings, file

## Phases

### analysis: What we’re dealing with

First thing I did was to check the downloaded file: Running strings we can see, there’s a message concatenated at the end. At first I thought that would be it but boy I was wrong… After trying to understand what the message is actually about, I decided to remove it from the end of .mp4 file just like it told me to. Not sure what was its purpose but maybe just to reassure people that the challenge is solvable. Next I tried to decode the file with ffmpeg and mpv: Now we know something is indeed wr

```bash
ls -la flag.mp4

-rw-r--r--
1
 user user
408083
 Aug
15
 22:27 flag.mp4
```

**Expected:** $ mpv flag.mp4

 (+) Audio --aid=1 (*) (aac 1ch 44100Hz)

File tags:

 Album_Artist: Voice Recorder

 Date: 2019

 Title: Recording (2)

[ffmpeg/audio] aac: channel element 0.4 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: channel element 0.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: Reserved bit set.

[ffmpeg/audio] aac: channel element 0.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: channel element 1.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: Number of bands (8) exceeds limit (2).

...

### analysis: What we’re dealing with (command 2)

First thing I did was to check the downloaded file: Running strings we can see, there’s a message concatenated at the end. At first I thought that would be it but boy I was wrong… After trying to understand what the message is actually about, I decided to remove it from the end of .mp4 file just like it told me to. Not sure what was its purpose but maybe just to reassure people that the challenge is solvable. Next I tried to decode the file with ffmpeg and mpv: Now we know something is indeed wr

```bash
file flag.mp4

flag.mp4: Apple QuickTime movie (fast start)
```

**Expected:** $ mpv flag.mp4

 (+) Audio --aid=1 (*) (aac 1ch 44100Hz)

File tags:

 Album_Artist: Voice Recorder

 Date: 2019

 Title: Recording (2)

[ffmpeg/audio] aac: channel element 0.4 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: channel element 0.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: Reserved bit set.

[ffmpeg/audio] aac: channel element 0.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: channel element 1.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: Number of bands (8) exceeds limit (2).

...

### analysis: What we’re dealing with (command 3)

First thing I did was to check the downloaded file: Running strings we can see, there’s a message concatenated at the end. At first I thought that would be it but boy I was wrong… After trying to understand what the message is actually about, I decided to remove it from the end of .mp4 file just like it told me to. Not sure what was its purpose but maybe just to reassure people that the challenge is solvable. Next I tried to decode the file with ffmpeg and mpv: Now we know something is indeed wr

```bash
strings flag.mp4

...

dk40L

l@wP

DELETETHIS MESSAGE, IT IS NOT A PART OF THE PROBLEM, IF YOU LIKE THE PROBLEM PLEASE LEAVE A LIKE ON THE CTFLEARN WEBSITE!
```

**Expected:** $ mpv flag.mp4

 (+) Audio --aid=1 (*) (aac 1ch 44100Hz)

File tags:

 Album_Artist: Voice Recorder

 Date: 2019

 Title: Recording (2)

[ffmpeg/audio] aac: channel element 0.4 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: channel element 0.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: Reserved bit set.

[ffmpeg/audio] aac: channel element 0.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: channel element 1.0 is not allocated

Error decoding audio.

[ffmpeg/audio] aac: Number of bands (8) exceeds limit (2).

...

### analysis: MP4 container structure

Before we continue, we must know the structure of .mp4 file down to raw bytes. To play a multimedia file, the decoder must know the parameters like resolution, framerate, length amd other important metadata. Bitstreams of popular multimedia codecs like H.264, AV1 often do not contain these parameters. Also if we want to play more than one codec at once, multimedia containers like .mp4 are the only option. They provide accurate timestamps so the player can synchronize for example audio sampled 44

Documented artifact:
00000000: 0000 0014 6674 7970 6973 6f6d 0000 0200  ....ftypisom....

00000010: 6d70 3431 0000 0008 6672 6565 03d5 55e5  mp41....free..U.

00000020: 6d64 6174 0000 00d1 6588 8200 1f5f fff8  mdat....e...._..

00000030: 228a 0002 2dbe 38c7 1939 3939 3939 3939  "...-.8..9999999

00000040: 3939 3939 3939 3939 3939 393a ebae baeb  99999999999:....

00000050: aeba ebae baeb aeba ebae baeb aeba ebae  ................

...

**Expected:** we see is the ftypisom word which represents an ftyp atom with isom brand.

### analysis: MP4 container structure (command 2)

Before we continue, we must know the structure of .mp4 file down to raw bytes. To play a multimedia file, the decoder must know the parameters like resolution, framerate, length amd other important metadata. Bitstreams of popular multimedia codecs like H.264, AV1 often do not contain these parameters. Also if we want to play more than one codec at once, multimedia containers like .mp4 are the only option. They provide accurate timestamps so the player can synchronize for example audio sampled 44

Documented artifact:
atom code  version

               v         v

    0x00000014 ftyp isom 0x00000200 mp41

    ^               ^               ^

atom size         brand     compatible brands

**Expected:** we see is the ftypisom word which represents an ftyp atom with isom brand.

### analysis: MP4 container structure (command 3)

Before we continue, we must know the structure of .mp4 file down to raw bytes. To play a multimedia file, the decoder must know the parameters like resolution, framerate, length amd other important metadata. Bitstreams of popular multimedia codecs like H.264, AV1 often do not contain these parameters. Also if we want to play more than one codec at once, multimedia containers like .mp4 are the only option. They provide accurate timestamps so the player can synchronize for example audio sampled 44

Documented artifact:
0x00000000 free

    ^          ^

atom size  atom code

**Expected:** we see is the ftypisom word which represents an ftyp atom with isom brand.

### analysis: Fixing the MP4

The flag.mp4 file looks like this: It’s quite different from what we learned with the sample file. We can see the moov atom along with its subatoms. I found it a bit strange the file starts with REDK. It is meant to be the size of moov atom but clearly our file isn’t larger than 1 GB (it’s 400 KB). The placement of moov file at the beginning is called a fast start (like the file command told us). We won’t get into much detail but this essentially if the moov is at the end, the entire file needs

Documented artifact:
00000000: 5245 444b 6d6f 6f76 0000 006c 6d76 6864  REDKmoov...lmvhd

00000010: 0000 0000 da29 4a68 da29 4a68 0000 ac44  .....)Jh.)Jh...D

00000020: 0015 d3fc 0001 0000 0100 0000 0000 0000  ................

00000030: 0000 0000 0001 0000 0000 0000 0000 0000  ................

00000040: 0000 0000 0001 0000 0000 0000 0000 0000  ................

00000050: 0000 0000 4000 0000 0000 0000 0000 0000  ....@...........

00000060: 0000 0000 0000 0000 0000 0000 0000 0000  ................

00000070: 0000 0003 0000 17c1 7472 616b 0000 005c  ........trak...\

00000080: 746b 6864 0000 0001 da29 4a68 da29 4a68  tkhd.....)Jh.)Jh

00000090: 0000 0002 0000 0000 0015 d3fc 0000 0000  ................

...

### analysis: Fixing the MP4 (command 2)

The flag.mp4 file looks like this: It’s quite different from what we learned with the sample file. We can see the moov atom along with its subatoms. I found it a bit strange the file starts with REDK. It is meant to be the size of moov atom but clearly our file isn’t larger than 1 GB (it’s 400 KB). The placement of moov file at the beginning is called a fast start (like the file command told us). We won’t get into much detail but this essentially if the moov is at the end, the entire file needs

Documented artifact:
...

00001870: 7374 0000 001c a964 6179 0000 0014 6461  st.....day....da

00001880: 7461 0000 0001 0000 0000 3230 3139 0000  ta........2019..

00001890: 0025 a96e 616d 0000 001d 6461 7461 0000  .%.nam....data..

000018a0: 0001 0000 0000 5265 636f 7264 696e 6720  ......Recording 

000018b0: 2832 2900 0000 2661 4152 5400 0000 1e64  (2)...&aART....d

000018c0: 6174 6100 0000 0100 0000 0056 6f69 6365  ata........Voice

000018d0: 2052 6563 6f72 6465 7200 0000 0858 7472   Recorder....Xtr

000018e0: 6100 0000 1866 7479 706d 7034 3200 0000  a....ftypmp42...

000018f0: 006d 7034 3169 736f 6d00 0000 2875 7569  .mp41isom...(uui

00001900: 645c a708 fb32 8e42 05a8 6165 0eca 0a95  d\...2.B..ae....

00001910: 9600 0000 0c31 302e 302e 3138 3336 332e  .....10.0.18363.

00001920: 3052 4544 4b6d 6461 7400 0000 0000 0000  0REDKmdat.......

00001930: 1007 1e18 ac24 260a 0484 8220 b110 4c14  .....$&.... ..L.

...

### analysis: Calculating atom sizes

To calculate mdat atom size we can substract its offset from the entire file size (with the message at the end removed) as mdat is the last atom in this case. If there was moov atom after mdat (so without fast start), we would take the offset of moov atom instead of the file size. For this file it’s: 407962 - 0x1921 = 401529 = 0x62079 For the moov atom size, we should use the distance to the next atom at its level. That can be tricky since it’s necessary to know atoms like trak, tkhd, mdia, st s

Documented artifact:
-00001920: 3052 4544 4b6d 6461 7400 0000 0000 0000  0REDKmdat.......

+00001920: 3000 0620 796d 6461 7400 0000 0000 0000  0.. ymdat.......

### analysis: Calculating atom sizes (command 2)

To calculate mdat atom size we can substract its offset from the entire file size (with the message at the end removed) as mdat is the last atom in this case. If there was moov atom after mdat (so without fast start), we would take the offset of moov atom instead of the file size. For this file it’s: 407962 - 0x1921 = 401529 = 0x62079 For the moov atom size, we should use the distance to the next atom at its level. That can be tricky since it’s necessary to know atoms like trak, tkhd, mdia, st s

Documented artifact:
-00000000: 5245 444b 6d6f 6f76 0000 006c 6d76 6864  REDKmoov...lmvhd

+00000000: 0000 18e1 6d6f 6f76 0000 006c 6d76 6864  ....moov...lmvhd

### analysis: Chunk offset

At first I thought the challenge will be over at this point. REDK offsets were replaced and everything should be good however ffmpeg still compilained about the aac stream throwing number of different bitstream errors. This part took me the most time as I couldn’t figure out what was wrong. I tried moving the atoms around, changing track IDs but the result was the same. At this point I even started to wonder if flag was in the audio recording, maybe it was somewhere else and I missed it. After a

Documented artifact:
00000050: 0000 0000 4000 0000 0000 0000 0000 0000  ....@...........

### analysis: Chunk offset (command 2)

At first I thought the challenge will be over at this point. REDK offsets were replaced and everything should be good however ffmpeg still compilained about the aac stream throwing number of different bitstream errors. This part took me the most time as I couldn’t figure out what was wrong. I tried moving the atoms around, changing track IDs but the result was the same. At this point I even started to wonder if flag was in the audio recording, maybe it was somewhere else and I missed it. After a

Documented artifact:
00001810: 5500 0000 f600 0001 4c00 0001 4600 0000  U.......L...F...

 00001820: e100 0000 1473 7463 6f00 0000 0000 0000  .....stco.......

-00001830: 0100 0000 5000 0000 ac75 6474 6100 0000  ....P....udta...

+00001830: 0100 0019 3100 0000 ac75 6474 6100 0000  ....P....udta...

 00001840: 9c6d 6574 6100 0000 0000 0000 2168 646c  .meta.......!hdl

## Source

- Repository: `url/oloke-xyz-9ce9d82e42`
- Path: `https://oloke.xyz:443/posts/ctf-writeup-f1l3-m1x3r-2/`
- Commit: ``
- URL: https://oloke.xyz:443/posts/ctf-writeup-f1l3-m1x3r-2/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
