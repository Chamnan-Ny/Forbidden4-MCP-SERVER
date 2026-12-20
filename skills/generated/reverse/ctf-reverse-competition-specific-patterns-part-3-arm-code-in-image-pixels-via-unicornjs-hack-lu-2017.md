---
id: ctf-reverse-competition-specific-patterns-part-3-arm-code-in-image-pixels-via-unicornjs-hack-lu-2017
name: CTF Reverse - Competition-Specific Patterns (Part 3) - ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)
description: JavaScript challenge embeds ARM bytecode in image pixel data. The image is base64-encoded in the HTML/JS source. Pixel RGBA values encode ARM instructions. A bundled UnicornJS library (ARM CPU emulator in JavaScript) extracts and executes the bytecode.
category: reverse
triggers: [arm code in image pixels via unicornjs hack.lu 2017, decompilation, reverse_engineering, ctf, reverse, competition-specific, patterns, part, arm, code]
tools: [python, file]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-ctf-reverse-competition-specific-pattern-arm-code-in-image
source_type: technique
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CTF Reverse - Competition-Specific Patterns (Part 3) - ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-ctf-reverse-competition-specific-pattern-arm-code-in-image.json` (`TECH-7683FC3EEDCB11C6`)
**Source validation:** `imported`

## When to use

- ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)
- decompilation
- reverse_engineering

## Steps

### 1. Recognize ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)

JavaScript challenge embeds ARM bytecode in image pixel data. The image is base64-encoded in the HTML/JS source. Pixel RGBA values encode ARM instructions. A bundled UnicornJS library (ARM CPU emulator in JavaScript) extracts and executes the bytecode.

### 2. ARM Code in Image Pixels via UnicornJS (Hack.lu 2017)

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

## Placeholders to review

`PIL`, `RGBA`, `ARM`, `ARM32`, `CS_ARCH_ARM`, `CS_MODE_THUMB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
