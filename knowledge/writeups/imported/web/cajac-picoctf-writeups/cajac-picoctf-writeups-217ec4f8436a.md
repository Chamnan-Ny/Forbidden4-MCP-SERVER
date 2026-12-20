# Old Sessions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDECE89565CE6028`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/Web_Exploitation/Old_Sessions.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/Web_Exploitation/Old_Sessions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/739

## Concept

Challenge link: https://learn.cylabacademy.org/library/739

## Objective

Reproduce the documented solution for Old Sessions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Register a new user

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/739

**Expected:** Level: Easy
Tags: Web Exploitation, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: David Gaviria

Description:
Proper session timeout controls are critical for securing user accounts. If a user logs in on a public or 
shared computer but doesn’t explicitly log out (instead simply closing the browser tab), and session 
expiration dates are misconfigured, the session may remain active indefinitely.

This then allows an attacker using the same browser later to access the user’s account without needing 
credentials, exploiting the fact that sessions never expire and remain authenticated. Your friend tells 
you to check out a new social media platform he built a few years ago. Although its still under development, 
he said the site is almost complete. He also mentioned that he hates constantly logging into sites, and 
so has made his page that 'once you login, you never have to log-out again'!

Browse here, and find the flag!

Hints:
1. Do you know how to use t

### analysis: Register a new user

Since we don't have any credentials, we register a new user: Username: cajac Password: <REDACTED_SECRET> After logging in we see a number of messages: One of the messages mentions a strange page called /sessions. The page contains the stored session cookies: To hijack the admin-session we should change our session cookie to the admin one. Press F12 to start DevTools. Select the Application tab and make sure the site is selected under Cookies in the menu to the left:

**Expected:** 1) session:Ot2Ln5AR9sHpfZ4MFbxSzzhrmaItCEfWPqBgkwC93Do, {'_permanent': True, 'key': 'admin'}

2) session:EJ0X0H4bvqJLmldEt10GMuL85GhV-ZK3NcKa2YEfDxM, {'_permanent': True, 'key': 'cajac'}

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/Web_Exploitation/Old_Sessions.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/Web_Exploitation/Old_Sessions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
