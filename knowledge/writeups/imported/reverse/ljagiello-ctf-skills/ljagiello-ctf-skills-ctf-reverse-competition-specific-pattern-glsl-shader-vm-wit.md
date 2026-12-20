# CTF Reverse - Competition-Specific Patterns (Part 3) - GLSL Shader VM with Self-Modifying Code (ApoorvCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0FD158F5980608FC`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#glsl-shader-vm-with-self-modifying-code-apoorvctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Draw Me): A WebGL2 fragment shader implements a Turing-complete VM on a 256x256 RGBA texture. The texture is both program memory and display output.

## Concept

Apply the documented GLSL Shader VM with Self-Modifying Code (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented GLSL Shader VM with Self-Modifying Code (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Draw Me): A WebGL2 fragment shader implements a Turing-complete VM on a 256x256 RGBA texture. The texture is both program memory and display output.
- GLSL Shader VM with Self-Modifying Code (ApoorvCTF 2026)

## Tools

python, file, numpy

## Phases

### analysis: Recognize GLSL Shader VM with Self-Modifying Code (ApoorvCTF 2026)

(Draw Me): A WebGL2 fragment shader implements a Turing-complete VM on a 256x256 RGBA texture. The texture is both program memory and display output.

### exploitation: GLSL Shader VM with Self-Modifying Code (ApoorvCTF 2026)

Apply the documented glsl shader vm with self-modifying code (apoorvctf 2026) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import numpy as np

img = Image.open('program.png').convert('RGBA')
state = np.array(img, dtype=np.int32).copy()
regs = [0] * 33

# Phase 1: Trace decryption — apply all STORE patches sequentially
x, y = start_x, start_y
while True:
    r, g, b, a = state[y][x]
    opcode = int(r)
    if opcode == 1: regs[g] = b & 255           # SET
    elif opcode == 4: regs[g] = regs[b] ^ regs[a]  # XOR
    elif opcode == 8:                              # STORE — patches program memory
        tx, ty = regs[g], regs[b]
        state[ty][tx] = [regs[a], regs[a+1], regs[a+2], regs[a+3]]
    elif opcode == 5: break                        # JMP to drawing phase
    x += 1
    if x > 255: x, y = 0, y + 1

# Phase 2: Execute drawing code — all VRAM writes preserved
vram = np.zeros((128, 256), dtype=np.uint8)
# ... trace with opcode 7 writing to vram[ty][tx] = color
Image.fromarray(vram, mode='L').save('output.png')
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#glsl-shader-vm-with-self-modifying-code-apoorvctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
