# You Should Die

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C804A5748306BBB1`
> Repository: blackviking27/CTFs
> Original path: HeroCTF 2021/You_Should_Die_writeup.md
> Source: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/HeroCTF%202021/You_Should_Die_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** HeroCTF 2021
**Difficulty:** 

## Description

Visting the website gives us an marketing website with very less functionality. If we looka the source code we can see this comment, For developper : Do not forget to remove admin.php.bak ! Regards,Security Team --> Navigating to /admin.php.bak gives the file. Looking at the file we can see that the /admin.php (I guessed this file existed because the admin.php.bak was there) is using the logged parameter to check if we are admin or not. Now if we send the request http://chall1.heroctf.fr:9000/admin.php?logged=true we get an alert saying that You are not the admin but we send the same reqeust with curl curl "http://chall1.heroctf.fr:9000/admin.php?logged=true" we get the flag, this happens be

## Concept

Visting the website gives us an marketing website with very less functionality. If we looka the source code we can see this comment, For developper : Do not forget to remove admin.php.bak ! Regards,Security Team --> Navigating to /admin.php.bak gives the file. Looking at the file we can see that the /admin.php (I guessed this file existed because the admin.php.bak was there) is using the logged parameter to check if we are admin or not. Now if we send the request http://chall1.heroctf.fr:9000/admin.php?logged=true we get an alert saying that You are not the admin but we send the same reqeust with curl curl "http://chall1.heroctf.fr:9000/admin.php?logged=true" we get the flag, this happens be

## Objective

Reproduce the documented solution for You Should Die and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl, file

## Phases

### exploitation: Solution

Visting the website gives us an marketing website with very less functionality. If we looka the source code we can see this comment, For developper : Do not forget to remove admin.php.bak ! Regards,Security Team --> Navigating to /admin.php.bak gives the file. Looking at the file we can see that the /admin.php (I guessed this file existed because the admin.php.bak was there) is using the logged parameter to check if we are admin or not. Now if we send the request http://chall1.heroctf.fr:9000/ad

**Expected:** gives us an marketing website with very less functionality.

## Source

- Repository: `blackviking27/CTFs`
- Path: `HeroCTF 2021/You_Should_Die_writeup.md`
- Commit: `0d046ea37c80546455805106ad6c6e520049f9c9`
- URL: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/HeroCTF%202021/You_Should_Die_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
