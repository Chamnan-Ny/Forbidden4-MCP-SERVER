# CTF Reverse - Competition-Specific Patterns (Part 3) - ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7683FC3EEDCB11C6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#arm-code-in-image-pixels-via-unicornjs-hacklu-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

JavaScript challenge embeds ARM bytecode in image pixel data. The image is base64-encoded in the HTML/JS source. Pixel RGBA values encode ARM instructions. A bundled UnicornJS library (ARM CPU emulator in JavaScript) extracts and executes the bytecode.

## Concept

Apply the documented ARM Code in Image Pixels via UnicornJS (Hack.lu 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented ARM Code in Image Pixels via UnicornJS (Hack.lu 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- JavaScript challenge embeds ARM bytecode in image pixel data. The image is base64-encoded in the HTML/JS source. Pixel RGBA values encode ARM instructions. A bundled UnicornJS libr
- ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)

## Tools

python, file

## Phases

### analysis: Recognize ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)

JavaScript challenge embeds ARM bytecode in image pixel data. The image is base64-encoded in the HTML/JS source. Pixel RGBA values encode ARM instructions. A bundled UnicornJS library (ARM CPU emulator in JavaScript) extracts and executes the bytecode.

### exploitation: ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)

Apply the documented arm code in image pixels via unicornjs (hack.lu 2017) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import capstone

img = Image.open('decoded.png').convert('RGBA')
pixels = list(img.getdata())

# Extract ARM bytecode from pixel data (4 bytes per pixel: R, G, B, A)
arm_code = bytes([channel for pixel in pixels for channel in pixel])

# Disassemble as ARM Thumb or ARM32
md = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB)
for insn in md.disasm(arm_code, 0x0):
    print(f": {insn.mnemonic} {insn.op_str}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#arm-code-in-image-pixels-via-unicornjs-hacklu-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
