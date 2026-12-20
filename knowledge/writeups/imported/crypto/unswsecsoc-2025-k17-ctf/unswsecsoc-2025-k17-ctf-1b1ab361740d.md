# jumping

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-800FCC3B04AF460B`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: beginner/jumping/writeup.md
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/beginner/jumping/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

Running the binary, we're presented with an error: This indicates two things: 1. We're supposed to have a PNG file in the same directory called "man_second.png". 2. From the first two printed messages, we see this was made with pygame. We can place whatever image we want in the current directory and call it man_second.png (and resize to the appropriate dimensions so the game doesn't look wack :P), and when rerunning the executable we have a platformer game where it seems we have to reach a green platform! There seems to be a particular difficult jump from the fourth highest to the third highest platform. At this point we could try use some debugger to figure out how our position is set and manually set it, or potentially do this legitimately by making use of the weird acceleration physics in this game (I'm genuinely not sure if this is possible haha), but one way is just to decompile the

## Concept

Running the binary, we're presented with an error: This indicates two things: 1. We're supposed to have a PNG file in the same directory called "man_second.png". 2. From the first two printed messages, we see this was made with pygame. We can place whatever image we want in the current directory and call it man_second.png (and resize to the appropriate dimensions so the game doesn't look wack :P), and when rerunning the executable we have a platformer game where it seems we have to reach a green platform! There seems to be a particular difficult jump from the fourth highest to the third highest platform. At this point we could try use some debugger to figure out how our position is set and manually set it, or potentially do this legitimately by making use of the weird acceleration physics in this game (I'm genuinely not sure if this is possible haha), but one way is just to decompile the

## Objective

Reproduce the documented solution for jumping and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
1276    LOAD_CONST                      40: (69, 83, 248, 247, 201, 230, 244, 121, 219, 149, 77, 175, 159, 11, 129, 102, 49, 30, 62, 228, 158, 79, 255, 208, 124, 102, 127, 119, 154, 15, 145, 121, 140, 229, 51, 221, 77, 72, 73, 28, 30, 78, 225, 229, 172, 57, 45, 65, 252, 48)
        1278    LIST_EXTEND                     1
        1280    LOAD_CONST                      41: b'\x0eb\xcf\x8c\xf8\xb9\xc0:\xec\xe0y\xe3\xd3r\xde"\x01P\t\xbb\xd5!\xcf\xa7#W9(\xadg\xa5N\xd3\xafF\x90=\x17x)A>\xd1\xd0\x99\x08o-\xb9M'
        1282    CALL_FUNCTION                   2
        1284    GET_ITER                        
        1286    CALL_FUNCTION                   1
        1288    CALL_FUNCTION                   1
        1290    LOAD_METHOD                     71: decode
        1292    CALL_METHOD                     0
        1294    STORE_NAME                      72: somemoretext
        1296    LOAD_NAME                       32: display_message
        1298    LOAD_CONST                      42: 'You win!'
        1302    POP_TOP                         
        1304    LOAD_NAME                       32: display_message
        1306    LOAD_NAME                       72: somemoretext

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
byte_list = (69, 83, 248, 247, 201, 230, 244, 121, 219, 149, 77, 175, 159, 11, 129, 102, 49, 30, 62, 228, 158, 79, 255, 208, 124, 102, 127, 119, 154, 15, 145, 121, 140, 229, 51, 221, 77, 72, 73, 28, 30, 78, 225, 229, 172, 57, 45, 65, 252, 48)
>>> byte_string = b'\x0eb\xcf\x8c\xf8\xb9\xc0:\xec\xe0y\xe3\xd3r\xde"\x01P\t\xbb\xd5!\xcf\xa7#W9(\xadg\xa5N\xd3\xafF\x90=\x17x)A>\xd1\xd0\x99\x08o-\xb9M'
somemoretext_list = []
for c1, c2 in zip(byte_list, byte_string):
    somemoretext_list.append(c1 ^ c2)

    
print("".join(map(chr, somemoretext_list)))
```

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `beginner/jumping/writeup.md`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/beginner/jumping/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
