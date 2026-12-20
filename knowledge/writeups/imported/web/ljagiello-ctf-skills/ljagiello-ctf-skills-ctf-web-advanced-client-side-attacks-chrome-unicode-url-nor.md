# CTF Web - Advanced Client-Side Attacks - Chrome Unicode URL Normalization Bypass (RCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BA8622CA1BAC5CC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side-advanced.md#chrome-unicode-url-normalization-bypass-rctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Chrome normalizes certain Unicode characters to ASCII equivalents during URL processing (IDNA/punycode normalization). This can bypass length restrictions or character filters imposed by the application on domain names or URL components.

## Concept

Apply the documented Chrome Unicode URL Normalization Bypass (RCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Chrome Unicode URL Normalization Bypass (RCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Chrome normalizes certain Unicode characters to ASCII equivalents during URL processing (IDNA/punycode normalization). This can bypass length restrictions or character filters impo
- Chrome Unicode URL Normalization Bypass (RCTF 2017)

## Tools

python

## Phases

### analysis: Recognize Chrome Unicode URL Normalization Bypass (RCTF 2017)

Chrome normalizes certain Unicode characters to ASCII equivalents during URL processing (IDNA/punycode normalization). This can bypass length restrictions or character filters imposed by the application on domain names or URL components.

### exploitation: Chrome Unicode URL Normalization Bypass (RCTF 2017)

Apply the documented chrome unicode url normalization bypass (rctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Fuzz Unicode chars that Chrome normalizes to specific ASCII
import unicodedata

target_char = 'a'  # Find Unicode chars that normalize to 'a'
results = []
for cp in range(0x100, 0xffff):
    c = chr(cp)
    # NFKC normalization (what browsers use for IDNA)
    normalized = unicodedata.normalize('NFKC', c)
    if normalized == target_char:
        results.append(f"U+{cp:04X} ({c}) -> {target_char}")

for r in results:
    print(r)
```

### analysis: Chrome Unicode URL Normalization Bypass (RCTF 2017) (implementation 2)

Apply the documented chrome unicode url normalization bypass (rctf 2017) technique with challenge-specific parameters and inspect the result.

**Expected:** # Characters that normalize to ASCII equivalents:
U+FF41 (ａ) -> a    # Fullwidth Latin Small Letter A
U+FF42 (ｂ) -> b    # Fullwidth Latin Small Letter B
...
U+FF5A (ｚ) -> z    # Fullwidth Latin Small Letter Z
U+2100 (℀) -> a/c   # Account Of
U+2101 (℁) -> a/s   # Addressed to the Subject
U+FF0F (／) -> /    # Fullwidth Solidus
U+FF1A (：) -> :    # Fullwidth Colon

### analysis: Chrome Unicode URL Normalization Bypass (RCTF 2017) (implementation 3)

Apply the documented chrome unicode url normalization bypass (rctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# Application enforces max 6-character domain
# Unicode domain uses 6 chars but normalizes to 8+ ASCII chars
unicode_domain = "\uff41\uff42\uff43\uff44\uff45\uff46"  # 6 fullwidth chars
# Chrome normalizes to: "abcdef" (6 ASCII chars)
# But some checks see: 6 Unicode code points

# Bypass character filter on domain
# Application blocks 'x' in domain names
# Use fullwidth 'ｘ' (U+FF58) instead
url = "http://e\uff58ample.com/payload"
# Chrome normalizes to http://example.com/payload
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side-advanced.md#chrome-unicode-url-normalization-bypass-rctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
