# misc 250

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FE42A1EB1E7328C`
> Repository: p4-team/ctf
> Original path: 2016-10-26-ekoparty/misc_250/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-26-ekoparty/misc_250/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 10 26 Ekoparty
**Difficulty:** 

## Description

Old but gold (misc, 250 points, solved by 76) This chall involves parsing and decoding old recording medium - punch cards We used pillow to detect if a given box is ticked or not: for x in range(2, 82): column = "" for y in range(2, 25, 2): if(isWhite(pix[x*7 + 4, y*10 + 5])): column += ("O") else: column += (" ") sys.stdout.write(IBM_MODEL_029_KEYPUNCH[0][find(column)]) IBM_MODEL_029_KEYPUNCH = [ " /&-0123456789ABCDEFGHIJKLMNOPQR/STUVWXYZ:#@'=x.? |", "12 / O OOOOOOOOO OOOOOO |", "11| O OOOOOOOOO OOOOOO |", " 0| O OOOOOOOOO OOOOOO |", " 1| O O O O |", " 2| O O O O O O O O |", " 3| O O O O O O O O |", " 4| O O O O O O O O |", " 5| O O O O O O O O |", " 6| O O O O O O O O |", " 7| O O O O O O O O |", " 8| O O O O OOOOOOOOOOOOOOOOOOOOOOOO |", " 9| O O O O |", " ||", ] def getRow(q): out = "" for i in range(len(IBM_MODEL_029_KEYPUNCH)): out += IBM_MODEL_029_KEYPUNCH[i][q] return out def chec

## Concept

Old but gold (misc, 250 points, solved by 76) This chall involves parsing and decoding old recording medium - punch cards We used pillow to detect if a given box is ticked or not: for x in range(2, 82): column = "" for y in range(2, 25, 2): if(isWhite(pix[x*7 + 4, y*10 + 5])): column += ("O") else: column += (" ") sys.stdout.write(IBM_MODEL_029_KEYPUNCH[0][find(column)]) IBM_MODEL_029_KEYPUNCH = [ " /&-0123456789ABCDEFGHIJKLMNOPQR/STUVWXYZ:#@'=x.? |", "12 / O OOOOOOOOO OOOOOO |", "11| O OOOOOOOOO OOOOOO |", " 0| O OOOOOOOOO OOOOOO |", " 1| O O O O |", " 2| O O O O O O O O |", " 3| O O O O O O O O |", " 4| O O O O O O O O |", " 5| O O O O O O O O |", " 6| O O O O O O O O |", " 7| O O O O O O O O |", " 8| O O O O OOOOOOOOOOOOOOOOOOOOOOOO |", " 9| O O O O |", " ||", ] def getRow(q): out = "" for i in range(len(IBM_MODEL_029_KEYPUNCH)): out += IBM_MODEL_029_KEYPUNCH[i][q] return out def chec

## Objective

Reproduce the documented solution for misc 250 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** The decoding part is done simply by using a template such as this one:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Output of the [script](punched.py):

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** The flag is a concatenation of typos in the text:
`EKO(M41NFR4M3)`

## Source

- Repository: `p4-team/ctf`
- Path: `2016-10-26-ekoparty/misc_250/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-26-ekoparty/misc_250/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
