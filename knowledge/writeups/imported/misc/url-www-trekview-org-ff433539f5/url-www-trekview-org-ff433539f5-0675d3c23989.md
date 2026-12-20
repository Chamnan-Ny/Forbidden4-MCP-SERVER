# Injecting Telemetry into Video Files (Part 2): A high-level introduction to the mp4 specification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-00C3C783D59F271D`
> Repository: url/www-trekview-org-ff433539f5
> Original path: https://www.trekview.org/blog/injecting-camm-gpmd-telemetry-videos-part-2-mp4-overview/
> Source: https://www.trekview.org/blog/injecting-camm-gpmd-telemetry-videos-part-2-mp4-overview/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

…the Apple team who wrote a brilliant overview to video files atoms (boxes) here that significantly helped me understand the topic and write this post.

## Concept

…the Apple team who wrote a brilliant overview to video files atoms (boxes) here that significantly helped me understand the topic and write this post.

## Objective

Reproduce the documented solution for Injecting Telemetry into Video Files (Part 2): A high-level introduction to the mp4 specification and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ftyp [type ‘mp41’]
mdat [all the data for all tracks are interleaved]
moov [all the header/index info]
    ‘trak’ subtype ‘vide’, name “GoPro AVC”, H.264 video data 
    ‘trak’ subtype ‘soun’, name “GoPro AAC”, to AAC audio data
    ‘trak’ subtype ‘tmcd’, name “GoPro TCD”, starting timecode (time of day as frame since midnight)
    ‘trak’ subtype ‘meta’, name “GoPro MET”, GPMF telemetry

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ffprobe GS018423.mp4

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** Stream #0:0[0x1](eng): Video: h264 (High) (avc1 / 0x31637661), yuv420p(tv, bt709, progressive), 3072x1536 [SAR 1:1 DAR 2:1], 38042 kb/s, 59.94 fps, 59.94 tbr, 600 tbn (default)
Stream #0:1[0x2](eng): Audio: aac (LC) (mp4a / 0x6134706D), 48000 Hz, stereo, fltp, 188 kb/s (default)
Stream #0:2[0x3](eng): Data: bin_data (gpmd / 0x646D7067), 117 kb/s (default)

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** ffprobe 200619_161801314.mp4

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** Stream #0:0[0x1](eng): Data: none (camm / 0x6D6D6163), 2 kb/s (default)
Stream #0:1[0x2](eng): Video: h264 (Baseline) (avc1 / 0x31637661), yuv420p(tv, bt2020nc/bt2020/bt709, progressive), 7680x3840, 103310 kb/s, SAR 1:1 DAR 2:1, 7 fps, 7 tbr, 90k tbn (default)

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
git clone https://github.com/trek-view/telemetry-injector

cd
telemetry-injector
python3
-m
 venv telemetry-injector_venv

source
telemetry-injector_venv/bin/activate
pip3
install

-r
 requirements.txt

cd
tools
```

## Source

- Repository: `url/www-trekview-org-ff433539f5`
- Path: `https://www.trekview.org/blog/injecting-camm-gpmd-telemetry-videos-part-2-mp4-overview/`
- Commit: ``
- URL: https://www.trekview.org/blog/injecting-camm-gpmd-telemetry-videos-part-2-mp4-overview/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
