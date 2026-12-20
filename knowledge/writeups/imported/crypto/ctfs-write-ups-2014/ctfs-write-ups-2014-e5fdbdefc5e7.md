# Sharif University Quals CTF 2014: Sudoku Image Encryption

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2542226997C9D7F6`
> Repository: ctfs/write-ups-2014
> Original path: su-ctf-quals-2014/sudoku_image_encryption/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/sudoku_image_encryption/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Su CTF Quals 2014
**Difficulty:** 

## Description

We are given two images: Noticing the title "Row Major Order" and having a sudoku to solve, we come to the conclusion that we have to rearrange the picture fragments (of size 50x50 pixels) by row given the solution of the sudoku. The following script just does this: The resulting flag.png: Success! Our flag is d41d8cd98f00b204e9800998ecf8427e3.

## Concept

We are given two images: Noticing the title "Row Major Order" and having a sudoku to solve, we come to the conclusion that we have to rearrange the picture fragments (of size 50x50 pixels) by row given the solution of the sudoku. The following script just does this: The resulting flag.png: Success! Our flag is d41d8cd98f00b204e9800998ecf8427e3.

## Objective

Reproduce the documented solution for Sharif University Quals CTF 2014: Sudoku Image Encryption and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

We are given two images: Noticing the title "Row Major Order" and having a sudoku to solve, we come to the conclusion that we have to rearrange the picture fragments (of size 50x50 pixels) by row given the solution of the sudoku. The following script just does this: The resulting flag.png: Success! Our flag is d41d8cd98f00b204e9800998ecf8427e3.

Documented artifact:
#!/bin/bash
mkdir in out result
for i in {1..9}; do
	for j in {1..9}; do convert -extract 50x50+$(($((j-1))*50))+$(($((i-1))*50)) image.png in/a$i-$j.png; done
	COUNT=1
	sed "${i}q;d" solution | grep --color=none -o . | while read n; do
		cp in/a$i-$COUNT.png out/a$i-$n.png; COUNT=$((COUNT+1))
	done
	convert +append out/a$i-{1..9}.png result/out$i.png
done

for i in {1..9}; do convert -append result/<REDACTED_FLAG>.png flag.png; done

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `su-ctf-quals-2014/sudoku_image_encryption/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/sudoku_image_encryption/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
