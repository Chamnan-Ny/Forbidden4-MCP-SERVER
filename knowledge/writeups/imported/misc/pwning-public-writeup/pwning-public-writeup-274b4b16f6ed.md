# Trump likes Colors Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FAE72E646C2CF4CE`
> Repository: pwning/public-writeup
> Original path: hackthevote2016/for250-trump-likes-colors/Readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackthevote2016/for250-trump-likes-colors/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hackthevote 2016
**Difficulty:** 

## Description

Somebody leAked TrumP's favorite colors, looks like they used a really esoteric format. Some chiNese hacker named "DanGer Mouse" provided us the leak, getting this crucial info could really sway voters at the polls!"

## Concept

Somebody leAked TrumP's favorite colors, looks like they used a really esoteric format. Some chiNese hacker named "DanGer Mouse" provided us the leak, getting this crucial info could really sway voters at the polls!"

## Objective

Reproduce the documented solution for Trump likes Colors Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Implementation:
- Implementation: (command 2)

## Tools

python, file

## Phases

### analysis: Implementation:

We iterate through the pixels of each frame and set a new image's pixels to be the relative color frequencies: Where we get: Cleaning this image up, we see that in the above image, each bar has a unique height, and that there are approximately enough bars to make out the characters in a flag. Additionally, each bar has a height on the range [0,128), suggesting to us that the height of each bar corresponds to an ASCII character. Modifying our script, we get the height of each bar and its correspo

```python
if (pix[row,col]==(255,255,255,255)): 
	continue #Ignore black pixels
else:
	#Get the RGBA Value of the a pixel of an image
	rs+= pix[row,col][0]
	gs+=pix[row,col][1]
	bs+=pix[row,col][2] 
	# Set the RGBA Value of the image (tuple)
	
 pixels[i/128,i % 128]= (255*rs/(rs+bs+gs),
 	(255*gs/(rs+gs+bs)),(255*bs/(rs+gs+bs)))
```

**Expected:** we see that in the above image, each bar has a unique height, and that there are approximately enough bars to make out the characters in a flag.

### analysis: Implementation: (command 2)

We iterate through the pixels of each frame and set a new image's pixels to be the relative color frequencies: Where we get: Cleaning this image up, we see that in the above image, each bar has a unique height, and that there are approximately enough bars to make out the characters in a flag. Additionally, each bar has a height on the range [0,128), suggesting to us that the height of each bar corresponds to an ASCII character. Modifying our script, we get the height of each bar and its correspo

```python
t=""
for column in columnHeights:
	if (column!=127):
		t+= str(unichr(column))
print t
```

**Expected:** we see that in the above image, each bar has a unique height, and that there are approximately enough bars to make out the characters in a flag.

## Source

- Repository: `pwning/public-writeup`
- Path: `hackthevote2016/for250-trump-likes-colors/Readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackthevote2016/for250-trump-likes-colors/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
