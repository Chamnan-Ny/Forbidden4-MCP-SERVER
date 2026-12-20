# OBJECTIVE 4 - Recover the Web Ring

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-393ADA71D6D006B0`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2022
> Original path: OBJECTIVE 4 - Recover the Web Ring/OBJECTIVE_4E-Open_Boria_Mine_Door.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%204%20-%20Recover%20the%20Web%20Ring/OBJECTIVE_4E-Open_Boria_Mine_Door.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2022
**Difficulty:** 

## Description

Open the door to the Boria Mines. Help Alabaster Snowball in the Web Ring to get some hints for this challenge.

## Concept

Open the door to the Boria Mines. Help Alabaster Snowball in the Web Ring to get some hints for this challenge.

## Objective

Reproduce the documented solution for OBJECTIVE 4 - Recover the Web Ring and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Phases

### analysis: PROCEDURE :

My first thought was to try and find a keyboard input that resembles the elven fonts enough to fool the captcha system. After some trial and error, I found that I could unlock Pin1 by entering a string of mmmmmmmmmmmmmmmmmm which only worked since the two pins are white and on the same line. For Pin2 I could see by examining the code, that the input accepts html (There’s a convenient reminder in the code’s inline documentation to filter out html next time). I attempted to use tags to link to ext

Documented artifact:

### analysis: PROCEDURE : (command 2)

My first thought was to try and find a keyboard input that resembles the elven fonts enough to fool the captcha system. After some trial and error, I found that I could unlock Pin1 by entering a string of mmmmmmmmmmmmmmmmmm which only worked since the two pins are white and on the same line. For Pin2 I could see by examining the code, that the input accepts html (There’s a convenient reminder in the code’s inline documentation to filter out html next time). I attempted to use tags to link to ext

Documented artifact:
<>

### analysis: PROCEDURE : (command 3)

My first thought was to try and find a keyboard input that resembles the elven fonts enough to fool the captcha system. After some trial and error, I found that I could unlock Pin1 by entering a string of mmmmmmmmmmmmmmmmmm which only worked since the two pins are white and on the same line. For Pin2 I could see by examining the code, that the input accepts html (There’s a convenient reminder in the code’s inline documentation to filter out html next time). I attempted to use tags to link to ext

Documented artifact:
>>

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2022`
- Path: `OBJECTIVE 4 - Recover the Web Ring/OBJECTIVE_4E-Open_Boria_Mine_Door.md`
- Commit: `1eb9a8a538585b40527f5a3646aab6b6a6a3e079`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%204%20-%20Recover%20the%20Web%20Ring/OBJECTIVE_4E-Open_Boria_Mine_Door.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
