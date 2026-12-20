---
id: ctf-web-advanced-client-side-attacks-chrome-unicode-url-normalization-bypass-rctf-2017
name: CTF Web - Advanced Client-Side Attacks - Chrome Unicode URL Normalization Bypass (RCTF 2017)
description: Chrome normalizes certain Unicode characters to ASCII equivalents during URL processing (IDNA/punycode normalization). This can bypass length restrictions or character filters imposed by the application on domain names or URL components.
category: web
triggers: [chrome unicode url normalization bypass rctf 2017, general, web_exploitation, ctf, web, advanced, client-side, attacks, chrome, unicode]
tools: [python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: tested
source_playbook: ljagiello-ctf-skills-ctf-web-advanced-client-side-attacks-chrome-unicode-url-nor
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# CTF Web - Advanced Client-Side Attacks - Chrome Unicode URL Normalization Bypass (RCTF 2017)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-web-advanced-client-side-attacks-chrome-unicode-url-normalization-bypass-rctf-2017-c5b05d3.json` (`TECH-9BA8622CA1BAC5CC`)
**Source validation:** `tested`

## When to use

- Chrome Unicode URL Normalization Bypass (RCTF 2017)
- general
- web_exploitation

## Steps

### 1. Recognize Chrome Unicode URL Normalization Bypass (RCTF 2017)

Chrome normalizes certain Unicode characters to ASCII equivalents during URL processing (IDNA/punycode normalization). This can bypass length restrictions or character filters imposed by the application on domain names or URL components.

### 2. Chrome Unicode URL Normalization Bypass (RCTF 2017)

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

### 3. Chrome Unicode URL Normalization Bypass (RCTF 2017) (implementation 2)

Apply the documented chrome unicode url normalization bypass (rctf 2017) technique with challenge-specific parameters and inspect the result.

**Expected:** # Characters that normalize to ASCII equivalents: U+FF41 (ａ) -> a # Fullwidth Latin Small Letter A U+FF42 (ｂ) -> b # Fullwidth Latin Small Letter B ... U+FF5A (ｚ) -> z # Fullwidth Latin Small Letter Z U+2100 (℀) -> a/c # Account Of U+2101 (℁) -> a/s # Addressed to the Subject U+FF0F (／) -> / # Fullwidth Solidus U+FF1A (：) -> : # Fullwidth Colon

### 4. Chrome Unicode URL Normalization Bypass (RCTF 2017) (implementation 3)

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

## Placeholders to review

`NFKC`, `IDNA`, `FF58`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
