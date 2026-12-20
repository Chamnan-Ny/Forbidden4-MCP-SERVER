# Pixel Poney

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C82FB93A011D8C32`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Prog/pixel_poney/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Prog/pixel_poney/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

I'm not in a mood of writing riddles as an explanation for this challenge, so I'm gonna be straight with you. Those numbers in the input file represent pixels, and the image you seek has a width of 3500 pixels. See ya Format : <REDACTED_FLAG> Author : Log_s

## Concept

I'm not in a mood of writing riddles as an explanation for this challenge, so I'm gonna be straight with you. Those numbers in the input file represent pixels, and the image you seek has a width of 3500 pixels. See ya Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for Pixel Poney and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, file

## Phases

### analysis: Write up

Ok, so we know we have to reconstruct an image, and that its size is 3500x????. Let's determine the size, by loading all the pixel values in an array, and calculate the missing height. Now let's create a blank image of the right size. We'll also load the corresponding array, that contains the pixel values, in image_map. Finally let's loop through our pixels, and paste them on the image. We can either show the image with image.show() or save it using image.save("out.png"). But wait ?? What is thi

```python
# Read pixels from input file
pixels = open("input.txt", "r").read().split("-")

# Determine height based on the known width
width = 3500
height = int(len(pixels)/width)
```

**Expected:** show the image with image.

### analysis: Write up (command 2)

Ok, so we know we have to reconstruct an image, and that its size is 3500x????. Let's determine the size, by loading all the pixel values in an array, and calculate the missing height. Now let's create a blank image of the right size. We'll also load the corresponding array, that contains the pixel values, in image_map. Finally let's loop through our pixels, and paste them on the image. We can either show the image with image.show() or save it using image.save("out.png"). But wait ?? What is thi

```python
image = Image.new('RGB', (width, height))
image_map = image.load()
```

**Expected:** show the image with image.

### analysis: Write up (command 3)

Ok, so we know we have to reconstruct an image, and that its size is 3500x????. Let's determine the size, by loading all the pixel values in an array, and calculate the missing height. Now let's create a blank image of the right size. We'll also load the corresponding array, that contains the pixel values, in image_map. Finally let's loop through our pixels, and paste them on the image. We can either show the image with image.show() or save it using image.save("out.png"). But wait ?? What is thi

```python
for y in range(height):
    for x in range(width):
        image_map[x, y] = tuple(map(int, pixels[x+(y * width)].split(',')))
```

**Expected:** show the image with image.

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Prog/pixel_poney/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Prog/pixel_poney/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
