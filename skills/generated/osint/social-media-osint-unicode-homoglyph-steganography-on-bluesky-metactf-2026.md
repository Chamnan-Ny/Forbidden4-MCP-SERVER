---
id: social-media-osint-unicode-homoglyph-steganography-on-bluesky-metactf-2026
name: Social Media OSINT - Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)
description: (Skybound Secrets): Flag hidden in a Bluesky post using Unicode homoglyph steganography — visually identical characters from different Unicode blocks encode binary data.
category: osint
triggers: [unicode homoglyph steganography on bluesky metactf 2026, social_media_osint, osint, social, media, unicode, homoglyph, steganography, bluesky, metactf]
tools: [curl, python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: tested
source_playbook: ljagiello-ctf-skills-social-media-osint-unicode-homoglyph-steganography-on-blues
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Social Media OSINT - Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-social-media-osint-unicode-homoglyph-steganography-on-bluesky-metactf-fe782d7.json` (`TECH-2177AF0832FB2DDB`)
**Source validation:** `tested`

## When to use

- Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)
- social_media_osint
- osint

## Steps

### 1. Recognize Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)

(Skybound Secrets): Flag hidden in a Bluesky post using Unicode homoglyph steganography — visually identical characters from different Unicode blocks encode binary data.

### 2. Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)

Apply the documented unicode homoglyph steganography on bluesky (metactf 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Search for posts about the CTF
curl -s "https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=metactf+flash+ctf&sort=latest" | jq '.posts[].record.text'

# Search for specific accounts
curl -s "https://public.api.bsky.app/xrpc/app.bsky.actor.searchActors?q=metactf" | jq '.actors[].handle'

# Get profile
curl -s "https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor=metactf.bsky.social" | jq

# Get author feed (all posts)
curl -s "https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=metactf.bsky.social&limit=50" | jq '.feed[].post.record.text'

# Get post thread (including replies)
curl -s "https://public.api.bsky.app/xrpc/app.bsky.feed.getPostThread?uri=at://did:plc:.../app.bsky.feed.post/..." | jq
```

### 3. Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026) (implementation 2)

Apply the documented unicode homoglyph steganography on bluesky (metactf 2026) technique with challenge-specific parameters and inspect the result.

```python
def decode_homoglyph_stego(text):
    bits = []
    for ch in text:
        if ch in ('\u2019',):  # Platform auto-inserted right single quote
            continue  # Skip, not intentional homoglyph
        if ord(ch) < 128:
            bits.append(0)  # Standard ASCII
        else:
            bits.append(1)  # Unicode homoglyph = 1 bit

    # Group into bytes (MSB first)
    flag = ''
    for i in range(0, len(bits) - 7, 8):
        byte_val = 0
        for j in range(8):
            byte_val = (byte_val << 1) | bits[i + j]
        flag += chr(byte_val)
    return flag
```

## Placeholders to review

`MSB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
