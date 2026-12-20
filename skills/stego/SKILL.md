---
id: stego-category-overview
name: Steganography category workflow
description: Category-level steganography workflow: image/audio/video LSB, bit planes, metadata/chunks, spectrograms, hidden archives, polyglots, and nested payloads.
category: stego
version: 1.0.0
level: category
triggers: [stego, steganography, lsb, hidden, spectrogram, png, audio, image]
tools: []
artifacts: []
requires: []
auto: false
trusted: true
priority: 60
network: false
validation: authored
evaluation_status: authored
depends_on: []
references: []
created_at: 2026-12-20
updated_at: 2026-12-20
---
# Steganography category workflow

## Workflow

1. Inspect metadata, chunks, appended data, entropy, and bit planes before expensive extraction.
2. Test category-appropriate LSB/audio/spectrogram/polyglot/archive hypotheses and record derived artifacts.
3. Decode nested payloads, correlate intermediate secrets, and verify the final flag.
