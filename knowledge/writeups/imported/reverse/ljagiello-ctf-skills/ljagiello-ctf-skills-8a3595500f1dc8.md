# CTF Reverse - Runtime Patching and Oracle Techniques - Quadtree Recursive Image Format Parser (Google CTF Quals 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91F424D3086CC005`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-runtime.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-runtime.md#multi-stage-shellcode-loaders
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Challenge ships a proprietary image format. Reverse engineering shows it is a quadtree: the canvas is split into the largest enclosing power-of-two square, that square is recursively split into four quadrants, and a 1-byte command tells which of the four to subdivide further. Quadrants marked as "leaf" are followed by three bytes of RGB color; the rest recurse.

## Concept

Challenge ships a proprietary image format. Reverse engineering shows it is a quadtree: the canvas is split into the largest enclosing power-of-two square, that square is recursively split into four quadrants, and a 1-byte command tells which of the four to subdivide further. Quadrants marked as "leaf" are followed by three bytes of RGB color; the rest recurse.

## Objective

Apply the documented Multi-Thread Anti-Debug with Decoy + Signal Handler Mixed Boolean-Arithmetic (ApoorvCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (I Heard You Liked Loaders): Nested shellcode with XOR decode loops and anti-debug.
- Multi-Stage Shellcode Loaders
- (Clock Out): Validation time varies per correct character (longer sleep on match).
- Timing Side-Channel Attack
- (A Golden Experience Requiem): Multi-threaded binary with layered anti-analysis: Thread 1 performs decoy operations (fake AES + deliberate crash via ud2), Thread 2 does the real fl
- Multi-Thread Anti-Debug with Decoy + Signal Handler Mixed Boolean-Arithmetic (ApoorvCTF 2026)
- Instead of reversing complex transformation logic, patch a byte to 0xCC (INT3) after the transform, enable core dumps, brute-force each character by running the binary and extracti
- INT3 Patch + Coredump Brute-Force Oracle (Pwn2Win 2016)
- Binary uses Unix signals for flow control: main() sends SIGINT to itself 1024 times, each handler checks one password character, then calls signal() to install the next handler. By
- Signal Handler Chain + LD PRELOAD Oracle (Nuit du Hack 2016)
- Challenge ships a proprietary image format. Reverse engineering shows it is a quadtree: the canvas is split into the largest enclosing power-of-two square, that square is recursive
- Quadtree Recursive Image Format Parser (Google CTF Quals 2018)

## Tools

python, pwntools, strings

## Phases

### analysis: Recognize Quadtree Recursive Image Format Parser (Google CTF Quals 2018)

Challenge ships a proprietary image format. Reverse engineering shows it is a quadtree: the canvas is split into the largest enclosing power-of-two square, that square is recursively split into four quadrants, and a 1-byte command tells which of the four to subdivide further. Quadrants marked as "leaf" are followed by three bytes of RGB color; the rest recurse.

### exploitation: Quadtree Recursive Image Format Parser (Google CTF Quals 2018)

Apply the documented quadtree recursive image format parser (google ctf quals 2018) technique with challenge-specific parameters and inspect the result.

```python
# Command byte: bits 3..0 = {top-left, top-right, bottom-left, bottom-right}
# Bit set ⇒ subdivide; bit clear ⇒ leaf (next 3 bytes = RGB)

def parse(stream, x, y, size):
    cmd = stream.read(1)[0]
    half = size // 2
    children = [
        (x,        y       ),
        (x + half, y       ),
        (x,        y + half),
        (x + half, y + half),
    ]
    for i, (cx, cy) in enumerate(children):
        if cmd & (1 << (3 - i)):
            parse(stream, cx, cy, half)
        else:
            rgb = stream.read(3)
            fill_rect(cx, cy, half, half, rgb)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-runtime.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-runtime.md#multi-stage-shellcode-loaders
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-runtime.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-runtime.md#timing-side-channel-attack
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-runtime.md#multi-thread-anti-debug-with-decoy-signal-handler-mixed-boolean-arithmetic-apoorvctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-runtime.md#int3-patch-coredump-brute-force-oracle-pwn2win-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-runtime.md#signal-handler-chain-ld-preload-oracle-nuit-du-hack-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns-runtime.md#quadtree-recursive-image-format-parser-google-ctf-quals-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
