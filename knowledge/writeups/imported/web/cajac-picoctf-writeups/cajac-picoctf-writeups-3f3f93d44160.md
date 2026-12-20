# GET aHEAD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F62D0CA72148940F`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Web_Exploitation/GET_aHEAD.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Web_Exploitation/GET_aHEAD.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/132

## Concept

Challenge link: https://learn.cylabacademy.org/library/132

## Objective

Reproduce the documented solution for GET aHEAD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

burpsuite, curl

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/132

**Expected:** Level: Easy
Points: 20
Tags: picoCTF 2021, Web Exploitation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: MADSTACKS

Description:
Find the flag being held on this server to get ahead of the competition 
http://mercury.picoctf.net:47967/

Hints:
1. Maybe you have more than 2 choices
2. Check out tools like Burpsuite to modify your requests and look at the responses

### exploitation: Solution

The challenge name strongly suggests that you should access the page with the HEAD HTTP request method. Let's use the curl tool to do that And as expected, there is the flag as a custom HTTP header. For additional information, please see the references below.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Web_Exploitation/GET_aHEAD]
└─$ curl -I http://mercury.picoctf.net:47967          
HTTP/1.1 200 OK
flag: <REDACTED_FLAG>
Content-type: text/html; charset=UTF-8

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Web_Exploitation/GET_aHEAD.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Web_Exploitation/GET_aHEAD.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
