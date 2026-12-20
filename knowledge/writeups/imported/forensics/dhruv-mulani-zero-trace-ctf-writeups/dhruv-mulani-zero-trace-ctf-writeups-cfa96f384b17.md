# CTF Challenge Writeup: Hotel Room OSINT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9305F8E83CB0ED9`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: The_lost_hotel/ctf_writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/The_lost_hotel/ctf_writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge Name: hotel_room.mp4 Category: OSINT / Forensics Flag Format: <REDACTED_FLAG>

## Concept

Reproduce the documented solution for CTF Challenge Writeup: Hotel Room OSINT and recover the flag.

## Objective

Reproduce the documented solution for CTF Challenge Writeup: Hotel Room OSINT and recover the flag.

## Prerequisites

- ffprobe — video metadata inspection ffmpeg — frame extraction strings — binary string extraction Python / Pillow — contact sheet assembly web_fetch — Google Drive access attempt Manual visual OSINT — landmark/signage recognition

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Tools

python, strings, file

## Phases

### analysis: Step 1 — Try the Google Drive Link First

Approach: Before touching the video, I tried the easier path: fetch the Google Drive folder to see if there were any additional files, images, or hints inside. Command / Action: Result: The response returned only the page's HTML metadata: Conclusion: Google Drive folder was inaccessible without being logged in. Moved on to the video file itself.

**Expected:** web_fetch https://drive.google.com/drive/folders/1T1kMml9i7T0HH2vbXC8YDSkRFzvgt-Rh
...
title: Chall - Google Drive

### analysis: Step 2 — Video Metadata Inspection with ffprobe

Approach: The first instinct with any media file in a forensics/OSINT CTF is to check the file metadata. Cameras and phones often embed GPS coordinates, device info, timestamps, and other EXIF-like data directly into video files. If the hotel location was embedded in the metadata, this would be the fastest solve. Command: Output (key fields): Result: No GPS coordinates, no location tags, no ©xyz atom, no custom metadata fields. The video was encoded with Lavf58.29.100 (FFmpeg's libavformat), whi

```bash
ffprobe -hide_banner -show_format -show_streams hotel_room.mp4
```

**Expected:** Output (key fields): Result: No GPS coordinates, no location tags, no ©xyz atom, no custom metadata fields.

### analysis: Step 2 — Video Metadata Inspection with ffprobe (command 2)

Approach: The first instinct with any media file in a forensics/OSINT CTF is to check the file metadata. Cameras and phones often embed GPS coordinates, device info, timestamps, and other EXIF-like data directly into video files. If the hotel location was embedded in the metadata, this would be the fastest solve. Command: Output (key fields): Result: No GPS coordinates, no location tags, no ©xyz atom, no custom metadata fields. The video was encoded with Lavf58.29.100 (FFmpeg's libavformat), whi

Documented artifact:
major_brand     : isom
minor_version   : 512
compatible_brands: isomiso2avc1mp41
encoder         : Lavf58.29.100
Duration: 00:00:47.55
Video: h264 (High), yuv420p, 1920x1080, 4858 kb/s, 29.97 fps
Audio: aac (LC), 48000 Hz, stereo, 295 kb/s

**Expected:** Output (key fields): Result: No GPS coordinates, no location tags, no ©xyz atom, no custom metadata fields.

### exfiltration: Step 3 — Raw String Extraction from Binary

Approach: Even when structured metadata is absent, sometimes strings are embedded directly in the binary data of a file — URLs, coordinates, comments, hidden flags, filenames, or ASCII-art clues. I used strings to extract all human-readable text of 8+ characters from the raw binary. Command: Output: Result: Only one quasi-match — gPs4?Hm0 — which is clearly not a GPS coordinate or flag, just a coincidental character sequence in the binary stream. I also ran a broader strings dump without filters

```bash
strings -n 8 hotel_room.mp4 | grep -iE "gps|location|hackctf|flag|\+[0-9]{2}\.[0-9]+"
```

**Expected:** gPs4?Hm0

### exfiltration: Step 4 — Frame Extraction

Approach: Since the video is ~47 seconds long at ~30 fps (~1,425 frames total), viewing it frame-by-frame manually would be tedious. Instead, I used ffmpeg to extract one frame every 3 seconds at a reduced resolution, giving a representative sample of 16 key frames to analyse. Command: Result: 16 JPEG frames extracted: Why 1/3 fps? The video is a slow pan from a hotel room window. Extracting every 3 seconds gives enough coverage without redundancy. The scale reduction to 960px wide speeds up pro

```bash
ffmpeg -i hotel_room.mp4 -vf "fps=1/3,scale=960:-1" frames/f_%03d.jpg
```

### exfiltration: Step 4 — Frame Extraction (command 2)

Approach: Since the video is ~47 seconds long at ~30 fps (~1,425 frames total), viewing it frame-by-frame manually would be tedious. Instead, I used ffmpeg to extract one frame every 3 seconds at a reduced resolution, giving a representative sample of 16 key frames to analyse. Command: Result: 16 JPEG frames extracted: Why 1/3 fps? The video is a slow pan from a hotel room window. Extracting every 3 seconds gives enough coverage without redundancy. The scale reduction to 960px wide speeds up pro

Documented artifact:
f_001.jpg  f_002.jpg  f_003.jpg  f_004.jpg
f_005.jpg  f_006.jpg  f_007.jpg  f_008.jpg
f_009.jpg  f_010.jpg  f_011.jpg  f_012.jpg
f_013.jpg  f_014.jpg  f_015.jpg  f_016.jpg

### analysis: Step 5 — Building Contact Sheets for Visual Analysis

Approach: Instead of viewing 16 separate images one by one, I assembled them into 4 contact sheets (4 frames per sheet, arranged 2×2). This gave an immediate overview of the entire video's visual content. Code: Result: 4 contact sheets produced — sheet_0.jpg through sheet_3.jpg.

```python
from PIL import Image
import glob

fs = sorted(glob.glob('f_*.jpg'))
for k in range(0, len(fs), 4):
    ims = [Image.open(f).resize((640, 360)) for f in fs[k:k+4]]
    W = Image.new('RGB', (1280, 720))
    for i, im in enumerate(ims):
        W.paste(im, ((i % 2) * 640, (i // 2) * 360))
    W.save(f'<REDACTED_FLAG>.jpg')
```

### flag_recovery: Step 8 — Flag Format Verification

The flag format <REDACTED_FLAG>

Documented artifact:
Word 1: ******* = 7 letters
Word 2: ********* = 9 letters
Word 3: ****** = 6 letters
Word 4: **** = 4 letters

### flag_recovery: Step 8 — Flag Format Verification (command 2)

The flag format <REDACTED_FLAG>

Documented artifact:
n-o-v-o-t-e-l     = 7 letters ✅
s-i-n-g-a-p-o-r-e = 9 letters ✅
c-l-a-r-k-e       = 6 letters ✅
q-u-a-y           = 4 letters ✅

### analysis: Final Answer

Perform the documented Final Answer step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `The_lost_hotel/ctf_writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/The_lost_hotel/ctf_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
