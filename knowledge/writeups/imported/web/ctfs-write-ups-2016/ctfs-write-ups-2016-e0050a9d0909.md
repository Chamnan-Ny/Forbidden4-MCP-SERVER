# Internetwache CTF 2016 : Replace with Grace

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE770BDB8932862D`
> Repository: ctfs/write-ups-2016
> Original path: internetwache-ctf-2016/web/replace-with-grace-60/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/web/replace-with-grace-60/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Internetwache CTF 2016
**Difficulty:** 

## Description

by LosFuzzys The given website is used to "Search & Replace" with regular expressions. From other challenges we know, that we can execute php code using: (Check out this Stackoverflow answer for details.) The problem was, that the website filtered some inputs like: file open It worked with: A simple, but nice challenge.

## Concept

by LosFuzzys The given website is used to "Search & Replace" with regular expressions. From other challenges we know, that we can execute php code using: (Check out this Stackoverflow answer for details.) The problem was, that the website filtered some inputs like: file open It worked with: A simple, but nice challenge.

## Objective

Reproduce the documented solution for Internetwache CTF 2016 : Replace with Grace and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

by LosFuzzys The given website is used to "Search & Replace" with regular expressions. From other challenges we know, that we can execute php code using: (Check out this Stackoverflow answer for details.) The problem was, that the website filtered some inputs like: file open It worked with: A simple, but nice challenge.

```php
/(.*)/e
```

### analysis: Write-up (command 2)

by LosFuzzys The given website is used to "Search & Replace" with regular expressions. From other challenges we know, that we can execute php code using: (Check out this Stackoverflow answer for details.) The problem was, that the website filtered some inputs like: file open It worked with: A simple, but nice challenge.

```php
var_dump(show_source('flag.php'));
```

### analysis: Write-up (command 3)

by LosFuzzys The given website is used to "Search & Replace" with regular expressions. From other challenges we know, that we can execute php code using: (Check out this Stackoverflow answer for details.) The problem was, that the website filtered some inputs like: file open It worked with: A simple, but nice challenge.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `internetwache-ctf-2016/web/replace-with-grace-60/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/internetwache-ctf-2016/web/replace-with-grace-60/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
