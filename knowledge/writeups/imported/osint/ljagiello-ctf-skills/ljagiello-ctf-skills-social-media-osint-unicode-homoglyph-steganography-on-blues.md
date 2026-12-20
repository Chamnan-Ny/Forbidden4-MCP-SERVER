# Social Media OSINT - Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2177AF0832FB2DDB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/social-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/social-media.md#unicode-homoglyph-steganography-on-bluesky-metactf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `social_media_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Skybound Secrets): Flag hidden in a Bluesky post using Unicode homoglyph steganography — visually identical characters from different Unicode blocks encode binary data.

## Concept

Apply the documented Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Skybound Secrets): Flag hidden in a Bluesky post using Unicode homoglyph steganography — visually identical characters from different Unicode blocks encode binary data.
- Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)

## Tools

curl, python

## Phases

### analysis: Recognize Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)

(Skybound Secrets): Flag hidden in a Bluesky post using Unicode homoglyph steganography — visually identical characters from different Unicode blocks encode binary data.

### exploitation: Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026)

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

### analysis: Unicode Homoglyph Steganography on BlueSky (MetaCTF 2026) (implementation 2)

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

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/social-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/social-media.md#unicode-homoglyph-steganography-on-bluesky-metactf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
