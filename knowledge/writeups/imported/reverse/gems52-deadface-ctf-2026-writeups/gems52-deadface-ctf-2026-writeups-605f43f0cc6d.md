# DOOM (Bonus)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-25B6A60E875BB7BA`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/reverse-engineering/doom.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/reverse-engineering/doom.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** 

## Description

A light-hearted bonus challenge: download a custom level ("WAD" file) for the open-source Doom engine (GZDoom + the free freedoom2.wad asset pack), load it, play through it, and the flag is supposedly "obvious" once the end is reached.

## Concept

Reproduce the documented solution for DOOM (Bonus) and recover the flag.

## Objective

Reproduce the documented solution for DOOM (Bonus) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Step 2: Extract the level geometry with Python
- Step 3: Draw the floor plan as an image
- Step 4: Read it off
- Flag

## Tools

python, file

## Phases

### exfiltration: Step 2: Extract the level geometry with Python

The WAD's lump directory was parsed, then the VERTEXES and LINEDEFS lumps were read directly as binary structures (struct.unpack in Python):

```python
import struct

data = open('MAP01.wad', 'rb').read()
numlumps, infotableofs = struct.unpack('<ii', data[4:12])

def get_lump(name):
    for i in range(numlumps):
        off = infotableofs + i * 16
        filepos, size, nm = struct.unpack('<ii8s', data[off:off + 16])
        if nm.rstrip(b'\x00').decode() == name:
            return data[filepos:filepos + size]

vertexes = get_lump('VERTEXES')
verts = [struct.unpack('<hh', vertexes[i*4:i*4+4])
         for i in range(len(vertexes) // 4)]

linedefs = get_lump('LINEDEFS')
lines = [struct.unpack('<HH', linedefs[i*14:i*14+4])
         for i in range(len(linedefs) // 14)]
```

### analysis: Step 3: Draw the floor plan as an image

With a list of 2D points and which pairs of points are connected by a wall, drawing a top-down map is simple: open an image, and for every linedef, draw a straight line between its two vertices (flipping the Y axis, since image coordinates grow downward while Doom's grow upward): The resulting image revealed the level was never meant to be "played through" at all; its walls were laid out to literally spell out text when viewed from directly above, like a giant architectural sign only visible on

```python
from PIL import Image, ImageDraw

im = Image.new('RGB', (2000, 2000), 'black')
draw = ImageDraw.Draw(im)
for v1, v2 in lines:
    x1, y1 = verts[v1]
    x2, y2 = verts[v2]
    draw.line([x1, -y1, x2, -y2], fill='white')  # (simplified)
im.save('automap.png')
```

### analysis: Step 4: Read it off

Zooming into the rendered floor plan, the walls clearly spell: Converted to the lowercase deadface{...} format requested by the submission box:

Documented artifact:

### flag_recovery: Flag

← Back to index

Documented artifact:

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/reverse-engineering/doom.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/reverse-engineering/doom.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
