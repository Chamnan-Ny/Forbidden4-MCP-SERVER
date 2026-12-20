---
id: gap-stego-ai-watermark
name: AI watermark and deep stego
description: Inspect AI-generated media metadata, watermarks, and model artifacts.
category: stego
triggers: [ai watermark, deep stego, generated image, model]
tools: [exiftool, strings, binwalk]
artifacts: [.png, .jpg, .webp]
requires: [attachment]
auto: true
trusted: true
priority: 79
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-fetching-secrets-stego-4c3a24]
references: [skill:stego-category-overview, skill:challenge-fetching-secrets-stego-4c3a24]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# AI watermark / deep stego

## Steps

### 1. Inspect metadata and payloads

```bash
exiftool "{attachment}" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aiE 'flag|watermark|model|prompt|stable diffusion' | head -80
binwalk "{attachment}" 2>/dev/null | head -40
```

## Expected

A watermark payload, prompt/metadata, or the flag.
