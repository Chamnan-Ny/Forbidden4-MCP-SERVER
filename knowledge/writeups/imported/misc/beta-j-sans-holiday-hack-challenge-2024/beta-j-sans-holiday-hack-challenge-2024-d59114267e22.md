# BONUS OBJECTIVE - Hidden Story

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EED6855A0008EA77`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2024
> Original path: _BONUS OBJECTIVE - Hidden Story.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2024/blob/f597f985f0012ae5d816272109df2042072a0b1c/_BONUS%20OBJECTIVE%20-%20Hidden%20Story.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** SANS Holiday Hack Challenge 2024
**Difficulty:** 

## Description

When we retrieve the strips of paper from the shredder in Objective 5 – Frosty Keypad we get a zip file with _“one thousand little tiny shredded pieces of paper—each scrap whispering a secret, waiting for the right hardware hacker to piece the puzzle back together!”_. We were able to piece these together for Objective 6.md), but that’s not the only hidden message they hold! Each jpg file in the zip file appears to hold an interesting string in the comments field of the metadata. I used a python script to extract comments field from metadata to a text file and then pasted the contents in cyberchef and converted from base64. This gives us pairs of strings enclosed in quotation marks, separated

## Concept

When we retrieve the strips of paper from the shredder in Objective 5 – Frosty Keypad we get a zip file with _“one thousand little tiny shredded pieces of paper—each scrap whispering a secret, waiting for the right hardware hacker to piece the puzzle back together!”_. We were able to piece these together for Objective 6.md), but that’s not the only hidden message they hold! Each jpg file in the zip file appears to hold an interesting string in the comments field of the metadata. I used a python script to extract comments field from metadata to a text file and then pasted the contents in cyberchef and converted from base64. This gives us pairs of strings enclosed in quotation marks, separated

## Objective

When we retrieve the strips of paper from the shredder in Objective 5 – Frosty Keypad we get a zip file with _“one thousand little tiny shredded pieces of paper—each scrap whispering a secret, waiting for the right hardware hacker to piece the puzzle back together!”_. We were able to piece these together for Objective 6.md), but that’s not the only hidden message they hold! Each jpg file in the zip file appears to hold an interesting string in the comments field of the metadata. I used a python script to extract comments field from metadata to a text file and then pasted the contents in cyberchef and converted from base64. This gives us pairs of strings enclosed in quotation marks, separated

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ["==gN", "e s"]["==QO", "eal"]["=IjM", "y i"]["=ETM", "f t"]["=MTM", "Nor"]["=MjM", "f y"]["=kjM", "r),"]["=cTM", "not"]["=YTM", "e ("]["=gjM", "dee"]["==gM", "g a"]["=UjM", "re "]["==AO", "y r"]["==QN", " th"]["==AN", " in"]["=QTM", "th "]["==wM", "go,"]["=YjM", "a r"]["=ATM", "m o"]["=kTM", "o f"]

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
From_Base64('A-Za-z0-9+/=',true,false)
Regular_expression('User defined','\\[([^\\]]+)\\]',false,false,false,false,false,false,'List capture groups')
Find_/_Replace({'option':'Regex','string':', '},'%',true,false,true,false)
Find_/_Replace({'option':'Simple string','string':'"'},'',true,false,true,false)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
==gN%e s
==QO%eal
=IjM%y i
=ETM%f t
=MTM%Nor
=MjM%f y
=kjM%r),
=cTM%not
=YTM%e (

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Remove_whitespace(false,true,true,true,true,false)

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2024`
- Path: `_BONUS OBJECTIVE - Hidden Story.md`
- Commit: `f597f985f0012ae5d816272109df2042072a0b1c`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2024/blob/f597f985f0012ae5d816272109df2042072a0b1c/_BONUS%20OBJECTIVE%20-%20Hidden%20Story.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
