---
id: jpeg-steghide-payload-with-wordlist-recovered-passphrase
name: JPEG steghide payload with wordlist-recovered passphrase
description: A JPEG carries a steghide-embedded file whose passphrase is not in metadata but is a themed word or in a wordlist. Recover it with a small themed candidate list or stegseek, then extract and verify the payload.
category: stego
triggers: [jpeg with no exif xmp com metadata and no appended data afte, steghide info reports capacity but rejects an empty passphra, challenge theme supplies an obvious candidate password chara, steghide, steghide extraction, steghide passphrase, steghide brute force, jpeg, payload, wordlist-recovered]
tools: [steghide, stegseek, exiftool, binwalk, xxd]
artifacts: [.jpg, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: jpeg-steghide-stegseek-passphrase-recovery
version: 1.0.0
level: technique
depends_on: [stego-category-overview]
references: [skill:stego-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# JPEG steghide payload with wordlist-recovered passphrase

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `jpeg-steghide-stegseek-passphrase-recovery.json` (`TECH-79CA1C2DF3ABB2D1`)
**Source validation:** `tested`

## When to use

- JPEG with no EXIF/XMP/COM metadata and no appended data after FFD9, yet hints say a picture carries more than pixels
- steghide info reports capacity but rejects an empty passphrase
- Challenge theme supplies an obvious candidate password (character, object, franchise word)
- steghide
- steghide extraction
- steghide passphrase
- steghide brute force

## Steps

### 1. Confirm the carrier and rule out trailer/metadata hiding

Hash the file, parse JPEG markers, check for data after FFD9 and for EXIF/XMP/COM segments. This prevents chasing appended-data theories when the payload is steghide.

```bash
sha256sum challenge.jpg; exiftool challenge.jpg; binwalk challenge.jpg; python3 -c "d=open('challenge.jpg','rb').read(); print(len(d), d.rfind(b'\xff\xd9'), len(d)-2)"
```

**Expected:** Single EOI at end of file, no suspicious segments; steghide remains the likely carrier.

### 2. Probe steghide with the empty passphrase and themed candidates

steghide info reveals whether a payload exists when the passphrase is empty; then try a tiny themed candidate list (challenge subject, character, filename stem).

```bash
steghide info challenge.jpg -p ""; printf 'theme1\ntheme2\nchallenge\n' > wl.txt; stegseek --crack challenge.jpg wl.txt
```

**Expected:** Either the payload is listed directly, or stegseek reports a found passphrase and the original embedded filename.

### 3. Extract with the recovered passphrase and verify bytes twice

Extract to a controlled output path and repeat with -xf to prove reproducibility. Dump with xxd so byte content, not terminal rendering, is the evidence.

```bash
steghide extract -sf challenge.jpg -p '<passphrase>' -f -xf out.txt; steghide info challenge.jpg -p '<passphrase>'; xxd out.txt
```

**Expected:** steghide reports the embedded filename and size; extracted bytes contain the flag in the stated format.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
