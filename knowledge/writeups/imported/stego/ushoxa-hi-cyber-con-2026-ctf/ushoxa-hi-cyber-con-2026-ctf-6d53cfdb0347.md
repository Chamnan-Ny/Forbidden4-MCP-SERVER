# Whispers in the Margin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E31A6E21A1C37281`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: steg/Whispers in the Margin/Whispers in the Margin.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Whispers%20in%20the%20Margin/Whispers%20in%20the%20Margin.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The visible text of the .docx is a harmless chat answer about browser process counts (artifacts/docx_visible_text.txt). After it, the document has a run of paragraphs that look empty but contain only spaces and tabs ("what appears empty might hold the key"). From word/document.xml, every such paragraph ends in 8 whitespace characters. Read them as bits, with space = 0 and tab () = 1. Each paragraph gives one ASCII byte: It reads like a taunt, but it is the key for the next layer.

## Concept

The visible text of the .docx is a harmless chat answer about browser process counts (artifacts/docx_visible_text.txt). After it, the document has a run of paragraphs that look empty but contain only spaces and tabs ("what appears empty might hold the key"). From word/document.xml, every such paragraph ends in 8 whitespace characters. Read them as bits, with space = 0 and tab () = 1. Each paragraph gives one ASCII byte: It reads like a taunt, but it is the key for the next layer.

## Objective

Reproduce the documented solution for Whispers in the Margin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Layer 1: whitespace stego in the Word document
- Layer 2: steghide in the JPEG

## Tools

file, steghide

## Phases

### analysis: Layer 1: whitespace stego in the Word document

The visible text of the .docx is a harmless chat answer about browser process counts (artifacts/docx_visible_text.txt). After it, the document has a run of paragraphs that look empty but contain only spaces and tabs ("what appears empty might hold the key"). From word/document.xml, every such paragraph ends in 8 whitespace characters. Read them as bits, with space = 0 and tab () = 1. Each paragraph gives one ASCII byte: It reads like a taunt, but it is the key for the next layer.

**Expected:** haha! u got me, now what?

### analysis: Layer 2: steghide in the JPEG

chall.jpg doesn't open with an empty steghide passphrase. The decoded taunt works:

```bash
steghide extract -sf chall.jpg -p "haha! u got me, now what?"
→ <REDACTED_FLAG>
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `steg/Whispers in the Margin/Whispers in the Margin.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Whispers%20in%20the%20Margin/Whispers%20in%20the%20Margin.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
