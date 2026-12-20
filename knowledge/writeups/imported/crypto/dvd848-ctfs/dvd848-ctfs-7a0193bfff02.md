# Exclusive Bomb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCE53FFBD810D282`
> Repository: Dvd848/CTFs
> Original path: 2021_Matrix/Exclusive_Bomb.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Matrix/Exclusive_Bomb.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2021 Matrix
**Difficulty:** 

## Description

Agent! Your special skills are required once more. A bomb threatens the agency's main facility and stakes are high. We need you to determine which of the wires to cut, either the red or the green. But never both! Try and defuse the bomb in (LINK) using your new knowledge ! A zip file was attached.

## Concept

Agent! Your special skills are required once more. A bomb threatens the agency's main facility and stakes are high. We need you to determine which of the wires to cut, either the red or the green. But never both! Try and defuse the bomb in (LINK) using your new knowledge ! A zip file was attached.

## Objective

Reproduce the documented solution for Exclusive Bomb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, radare2

## Phases

### exploitation: Solution

This is the last challenge of the CTF and it was unlocked only after all the other challenges were solved. The zip file contained the following files: All files were 1280x556 and they all were composed of what looked like random pixels, e.g.: However, when comparing any two random images (except for final.png), we noticed that only a small rectangle in the center of the image was actually different (the different pixels are marked in red in the bottom view): Now, the challenge title and descript

```bash
root@kali:/media/sf_CTFs/matrix/Exclusive_Bomb# ls Exclusive_Bomb
0.png   13.png  17.png  20.png  24.png  28.png  31.png  35.png  39.png  42.png  6.png  final.png
10.png  14.png  18.png  21.png  25.png  29.png  32.png  36.png  3.png   43.png  7.png
11.png  15.png  19.png  22.png  26.png  2.png   33.png  37.png  40.png  4.png   8.png
12.png  16.png  1.png   23.png  27.png  30.png  34.png  38.png  41.png  5.png   9.png
```

**Expected:** 0.png ^ 2.png ^ 3.png ^ ... ^ 43.png ^ final.png
...
0.png ^ 1.png ^ 3.png ^ ... ^ 43.png ^ final.png
...
0.png ^ 1.png ^ 2.png ^ ... ^ 43.png ^ final.png

### exploitation: Solution (command 2)

This is the last challenge of the CTF and it was unlocked only after all the other challenges were solved. The zip file contained the following files: All files were 1280x556 and they all were composed of what looked like random pixels, e.g.: However, when comparing any two random images (except for final.png), we noticed that only a small rectangle in the center of the image was actually different (the different pixels are marked in red in the bottom view): Now, the challenge title and descript

```python
from PIL import Image
from PIL import ImageChops
import os

if not os.path.isdir("Eq"):
   os.mkdir("Eq")

file_names = [f"{x}.png" for x in range(44)] + ["final.png"]
cropped_images = []
for file_name in file_names:
   img = Image.open(f'Exclusive_Bomb/{file_name}')
   imc = img.crop((623, 254, 623+40, 254+57)) 
   cropped_images.append(imc)

for base_img_index, img in enumerate(cropped_images[:-1]):
   in_pixels = list(img.getdata())
   out_pixels = [(0, 0, 0) for i in range(len(in_pixels))]
   for img_index, img in enumerate(cropped_images[:-1]):
      if base_img_index != img_index:
         in_pixels2 = list(img.getdata())

         for i in range(len(in_pixels)):
            r , g , b  = in_pixels[i]
            r2, g2, b2 = in_pixels2[i]
            if r == r2 and g == g2 and b == b2:
               out_pixels[i] = (255, 255, 255)

   out_img = Image.new(cropped_images[0].mode, cropped_images[0].size)
   out_img.putdata(out_pixels)
   out_img.save(f"Eq/{base_img_index}.png", "PNG")
```

**Expected:** 0.png ^ 2.png ^ 3.png ^ ... ^ 43.png ^ final.png
...
0.png ^ 1.png ^ 3.png ^ ... ^ 43.png ^ final.png
...
0.png ^ 1.png ^ 2.png ^ ... ^ 43.png ^ final.png

### exploitation: Solution (command 3)

This is the last challenge of the CTF and it was unlocked only after all the other challenges were solved. The zip file contained the following files: All files were 1280x556 and they all were composed of what looked like random pixels, e.g.: However, when comparing any two random images (except for final.png), we noticed that only a small rectangle in the center of the image was actually different (the different pixels are marked in red in the bottom view): Now, the challenge title and descript

```python
from PIL import Image
import numpy as np
import os

OUT_PATH = "out"
NUM_IMAGES = 44

if not os.path.isdir(OUT_PATH):
   os.mkdir(OUT_PATH)

file_names = [f"{x}.png" for x in range(NUM_IMAGES)] + ["final.png"]
img_data = [np.asarray(Image.open(f'Exclusive_Bomb/{name}')) for name in file_names]

all_data_xored = img_data[0].copy()
for data in img_data[1:]:
    all_data_xored ^= data

for i in range(NUM_IMAGES):
    new_image = Image.fromarray(all_data_xored ^ img_data[i])
    new_image.save(os.path.join(OUT_PATH, f"{i}.png"), "PNG")
```

**Expected:** 0.png ^ 2.png ^ 3.png ^ ... ^ 43.png ^ final.png
...
0.png ^ 1.png ^ 3.png ^ ... ^ 43.png ^ final.png
...
0.png ^ 1.png ^ 2.png ^ ... ^ 43.png ^ final.png

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Matrix/Exclusive_Bomb.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Matrix/Exclusive_Bomb.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
