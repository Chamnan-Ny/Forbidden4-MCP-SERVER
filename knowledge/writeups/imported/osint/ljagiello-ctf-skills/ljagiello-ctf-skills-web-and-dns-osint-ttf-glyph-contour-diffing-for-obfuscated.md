# Web and DNS OSINT - TTF Glyph Contour Diffing for Obfuscated CAPTCHA (Square CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F7A6DBE3D7411D82`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#ttf-glyph-contour-diffing-for-obfuscated-captcha-square-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A CAPTCHA serves obfuscated characters by remapping glyph IDs to random cmap entries, so the browser still displays "5" but the underlying Unicode codepoint is U+E042. Extract the TTF, dump each glyph's contours with ttx, build a reference library of known digit/letter contours, and diff incoming glyphs against the library to recover the true character.

## Concept

Apply the documented TTF Glyph Contour Diffing for Obfuscated CAPTCHA (Square CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented TTF Glyph Contour Diffing for Obfuscated CAPTCHA (Square CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A CAPTCHA serves obfuscated characters by remapping glyph IDs to random cmap entries, so the browser still displays "5" but the underlying Unicode codepoint is U+E042. Extract the
- TTF Glyph Contour Diffing for Obfuscated CAPTCHA (Square CTF 2018)

## Phases

### analysis: Recognize TTF Glyph Contour Diffing for Obfuscated CAPTCHA (Square CTF 2018)

A CAPTCHA serves obfuscated characters by remapping glyph IDs to random cmap entries, so the browser still displays "5" but the underlying Unicode codepoint is U+E042. Extract the TTF, dump each glyph's contours with ttx, build a reference library of known digit/letter contours, and diff incoming glyphs against the library to recover the true character.

### exploitation: TTF Glyph Contour Diffing for Obfuscated CAPTCHA (Square CTF 2018)

Apply the documented ttf glyph contour diffing for obfuscated captcha (square ctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
ttx -t glyf -g -d glyph_out font.ttf
# glyph_out/font.glyf/.ttx holds contour XML
diff glyph_out/font.glyf/zero.ttx reference/zero.ttx
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#ttf-glyph-contour-diffing-for-obfuscated-captcha-square-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
