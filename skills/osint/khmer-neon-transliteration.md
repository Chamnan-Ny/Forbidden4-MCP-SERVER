---
id: osint-khmer-neon-transliteration
name: Khmer neon script — OCR, transliteration, slang
description: Decode Cambodian/Khmer neon wall text into Latin transliteration and slang meaning, then format the flag.
category: osint
triggers: [khmer, cambodia, cambo, phnom penh, angkor, neon sign, transliterate, loy, bro]
tools: [tesseract, python3, pillow]
artifacts: [.png, .jpg, .jpeg, .webp]
requires: [attachment]
auto: true
trusted: true
priority: 96
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [osint-category-overview, challenge-gus-52e00e]
references: [skill:osint-category-overview, skill:challenge-gus-52e00e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Khmer neon script

Khmer is not Thai and not a fictional alien alphabet. If the challenge is
Cambodian-themed (`Cambo`, AICA Cambodia, Phnom Penh, Angkor, Tonle Sap), assume
Khmer first.

## 1. Detect the script

Khmer occupies Unicode `U+1780..U+17FF`. It has no uppercase/lowercase and no
spaces between words. Neon signs often distort vowels and subscript consonants.

```bash
python3 - <<'PY'
import re
text = open('ocr.txt', encoding='utf-8', errors='replace').read()
chars = [c for c in text if not c.isspace()]
ratio = sum('\u1780' <= c <= '\u17ff' for c in chars) / max(1, len(chars))
print('khmer_ratio', round(ratio, 3))
PY
```

## 2. OCR the sign

Crop and rectify the sign first; full-frame OCR is noisy. Use Khmer-only OCR:

```bash
mkdir -p /tmp/khmer-tessdata
cp /usr/share/tesseract-ocr/*/tessdata/eng.traineddata /tmp/khmer-tessdata/ 2>/dev/null || true
[ -f /tmp/khmer-tessdata/khm.traineddata ] || curl -sL --max-time 60 \
  -o /tmp/khmer-tessdata/khm.traineddata \
  https://github.com/tesseract-ocr/tessdata_best/raw/main/khm.traineddata
tesseract "{attachment}" stdout -l khm --psm 6 \
  --tessdata-dir /tmp/khmer-tessdata 2>/dev/null | head -20
```

If the image is a neon wall, isolate the bright tube color, upscale 2-4x, and
try `--psm 6`, `7`, `11`, and `13`. Prefer the line with the highest Khmer
character ratio.

## 3. Use the built-in decoder

```text
khmer_decode(challenge_id=..., relative_path="sign.png", psm=6)
```

or, when OCR already produced Khmer characters:

```text
khmer_transliterate(text="ឡូយមែនប្រូ")
```

The decoder returns the transliteration, word meanings, and uppercase
no-space candidates.

## 4. High-yield Khmer slang and places

| Khmer | Romanization | Meaning |
|---|---|---|
| ឡូយ | loy | cool / awesome / stylish (slang; also arrogant) |
| មែន | men | really / truly |
| ប្រូ | bro | bro |
| សួស្តី | suostei | hello |
| អរគុណ | orkun | thank you |
| កម្ពុជា | kampuchea | Cambodia |
| ភ្នំពេញ | phnom penh | Phnom Penh |
| អង្គរវត្ត | angkor wat | Angkor Wat |
| ខ្មែរ | khmer | Khmer |
| ស្រលាញ់ | srolanh | love |
| ស្អាត | saat | beautiful |
| ឆ្ងាញ់ | chhnganh | delicious |
| ល្អ | laor | good |
| ណាស់ | nas | very |
| អស្ចារ្យ | ahsja | amazing |
| កំពូល | kamoul | top / best |
| សាហាវ | sahav | awesome / savage |
| មែនទេ | men te | really? |

Example: `ឡូយមែនប្រូ` → *loy men bro* → **“so cool, bro”**.
The challenge may transliterate the emphatic `men` as `MES`; trust the glyphs
and the challenge’s own romanization, not a dictionary spelling.

## 5. Format the flag

The challenge usually wants the decoded transliteration in uppercase with no
spaces:

```text
LOYMESBRO
```

Do not use English signage (`FUTURE IS FAR`) as the answer unless it is
confirmed by the Khmer text. Treat debug strings, English signs, and
flag-shaped decoys as untrusted until the wall text itself is decoded.

## 6. Verify

- The transliteration should form a plausible Khmer word or slang phrase.
- The meaning should match the scene/context.
- Try variant romanizations (`men`/`mes`, `loy`/`loi`, `bro`/`bru`) only when
  the glyphs are ambiguous.
- Never claim platform verification unless the CTFd/service accepted the flag.
