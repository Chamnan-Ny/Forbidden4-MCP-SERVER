---
id: stego-bitplanes-spectrogram
name: Bit planes, channels, spectrograms, and steghide
description: Expose image LSB/bit-plane and channel stego, render audio spectrograms for SSTV/FSK/text, and crack steghide passphrases with stegseek.
category: stego
triggers: [stego, lsb, bit plane, channel, palette, spectrogram, sstv, dtmf, fsk, steghide, stegseek, audio, image]
tools: []
requires: [attachment]
auto: true
trusted: true
priority: 95
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-fetching-secrets-stego-4c3a24]
references: [skill:stego-category-overview, skill:challenge-fetching-secrets-stego-4c3a24]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [image_layers, audio_spectrogram, sstv_decode, dtmf_decode, stegseek_crack, stego_palette_sampler, barcode_decode]
---
# Bit planes, channels, spectrograms, and steghide

Run the channel/plane sweep before reaching for zsteg or steghide.

## 1. Image layers

```text
image_layers(relative_path="challenge.png", ocr=true)
```

Writes 24 bit-plane images (R/G/B × 8 bits), R/G/B/A channels, HSV channels, and
an optional XOR diff. With `ocr=true`, Tesseract runs on the most promising
layers and returns text plus flag candidates.

Look for:

- Text or a QR code in one bit plane (usually bit 0 or 7).
- A different image in a channel or an XOR of two frames.
- Palette anomalies: `stego_palette_sampler` for indexed PNGs.
- LSB bytes with `stego.image_lsb`, then `zsteg -a` for exhaustive checks.

```text
barcode_decode(relative_path="challenge.png")
```

A QR/barcode is a direct data channel; decode it before deeper stego work.

## 2. Audio

```text
audio_spectrogram(relative_path="challenge.wav")
audio_spectrogram(relative_path="challenge.mp3", freq_max=4000)
```

Reads the rendered PNG with vision or OCR. Use a low `freq_max` to zoom into
the band where SSTV/DTMF/FSK text lives. For SSTV, use the direct decoder:

```text
sstv_decode(relative_path="recording.wav")
```

It detects the VIS mode, writes each frame as PNG, and OCRs it. Use
`audio_spectrogram` when the mode is unknown or the header is damaged. For
DTMF use `dtmf_decode`.

## 3. Steghide

```text
stegseek_crack(relative_path="challenge.jpg")
```

Uses rockyou when present, otherwise John's list. Returns the passphrase and the
extracted file. If the payload is a zip, pass it to `crack_file`.

Manual checks:

```text
steghide info challenge.jpg
steghide extract -sf challenge.jpg -p ''
zsteg -a challenge.png
```

## 4. Verify

A candidate from a bit plane or spectrogram still needs the challenge format.
Confirm the extracted bytes are not a decoy and match the platform's flag shape.
