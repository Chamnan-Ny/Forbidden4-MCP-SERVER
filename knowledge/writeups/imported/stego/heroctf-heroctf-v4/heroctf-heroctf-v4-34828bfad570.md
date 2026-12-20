# HyperCube%7

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73280B9EA68DDA35`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Steganography/HyperCube7/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Steganography/HyperCube7/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

IEEE 5529581 Hints : Modulo 7 n = 3 Flag Height : 100 Flag Width : 100 To pass from a pixel to a decimal number: It is necessary to make a conversion of the greyscale value of the pixel of a base 2n+1 to a base 10 Format : Hero{} Author : Thib

## Concept

IEEE 5529581 Hints : Modulo 7 n = 3 Flag Height : 100 Flag Width : 100 To pass from a pixel to a decimal number: It is necessary to make a conversion of the greyscale value of the pixel of a base 2n+1 to a base 10 Format : Hero{} Author : Thib

## Objective

Reproduce the documented solution for HyperCube%7 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Phases

### analysis: Write up

Looking at the description of the challenge, we realize that we have to use a research paper available on IEEE: https://ieeexplore.ieee.org/document/5529581. It is a method that divides a cover image in blocks of n pixels. A pixel in each group is modified one gray scale value at most to hide a secret digit. In order to find the flag, there are 3 essential informations to know: the modulo used, the height and the width of the image containing the flag. I also provide the value of n to help. How

```go
func baseTo(secVal []int, base int) int {

	// it takes array and base of array and return ten base
	i := 0
	val := 0

	for i = 0; i < len(secVal); i++ {
		val += secVal[i] * int(math.Pow(float64(base), float64(len(secVal)-i-1)))
	}

	return val
}

func decryption(cover *image.Gray, height int, width int) *image.Gray {

	modeSevenPixel := 3
	numOfPixelModule7 := 3 * modeSevenPixel

	stego := image.NewGray(image.Rectangle{image.Point{0, 0}, image.Point{width, height}})

	//(x+2y+3z)%7 to compute f 
	for i := 0; i < width*height; i++ {
		val := []int{}
		for j := 0; j < numOfPixelModule7/modeSevenPixel; j++ {
			index := modeSevenPixel*j + numOfPixelModule7*i
			val = append(val, (int(cover.Pix[index])+2*int(cover.Pix[index+1])+3*int(cover.Pix[index+2]))%7)
		}
		value := baseTo(val, 7)
		stego.Pix[i] = uint8(value)
	}

	return stego
}
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Steganography/HyperCube7/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Steganography/HyperCube7/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
