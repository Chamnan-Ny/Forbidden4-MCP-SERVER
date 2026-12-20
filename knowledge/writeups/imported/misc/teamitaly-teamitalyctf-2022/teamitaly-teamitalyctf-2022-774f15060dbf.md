# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-387E09C251952EA7`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: FamilyBusiness/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/FamilyBusiness/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

You're given a bunch of unknown binary ".pizza" files and a README.md showing how these file are used to encapsulate media. The objective of the challenge is to write a demuxer, convert the videos in a playable format and find all flag pieces present in each file.

## Concept

You're given a bunch of unknown binary ".pizza" files and a README.md showing how these file are used to encapsulate media. The objective of the challenge is to write a demuxer, convert the videos in a playable format and find all flag pieces present in each file.

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution (intended)
- Solution (intended) (command 2)

## Tools

python, file

## Phases

### exploitation: Solution (intended)

The intended solution for this challenge is to integrate a decoder for the PIZF format in libavformat, which is part of ffmpeg. This way we'll be able to decode the format by using a simple ffmpeg format, but we'll have to write a few lines of C. After cloning the ffmpeg repo, we can start by creating a pizfdec.h file in the libavformat folder, which will contain our decoder. Reference pizfdec.h Now we have to register the codec: In libavformat > allformats.c, we have to add extern const AVInput

Documented artifact:
While in `libavformat` > `Makefile`

**Expected:** #include "libavutil/pixdesc.h"
#include "libavutil/intreadwrite.h"
#include "avformat.h"
#include "internal.h"

// Constants (could also go in a separate file)
#define PIZF_MAGIC      MKTAG('P', 'I', 'Z', 'F')

#define PIZF_TXT        MKTAG('_', 'T', 'X', 'T')
#define PIZF_AUD        MKTAG('_', 'A', 'U', 'D')
#define PIZF_VID        MKTAG('_', 'V', 'I', 'D')
#define PIZF_END        MKTAG('_', 'E', 'N', 'D')

#define PIZF_DATA_AUD   MKTAG('d', 'A', 'U', 'D')
#define PIZF_DATA_VID   MKTAG('d', 'V', 'I', 'D')
#define PIZF_DATA_END   MKTAG('d', 'E', 'N', 'D')

const AVCodecTag ff_codec_pizf_video_tags[] = {
    { AV_CODEC_ID_MJPEG,    MKTAG('v', 'J', 'P', 'G') },
    { AV_CODEC_ID_H265,     MKTAG('v', 'H', '6', '5') },
    { AV_CODEC_ID_H264,     MKTAG('v', 'H', '6', '4') },
    { AV_CODEC_ID_MPEG4,    MKTAG('v', 'M', 'P', '4') },
    { AV_CODEC_ID_WMV2,     MKTAG('v', 'W', 'M', 'V') },
    { AV_CODEC_ID_VP9,      MKTAG('v', 'V', 'P', '9') },
    { AV_CODEC_ID_AV1,      MKTAG('v', 'A', 'V'
...
Before building, we have to run the configure script. We'll also enable some libraries in order to decode all codecs
...
We have to install `libdav1d-dev` and `libx264-dev` if we don't have it al

### exploitation: Solution (intended) (command 2)

The intended solution for this challenge is to integrate a decoder for the PIZF format in libavformat, which is part of ffmpeg. This way we'll be able to decode the format by using a simple ffmpeg format, but we'll have to write a few lines of C. After cloning the ffmpeg repo, we can start by creating a pizfdec.h file in the libavformat folder, which will contain our decoder. Reference pizfdec.h Now we have to register the codec: In libavformat > allformats.c, we have to add extern const AVInput

Documented artifact:
There are a total of 7 flag pieces in this challenge.
Most of them are directy shown in the video but some are more hidden (\*).

|    Video     | Flag piece                  | Vcodec |  Acodec   |   #   |
| :----------: | :-------------------------- | :----: | :-------: | :---: |
|   Welcome    | `<REDACTED_FLAG>`          |  h264  |    mp3    | (1/7) |
|   History    | `<REDACTED_FLAG>`      | mjpeg  |  libopus  | (2/7) |
|  Margherita  | `<REDACTED_FLAG>`     |  hevc  |   flac    | (3/7) |
|    Flag\*    | `<REDACTED_FLAG>`  | mpeg4  |    aac    | (4/7) |
|  Traditions  | `<REDACTED_FLAG>`   |  wmv   | libvorbis | (5/7) |
| Technology\* | `<REDACTED_FLAG>` |  vp9   |    aac    | (6/7) |
|   Variety    | `<REDACTED_FLAG>`     |  av1   |  libopus  | (7/7) |

Piece #4 is encoded as hex and written as a comment in the file metadata.
Piece #6 is spelled out during the audio playback of the file.

After successfully finding all the pieces you can rebuild the complet

**Expected:** #include "libavutil/pixdesc.h"
#include "libavutil/intreadwrite.h"
#include "avformat.h"
#include "internal.h"

// Constants (could also go in a separate file)
#define PIZF_MAGIC      MKTAG('P', 'I', 'Z', 'F')

#define PIZF_TXT        MKTAG('_', 'T', 'X', 'T')
#define PIZF_AUD        MKTAG('_', 'A', 'U', 'D')
#define PIZF_VID        MKTAG('_', 'V', 'I', 'D')
#define PIZF_END        MKTAG('_', 'E', 'N', 'D')

#define PIZF_DATA_AUD   MKTAG('d', 'A', 'U', 'D')
#define PIZF_DATA_VID   MKTAG('d', 'V', 'I', 'D')
#define PIZF_DATA_END   MKTAG('d', 'E', 'N', 'D')

const AVCodecTag ff_codec_pizf_video_tags[] = {
    { AV_CODEC_ID_MJPEG,    MKTAG('v', 'J', 'P', 'G') },
    { AV_CODEC_ID_H265,     MKTAG('v', 'H', '6', '5') },
    { AV_CODEC_ID_H264,     MKTAG('v', 'H', '6', '4') },
    { AV_CODEC_ID_MPEG4,    MKTAG('v', 'M', 'P', '4') },
    { AV_CODEC_ID_WMV2,     MKTAG('v', 'W', 'M', 'V') },
    { AV_CODEC_ID_VP9,      MKTAG('v', 'V', 'P', '9') },
    { AV_CODEC_ID_AV1,      MKTAG('v', 'A', 'V'
...
Before building, we have to run the configure script. We'll also enable some libraries in order to decode all codecs
...
We have to install `libdav1d-dev` and `libx264-dev` if we don't have it al

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `FamilyBusiness/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/FamilyBusiness/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
