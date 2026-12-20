# Matryoshka Protocol — Full Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80A81CF73E314D3D`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Matryoshka_Protocol_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Matryoshka_Protocol_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge Name: Matryoshka Protocol Category: Digital Forensics / Steganography / Signal Processing / Cryptography Points: 250 Flag Format: <REDACTED_FLAG>"Rows lie. Columns don’t" Flag:

## Concept

Reproduce the documented solution for Matryoshka Protocol — Full Challenge Writeup and recover the flag.

## Objective

Reproduce the documented solution for Matryoshka Protocol — Full Challenge Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 9/10 snippets parsed; none executed.

## Indicators

- Initial File Analysis
- Initial File Analysis (command 2)
- Inspecting PNG Metadata
- 3. Failed Attempts & Methodological Pivots

## Tools

python, strings, file, binwalk, exiftool, zsteg, openssl

## Phases

### analysis: Initial File Analysis

Inspecting the provided file relic.png: relic.png is composed of: Bytes 0 to 320540: Valid PNG image stream (320,541 bytes). Bytes 320541 to 5442823: Appended ZIP archive (5,122,283 bytes). Inspecting the appended ZIP file with 7z: The archive is password-protected using ZipCrypto and contains a single file, tape.wav.

```bash
ls -lh relic.png
-rw-r--r-- 1 boss boss 5.2M Oct 25 20:44 relic.png

file relic.png
relic.png: PNG image data, 512 x 512, 8-bit/color RGB, non-interlaced

binwalk relic.png
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, total size: 320541 bytes
320541        0x4E41D         ZIP archive, file count: 1, total size: 5122283 bytes
```

### analysis: Initial File Analysis (command 2)

Inspecting the provided file relic.png: relic.png is composed of: Bytes 0 to 320540: Valid PNG image stream (320,541 bytes). Bytes 320541 to 5442823: Appended ZIP archive (5,122,283 bytes). Inspecting the appended ZIP file with 7z: The archive is password-protected using ZipCrypto and contains a single file, tape.wav.

```bash
7z l -slt archive.zip
Path = archive.zip
Type = zip
Physical Size = 5122283
----------
Path = tape.wav
Size = 5760044
Packed Size = 5122101
Encrypted = +
Method = ZipCrypto Deflate:Maximum
```

### analysis: Inspecting PNG Metadata

Running exiftool: Decoding the base64 comment: The comment is an intentional decoy flag designed to catch automated or superficial regex scrapers.

```bash
echo "Q1RGe24xY2VfdHJ5X2J1dF9uMH0=" | base64 -d
```

**Expected:** ExifTool Version Number         : 13.55
File Name                       : relic.png
File Size                       : 5.4 MB
Image Width                     : 512
Image Height                    : 512
Bit Depth                       : 8
Color Type                      : RGB
Comment                         : Q1RGe24xY2VfdHJ5X2J1dF9uMH0=
Software                        : relic-encoder 0.9
Warning                         : [minor] Trailer data after PNG IEND chunk

### lateral_movement: 3. Failed Attempts & Methodological Pivots

Perform the documented 3. Failed Attempts & Methodological Pivots step.

**Expected:** [Initial PNG File]
        │
        ├── Attempt 1: Standard Stego Tools (zsteg, row LSB) ──────► FAILED (White noise)
        │       │
        │       └── Pivot: Column-Major LSB Scan ──────────────────► SUCCESS (Found Zip Password)
        │
[Extracted tape.wav]
        │
        ├── Attempt 2: Channel 0 Audio Transcription (Whisper) ───► FAILED (Synthesized FSK modem noise)
        │       │
        │       └── Pivot: Instantaneous Frequency Analysis ──────► SUCCESS (FSK Demodulation @ 100 Baud)
        │
        ├── Attempt 3: Channel 1 Direct Morse Translation ────────► FAILED ("1ROTÄESFFDA" / "EEEENAEETNI...")
        │       │
        │       ├── Sub-attempt 3a: Caesar / ROT Decryption ──────► FAILED
        │       ├── Sub-attempt 3b: Language Identification ───────► FAILED
        │       └── Pivot: Temporal Reversal (Time Inversion) ────► SUCCESS ("NULLSECTOR9")
        │
[Encrypted Signal Payload]
        │
        └── Decryption with "nullsector9" (AES-256-CBC PBKDF2) ────

### analysis: Phase 1: Breaking the Image Layer (`relic.png`)

Analyzing the spatial characteristics of relic.png in Python: The image has a directional gradient structure where Channel 0 corresponds to the horizontal axis (X) and Channel 1 to the vertical axis (Y). Applying the hint "Rows lie. Columns don't", we scan all bit planes in column-major order: Output: Byte breakdown: 0x0041 (65 decimal): Big-endian 16-bit length prefix. Followed by exactly 65 bytes of ASCII plaintext: tape key: lowercase of what you hear. zip pass: relic-9Q4x-cipher This extract

```python
from PIL import Image
import numpy as np

img = Image.open("relic.png")
arr = np.array(img)

# Inspect mean values across axes
col_means = arr[:, :, 0].mean(axis=0) # Channel 0 down columns: varies 1.39 to 247.71
row_means = arr[:, :, 1].mean(axis=1) # Channel 1 across rows: varies 6.90 to 247.45
```

**Expected:** Found in Channel R bit 1:
b'\x00Atape key: lowercase of what you hear. zip pass: relic-9Q4x-cipher2D\x94f@...'

### analysis: Phase 1: Breaking the Image Layer (`relic.png`) (command 2)

Analyzing the spatial characteristics of relic.png in Python: The image has a directional gradient structure where Channel 0 corresponds to the horizontal axis (X) and Channel 1 to the vertical axis (Y). Applying the hint "Rows lie. Columns don't", we scan all bit planes in column-major order: Output: Byte breakdown: 0x0041 (65 decimal): Big-endian 16-bit length prefix. Followed by exactly 65 bytes of ASCII plaintext: tape key: lowercase of what you hear. zip pass: relic-9Q4x-cipher This extract

```python
from PIL import Image
import numpy as np

img = Image.open("relic.png")
arr = np.array(img)

for c_idx, c_name in enumerate(["R", "G", "B"]):
    for bit in range(8):
        plane = (arr[:, :, c_idx] >> bit) & 1
        # Traverse column-by-column (Fortran order)
        bits_col = plane.T.flatten()
        bytes_col = np.packbits(bits_col).tobytes()
        
        # Check printable length
        if b"zip pass:" in bytes_col:
            print(f"Found in Channel {c_name} bit {bit}:")
            print(bytes_col[:80])
```

**Expected:** Found in Channel R bit 1:
b'\x00Atape key: lowercase of what you hear. zip pass: relic-9Q4x-cipher2D\x94f@...'

### exfiltration: Phase 2: Archive Extraction

Extracting tape.wav from archive.zip using the recovered passphrase: File inspection: Name: tape.wav Format: RIFF WAVE audio, Microsoft PCM, 16-bit signed stereo, 48,000 Hz Duration: Exactly 30.000 seconds (1,440,000 frames) File size: 5,760,044 bytes Comparing Channel 0 (Left) and Channel 1 (Right): The channels carry completely independent signals.

```python
import zipfile

with zipfile.ZipFile("archive.zip") as zf:
    zf.extract("tape.wav", pwd=
```

### exfiltration: Phase 2: Archive Extraction (command 2)

Extracting tape.wav from archive.zip using the recovered passphrase: File inspection: Name: tape.wav Format: RIFF WAVE audio, Microsoft PCM, 16-bit signed stereo, 48,000 Hz Duration: Exactly 30.000 seconds (1,440,000 frames) File size: 5,760,044 bytes Comparing Channel 0 (Left) and Channel 1 (Right): The channels carry completely independent signals.

```python
import scipy.io.wavfile as wav
import numpy as np

rate, data = wav.read("tape.wav")
diff = data[:, 0].astype(int) - data[:, 1].astype(int)
print("Channels differ:", np.any(diff != 0)) # True
```

### analysis: Phase 3: Left Channel Signal Demodulation (Channel 0)

Scanning Channel 0 for active segments shows silence/hiss except between 2.000000s and 8.000000s (sample indices 96000 to 384000), an exact 6.0000-second transmission (288,000 samples). Spectral analysis of this window reveals two dominant frequencies: Mark frequency: 2600.0 Hz Space frequency: 1800.0 Hz Calculating symbol durations: Run lengths of frequency transitions occur at multiples of 480 samples. Baud rate: $48000 / 480 = 100\$. Total symbols: $288,000 / 480 = 600\$

```python
import numpy as np
import scipy.io.wavfile as wav

rate, data = wav.read("tape.wav")
sig = data[96000:384000, 0].astype(float)

symbol_len = 480
n_symbols = 600

t = np.arange(symbol_len) / rate
cos_1800 = np.cos(2 * np.pi * 1800 * t)
sin_1800 = np.sin(2 * np.pi * 1800 * t)
cos_2600 = np.cos(2 * np.pi * 2600 * t)
sin_2600 = np.sin(2 * np.pi * 2600 * t)

bits = []
for i in range(n_symbols):
    chunk = sig[i*symbol_len : (i+1)*symbol_len]
    p1800 = np.sum(chunk * cos_1800)**2 + np.sum(chunk * sin_1800)**2
    p2600 = np.sum(chunk * cos_2600)**2 + np.sum(chunk * sin_2600)**2
    bits.append("1" if p2600 > p1800 else "0")

bitstream = "".join(bits)
```

**Expected:** shows silence/hiss except between 2.

### analysis: Phase 3: Left Channel Signal Demodulation (Channel 0) (command 2)

Scanning Channel 0 for active segments shows silence/hiss except between 2.000000s and 8.000000s (sample indices 96000 to 384000), an exact 6.0000-second transmission (288,000 samples). Spectral analysis of this window reveals two dominant frequencies: Mark frequency: 2600.0 Hz Space frequency: 1800.0 Hz Calculating symbol durations: Run lengths of frequency transitions occur at multiples of 480 samples. Baud rate: $48000 / 480 = 100\$. Total symbols: $288,000 / 480 = 600\$

```python
import zlib

payload = payload_bytes[2:66] # 64 bytes
crc_trailer = payload_bytes[66:70]
crc_calc = zlib.crc32(payload)

assert crc_calc.to_bytes(4, "big") == crc_trailer
print("CRC32 Verification: PASSED (0x2DFAF280)")
```

**Expected:** shows silence/hiss except between 2.

### exfiltration: Phase 4: Right Channel Audio Key Extraction (Channel 1)

Scanning Channel 1 for active segments: Inactive / noise: 0.0s to 14.65s. Active keyed tone: 14.651s to 24.999s. Continuous carrier: 25.0s to 30.0s (5.0-second end marker). Frequency: Exclusively 650.0 Hz. Measuring the unit timing grid: First tone begins at sample 703269 ($t \approx 14.6514\text{ s}$). Unit duration: Exactly 4320 samples ($4320 / 48000 = 0.0900\text{ s} = 90\text{ ms}$). A dot (dit) is 1 unit ($4320$ samples). A dash (dah) is 3 units ($12960$ samples). An intra-character space

```python
import numpy as np
import scipy.io.wavfile as wav

rate, data = wav.read("tape.wav")
c1 = data[:, 1].astype(float)
t = np.arange(len(c1)) / rate
cos_650 = np.cos(2 * np.pi * 650 * t)
sin_650 = np.sin(2 * np.pi * 650 * t)
window = 480
i_comp = np.convolve(c1 * cos_650, np.ones(window)/window, mode="same")
q_comp = np.convolve(c1 * sin_650, np.ones(window)/window, mode="same")
env = np.sqrt(i_comp**2 + q_comp**2)

start_sample = 703269
unit = 4320

units = []
for u in range(118):
    s = start_sample + u * unit
    val = np.mean(env[s+500 : s+unit-500])
    units.append("1" if val > 5000 else "0")

grid_str = "".join(units)
```

**Expected:** 1011101110111011100010111010001110111011100011100010111010111000100010101000101011101000101011101000111010100010111000

### exploitation: The Time-Reversal Solution:

Inverting the bitstream temporally (grid_str[::-1]): Splitting on 000 (letter gaps) and translating: The reversed audio spells: NULLSECTOR9 Per the prompt instruction (*"tape key: lowercase of what you hear"*), the passphrase is: nullsector9

**Expected:** 1110100010101110001011101010001011101010001010100010001110101110100011100011101110111000101110100011101110111011101

## Lessons Learned

- Dimensional Traversal in Steganography: When a steganographic hint mentions rows vs.
- Columns don't"), standard row-major scanning (arr[y, x]) will completely jumble the data.
- Inspecting the bitstream in column-major order (arr.T or Fortran order) is mandatory.
- Decoy Awareness: Metadata comments (e.g.
- ) are often deliberately placed to trigger pattern matchers and misdirect triage.
- Validating against the required flag format (<REDACTED_FLAG>

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Matryoshka_Protocol_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Matryoshka_Protocol_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
