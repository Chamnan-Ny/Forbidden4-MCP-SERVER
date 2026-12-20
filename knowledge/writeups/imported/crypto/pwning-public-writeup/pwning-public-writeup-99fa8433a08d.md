# Matrix LED — Miscellaneous Challenge — Writeup by Matthew Savage, Artemis Tosini, and Robert Xiao

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2EF4C1197E7D65D7`
> Repository: pwning/public-writeup
> Original path: twctf2018/matrix/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/matrix/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

A program sends a secret key and a flag "jpeg" to an Arduino connected to a WS2812B led matrix. A program on the Arduino encrypts the data and prints it out the data with a custom encoding onto the LED matrix. We recieve the Arduino binary, a Python program that was used to send the flag to the Arduino, a video of the LED matrix, and pictures of the circuit.

## Concept

A program sends a secret key and a flag "jpeg" to an Arduino connected to a WS2812B led matrix. A program on the Arduino encrypts the data and prints it out the data with a custom encoding onto the LED matrix. We recieve the Arduino binary, a Python program that was used to send the flag to the Arduino, a video of the LED matrix, and pictures of the circuit.

## Objective

Reproduce the documented solution for Matrix LED — Miscellaneous Challenge — Writeup by Matthew Savage, Artemis Tosini, and Robert Xiao and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, binwalk

## Phases

### exploitation: Solution

We started by trying to decode the video. Luckily, the video did not move, so we did not have to do any tracking. Our first method involved decoding each frame by selecting several LEDs in each pixel and attempting to find the best color by the closest RGB value. However, this had trouble discerning between yellow and orange. While the error correction in the encoing may have been able to deal with this, we decided to use a more accurate method. To improve accuracy, we were able to retool some o

**Expected:** J48 pruned tree
------------------

blue  0.702083: 3 (67.0)
|   brightness > 0.002659
|   |   hue  2.435594: 2 (103.0)
blue > 0.844118
|   red  0.784926: 4 (63.0)
|   red > 0.568995
|   |   green  0.703431: 7 (73.0)

[...]

=== Error on training data ===

Correctly Classified Instances         599               99.8333 %
Incorrectly Classified Instances         1                0.1667 %
Kappa statistic                          0.9981
Mean absolute error                      0.0008
Root mean squared error                  0.0203
Relative absolute error                  0.3786 %
Root relative squared error              6.1536 %
Total Number of Instances              600

[...]

=== Confusion Matrix ===

   a   b   c   d   e   f   g   h   <-- classified as
  98

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/matrix/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/matrix/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
