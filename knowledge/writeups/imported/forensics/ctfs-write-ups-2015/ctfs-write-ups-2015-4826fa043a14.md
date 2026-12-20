# EasyCTF 2015: 49 Shades of Gray (125)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F59B484C0CE3BE23`
> Repository: ctfs/write-ups-2015
> Original path: easyctf-2015/forensics/49-shades-of-gray/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/49-shades-of-gray/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Easyctf 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeup links: We are given a picture: The description and name of this task suggests that there are only 49 types of rgb values that form a gray shade and that we have to find the missing shade. We run this python script on the image to get all pixel values and sort the unique occurrences of the pixel values numerically to get all used rgb values: Using wc, we indeed see only 49 lines, meaning 49 used rgb values that form a specific gray. We find the missing combination: 80 80 80 or in hex 50 50 50. The final flag is 505050

## Concept

by polym This writeup is based on following writeup links: We are given a picture: The description and name of this task suggests that there are only 49 types of rgb values that form a gray shade and that we have to find the missing shade. We run this python script on the image to get all pixel values and sort the unique occurrences of the pixel values numerically to get all used rgb values: Using wc, we indeed see only 49 lines, meaning 49 used rgb values that form a specific gray. We find the missing combination: 80 80 80 or in hex 50 50 50. The final flag is 505050

## Objective

Reproduce the documented solution for EasyCTF 2015: 49 Shades of Gray (125) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

python

## Phases

### analysis: Write-up

by polym This writeup is based on following writeup links: We are given a picture: The description and name of this task suggests that there are only 49 types of rgb values that form a gray shade and that we have to find the missing shade. We run this python script on the image to get all pixel values and sort the unique occurrences of the pixel values numerically to get all used rgb values: Using wc, we indeed see only 49 lines, meaning 49 used rgb values that form a specific gray. We find the

```bash
python2.7 ~/scripts/pixels.py shades.png  | sort -nu
0 0 0
5 5 5
10 10 10
15 15 15
20 20 20
25 25 25
30 30 30
35 35 35
40 40 40
45 45 45
50 50 50
55 55 55
60 60 60
65 65 65
70 70 70
75 75 75
85 85 85
90 90 90
95 95 95
100 100 100
105 105 105
110 110 110
115 115 115
120 120 120
125 125 125
130 130 130
135 135 135
140 140 140
145 145 145
150 150 150
155 155 155
160 160 160
165 165 165
170 170 170
175 175 175
180 180 180
185 185 185
190 190 190
195 195 195
200 200 200
205 205 205
210 210 210
215 215 215
220 220 220
225 225 225
230 230 230
235 235 235
240 240 240
245 245 245
python2.7 ~/scripts/pixels.py shades.png  | sort -nu  | wc
      49     147     525
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `easyctf-2015/forensics/49-shades-of-gray/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/49-shades-of-gray/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
