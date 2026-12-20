# strpos

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A883D7834C32A5EE`
> Repository: ctfs/write-ups-2015
> Original path: sCTF-2015/web/strpos/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/web/strpos/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SCTF 2015
**Difficulty:** 

## Description

Loading the website the user is greeted by an empty PHP page. Checking the source, one would find the following: After analysing the code the user would figure the PHP script utilises a GET tag called plang, and the statement in which the user must break to retrieve the flag is the following: After some Googling it's found what strpos and strlen does: strpos — Find the position of the first occurrence of a substring in a string. strlen — Get string length. The issue becomes evident. The variable submitted through plang must contain the string answer, but must also be smaller than length 2, which is technically impossible. After some Googling on PHP variables and exploits, it's found that the

## Concept

Loading the website the user is greeted by an empty PHP page. Checking the source, one would find the following: After analysing the code the user would figure the PHP script utilises a GET tag called plang, and the statement in which the user must break to retrieve the flag is the following: After some Googling it's found what strpos and strlen does: strpos — Find the position of the first occurrence of a substring in a string. strlen — Get string length. The issue becomes evident. The variable submitted through plang must contain the string answer, but must also be smaller than length 2, which is technically impossible. After some Googling on PHP variables and exploits, it's found that the

## Objective

Reproduce the documented solution for strpos and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)

## Phases

### analysis: Writeup

Loading the website the user is greeted by an empty PHP page. Checking the source, one would find the following: After analysing the code the user would figure the PHP script utilises a GET tag called plang, and the statement in which the user must break to retrieve the flag is the following: After some Googling it's found what strpos and strlen does: strpos — Find the position of the first occurrence of a substring in a string. strlen — Get string length. The issue becomes evident. The variable

### analysis: Writeup (command 2)

Loading the website the user is greeted by an empty PHP page. Checking the source, one would find the following: After analysing the code the user would figure the PHP script utilises a GET tag called plang, and the statement in which the user must break to retrieve the flag is the following: After some Googling it's found what strpos and strlen does: strpos — Find the position of the first occurrence of a substring in a string. strlen — Get string length. The issue becomes evident. The variable

```php
if(strpos($a,"answer") !== false && strlen($a) < 2)
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `sCTF-2015/web/strpos/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/web/strpos/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
