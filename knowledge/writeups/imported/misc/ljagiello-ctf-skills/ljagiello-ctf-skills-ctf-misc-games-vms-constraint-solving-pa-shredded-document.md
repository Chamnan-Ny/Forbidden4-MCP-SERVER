# CTF Misc - Games, VMs & Constraint Solving (Part 3) - Shredded Document Pixel-Edge Reassembly Under Time Pressure (Nuit du Hack CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6244F1413010A1F8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#shredded-document-pixel-edge-reassembly-under-time-pressure-nuit-du-hack-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

100 shredded paper strips must be reassembled under 10-second time limit. Detect orientation via token position, compute edge similarity using pixel darkness bitmasks, greedily place strips by minimizing XOR/Hamming distance between adjacent edges, then OCR.

## Concept

Apply the documented Shredded Document Pixel-Edge Reassembly Under Time Pressure (Nuit du Hack CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Shredded Document Pixel-Edge Reassembly Under Time Pressure (Nuit du Hack CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- 100 shredded paper strips must be reassembled under 10-second time limit. Detect orientation via token position, compute edge similarity using pixel darkness bitmasks, greedily pla
- Shredded Document Pixel-Edge Reassembly Under Time Pressure (Nuit du Hack CTF 2018)

## Tools

python

## Phases

### analysis: Recognize Shredded Document Pixel-Edge Reassembly Under Time Pressure (Nuit du Hack CTF 2018)

100 shredded paper strips must be reassembled under 10-second time limit. Detect orientation via token position, compute edge similarity using pixel darkness bitmasks, greedily place strips by minimizing XOR/Hamming distance between adjacent edges, then OCR.

### exploitation: Shredded Document Pixel-Edge Reassembly Under Time Pressure (Nuit du Hack CTF 2018)

Apply the documented shredded document pixel-edge reassembly under time pressure (nuit du hack ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
from PIL import Image
import pytesseract

class Strip:
    def __init__(self, img):
        self.img = img
        w, h = img.size
        self.trace_first = 0  # left edge bitmask
        self.trace_last = 0   # right edge bitmask
        for y in range(h):
            # Dark pixel (sum < 765) = bit set at position y
            self.trace_first |= (1 if sum(img.getpixel((0, y))) < 765 else 0) << y
            self.trace_last |= (1 if sum(img.getpixel((w-1, y))) < 765 else 0) << y

def edge_distance(strip_a, strip_b):
    """Hamming distance between right edge of A and left edge of B"""
    return bin(strip_a.trace_last ^ strip_b.trace_first).count('1')

# Greedy placement: for each position, pick the strip with minimum edge distance
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#shredded-document-pixel-edge-reassembly-under-time-pressure-nuit-du-hack-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
