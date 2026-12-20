# flag copia

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09AF2E24BDD364BC`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/misc/easy/shadow-garden/writeup.pdf
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/easy/shadow-garden/writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

An encrypted transmission from The Eminence himself has been intercepted, an ancient video relic known only as intro.mkv. Once a symbol of power, it has now been tainted. The Cult of Diablos has corrupted the signal, twisting its form and shrouding its true purpose in static and chaos. Our analysts believe fragments of Shadow's will still remain within. What you see is merely the surface, the truth lies buried beneath layers of distortion. Your task is simple in words, but heavy in consequence: restore what has been lost. Recover the hidden essence of the transmission and prove your worth to the Shadow Garden. "Those who see only light will never uncover the truth that dwells in the dark."

## Concept

Always check metadata ﬁrst in forensics/steganography/misc challenges: Note: The data shown are only a subset of the available ones. Not all are rele- vant to the challenge, so only the most notable ﬁelds are included. Category: MISC (Forensics / Steganography) Difﬁculty: Easy-Medium Note: The ﬂag used is ﬁctitious and meant to preserve the challenge-solving experience.

## Objective

Reproduce the documented solution for flag copia and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- WPCTF 2025 - Shadow Garden - Writeup
- Metadata Analysis
- Initial Reconnaissance
- Part 2: Video Analysis

## Tools

python, file, audacity

## Phases

### analysis: WPCTF 2025 - Shadow Garden - Writeup

Category: MISC (Forensics / Steganography) Difﬁculty: Easy-Medium Note: The ﬂag used is ﬁctitious and meant to preserve the challenge-solving experience.

**Expected:** $ file ιηтrσ.mkv
ιηтrσ.mkv: Matroska data
...
$ mediainfo ιηтrσ.mkv
...
General
...
Format : Matroska
...
File size :
522 MiB
...
Duration : 1 min 29 s
Comment :
S33d 0.O p3 ratio Nx0r

### analysis: Metadata Analysis

Always check metadata ﬁrst in forensics/steganography/misc challenges: Note: The data shown are only a subset of the available ones. Not all are rele- vant to the challenge, so only the most notable ﬁelds are included. Category: MISC (Forensics / Steganography) Difﬁculty: Easy-Medium Note: The ﬂag used is ﬁctitious and meant to preserve the challenge-solving experience.

**Expected:** $ file ιηтrσ.mkv
ιηтrσ.mkv: Matroska data
...
$ mediainfo ιηтrσ.mkv
...
General
...
Format : Matroska
...
File size :
522 MiB
...
Duration : 1 min 29 s
Comment :
S33d 0.O p3 ratio Nx0r

### recon: Initial Reconnaissance

First Look at the File Opening the video in VLC shows something interesting: • 0:00 - 0:22: Normal anime intro (The Eminence in Shadow) • 0:22 - 1:29: Video becomes completely pixelated/glitched

**Expected:** $ ffmpeg -i ιηтrσ.mkv -vn audio.wav

### analysis: Part 2: Video Analysis

Thinking: The visual observation showed horizontal scrolling movement. If the encryption were static, we wouldn't see any movement at all. The noise must Now let's tackle the glitched video section. We already have a critical hint from be changing per frame somehow! the metadata: S33d 0.O p3 ratio Nx0r (Seed 0, Noise XOR).

```python
while True:
# Get video dimensions
# Extract a frame from the middle of the glitch
decrypted = cv2.bitwise_xor(frame, rolled_noise)
```

**Expected:** ret, frame = cap.read()
cap = cv2.VideoCapture(
'ιηтrσ.mkv'
)
cap = cv2.VideoCapture(
'ιηтrσ.mkv'
)
...
if not ret:
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
test_frame = 2000 # Middle of glitched section
# Save result
...
break
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
cap.set(cv2.CAP_PROP_POS_FRAMES, test_frame)
filename = f'<REDACTED_FLAG>.png'
cap.release()
ret, frame = cap.read()
cv2.imwrite(filename, decrypted)

### analysis: Understanding the Visual Glitch

The left-scrolling motion suggests the noise is being shifted horizontally for Let's extract some frames around the glitch start to analyze: each frame. Let's test this theory: Excellent! The rolling noise approach works, QR codes are now visible.

```python
if diff > threshold:
# Generate noise using seed from hint
decrypted_direct = cv2.bitwise_xor(frame, noise)
# Test on several frames
if stable_count == 0:
SEED =
0
test_rolling_pattern(
'ιηтrσ.mkv'
, noise, glitch_start,
$ ffmpeg -i ιηтrσ.mkv -vf "select='between(t,21,23)'" -vsync 0
first_anomaly = frame_idx
np.random.seed(SEED)
# Save for visual inspection
test_frames=[2000, 2100, 2200])
import cv2
frame_%04d.png
stable_count += 1
noise = np.random.randint(0, 256, (
height
,
width
,
3
), dtype=n-
cv2.imwrite('test_direct_xor.png', decrypted_direct)
import numpy as np
p.uint8)
print(f"[+] Saved test_direct_xor.png")
if stable_count >= min_stable:
print("[*] Checking result...")
# Generate noise using seed from hint
```

**Expected:** if prev_frame is not None:
cap.release()
diff = calculate_frame_difference(prev_frame, frame)
print(f"[*] Video dimensions: {width}x{height}")
...
cap.release()
...
# Direct XOR with noise
...
cap.release()
print(f"[+] Generated noise matrix: {noise.shape}")

### analysis: Output

:

**Expected:** print("\n[*] Testing rolling noise hypothesis...")
...
prev_frame = frame.copy()
else:

### analysis: Direct XOR

The most straightforward approach. Let's try XOR-ing a glitched frame directly with our noise: Understanding the mechanism: Perfect! The glitch starts exactly at frame 1320. Generating Noise Pattern from Metadata Hint Now let's use the metadata hint we found earlier: S33d 0.O p3 ratio Nx0r The frame is still completely pixelated. Direct XOR isn't the solution. This creates the visual left-scrolling effect!

```python
# Calculate offset from glitch start
"""
offset = frame_num - glitch_start
cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)
import cv2
# Hypothesis: shift amount = offset (modulo width for
```

**Expected:** """
[*] Scanning for glitch start...
ret, frame = cap.read()
Detect when the glitch starts by finding sustained high frame
...
[+] Glitch detected at frame 1320 (~22.00s)
differences
...
frame_idx = 0
shift = offset % width
prev_frame = None
...
p.uint8)
# XOR with rolled noise

### analysis: Direct XOR (command 2)

The most straightforward approach. Let's try XOR-ing a glitched frame directly with our noise: Understanding the mechanism: Perfect! The glitch starts exactly at frame 1320. Generating Noise Pattern from Metadata Hint Now let's use the metadata hint we found earlier: S33d 0.O p3 ratio Nx0r The frame is still completely pixelated. Direct XOR isn't the solution. This creates the visual left-scrolling effect!

```python
import numpy as np
cycling)
```

**Expected:** """
[*] Scanning for glitch start...
ret, frame = cap.read()
Detect when the glitch starts by finding sustained high frame
...
[+] Glitch detected at frame 1320 (~22.00s)
differences
...
frame_idx = 0
shift = offset % width
prev_frame = None
...
p.uint8)
# XOR with rolled noise

### analysis: Direct XOR (command 3)

The most straightforward approach. Let's try XOR-ing a glitched frame directly with our noise: Understanding the mechanism: Perfect! The glitch starts exactly at frame 1320. Generating Noise Pattern from Metadata Hint Now let's use the metadata hint we found earlier: S33d 0.O p3 ratio Nx0r The frame is still completely pixelated. Direct XOR isn't the solution. This creates the visual left-scrolling effect!

```python
stable_count = 0
# Generate noise using seed from hint
# Roll noise LEFT (negative) - matches visual left-scrol-
first_anomaly = None
SEED =
0
ling
np.random.seed(SEED)
import cv2
rolled_noise = np.roll(noise, -shift, axis=1)
print("[*] Scanning for glitch start...")
noise = np.random.randint(0, 256, (
1080
,
1920
,
3
), dtype=n-
import numpy as np
```

**Expected:** """
[*] Scanning for glitch start...
ret, frame = cap.read()
Detect when the glitch starts by finding sustained high frame
...
[+] Glitch detected at frame 1320 (~22.00s)
differences
...
frame_idx = 0
shift = offset % width
prev_frame = None
...
p.uint8)
# XOR with rolled noise

### analysis: Comparing frames:

• Frame 1260 (21s) : Normal anime content test_rolling_frame2000.png test_rolling_frame2100.png • Frame 1320 (22s) : Completely pixelated • Frame 1320+ : Pixelated with visible horizontal movement The transition is instant and the pattern shows left-scrolling motion .

```python
st_anomaly} (~{first_anomaly/fps:.2f}s)")
print(noise[0:3, 0:3, 0])
from pyzbar.pyzbar import decode
noise = np.random.randint(0, 256, (
1080
,
1920
,
3
), dtype=n-
```

**Expected:** SEED =
0
print(f"[+] Glitch detected at frame {fir-
print(f"[*] Noise sample (top-left corner):")
# Try to detect QR code
np.random.seed(SEED)
...
return first_anomaly
gray = cv2.cvtColor(decrypted_direct, cv2.COLOR_BGR2GRAY)
p.uint8)
...
else:
qr_codes = decode(gray)
stable_count = 0
glitch_start =
1320
...
first_anomaly = None
if qr_codes:
print(f"[+] QR detected: {qr_codes[0].data.decode()}")

### analysis: Frame-by-Frame Difference Analysis

test_rolling_frame2200.png Now we have our noise matrix. According to the hint, we need to XOR frames

**Expected:** frame_idx += 1
print("[-] No QR code detected")
# Mathematical model:
# If noise scrolls left, that means each frame uses the noise
[*] Video dimensions: 1920x1080
cap.release()
# rolled/shifted by some amount based on the frame number
[+] Generated noise matrix: (1080, 1920, 3)
import cv2
return None
[*] Noise sample (top-left corner):
import numpy as np
...
def test_rolling_pattern(video_path, noise, glitch_start, te-
[[172 140 196]
# Detect glitch
st_frames):
[106 192 104]
def calculate_frame_difference(frame1, frame2):
glitch_start = detect_glitch_start(
'ιηтrσ.mkv'
)
"""Test XOR with horizontally rolled noise"""
[136 125 154]]
"""Calculate mean absolute difference between frames"""
cap = cv2.VideoCapture(video_path)
gray1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)
width = noise.shape[1]
gray2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)
return np.mean(cv2.absdiff(gray1, gray2))
...
print(f"[*] Testing on frames: {test_frames}")

### analysis: Analyzing Batch Structure

We're getting different characters from different frames. Let's ﬁgure out how many frames contain each QR code:

```python
if qr_codes:
try:
last_qr = qr_codes[0].data.decode('utf-8')
import cv2
except:
import numpy as np
pass
from pyzbar.pyzbar import decode
frames_in_batch += 1
# Generate noise matrix using seed from metadata hint
SEED =
0
# Process batch every N frames
np.random.seed(SEED)
if frames_in_batch % batch_size == 0:
noise = np.random.randint(0, 256, (
1080
,
1920
,
3
), dtype=n-
if last_qr:
p.uint8)
flag += last_qr
print(last_qr, end='', flush=True)
# Frame where glitch starts
glitch_start =
1320
# Stop at closing brace
if last_qr == '}':
def extract_complete_flag(video_path, noise, glitch_start, au-
break
dio_prefix, batch_size):
cap = cv2.VideoCapture(video_path)
last_qr = None
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_idx += 1
# Start from glitch frame
cap.set(cv2.CAP_PROP_POS_FRAMES, glitch_start)
cap.release()
print(f"\n\nFinal flag: {flag}")
frame_idx = glitch_start
return flag
frames_in_batch = 0
flag = audio_prefix
# Run extraction
last_qr = None
final_flag = extract_complete_flag(
'ιηтrσ.mkv'
, noise, glitch_-
start, audio_prefix="
<REDACTED_FLAG>
", batch_size=
30
)
print(f"Progress: {flag}", end='', flush=True)
```

**Expected:** # Get first detection
...
while True:

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/misc/easy/shadow-garden/writeup.pdf`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/easy/shadow-garden/writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
