# Bookmarklet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA9E18D8312F6488`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Web_Exploitation/Bookmarklet.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Web_Exploitation/Bookmarklet.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/406

## Concept

Challenge link: https://learn.cylabacademy.org/library/406

## Objective

Reproduce the documented solution for Bookmarklet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution

## Tools

john

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/406

**Expected:** Level: Easy
Points: 50
Tags: picoCTF 2024, Web Exploitation, obfuscation, browser_webshell_solvable, browser
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JEFFERY JOHN

Description:
Why search for the flag when I can make a bookmarklet to print it for me?

Browse here, and find the flag!

Hints:
1. A bookmarklet is a bookmark that runs JavaScript instead of loading a webpage.
2. What happens when you click a bookmarklet?
3. Web browsers have other ways to run JavaScript too.

### exploitation: Solution

Browse to the web site and you will see a web page like this: The text box contains the following JavaScript: You can decode this by running the code in the browser's DevTools. Press F12 or Ctrl + Shift + I to activate the developer tools. Select the Console tab and type allow pasting followed by the code: The flag will be shown in an alert-box. For additional information, please see the references below.

```javascript
javascript:(function() {
            var encryptedFlag = "àÒÆÞ¦È¬ëÙ£ÖÓÚåÛÑ¢ÕÓÓÇ¡¥Ìí";
            var key = "picoctf";
            var decryptedFlag = "";
            for (var i = 0; i < encryptedFlag.length; i++) {
                decryptedFlag += String.fromCharCode((encryptedFlag.charCodeAt(i) - key.charCodeAt(i % key.length) + 256) % 256);
            }
            alert(decryptedFlag);
        })();
```

**Expected:** allow pasting
>         javascript:(function() {
            var encryptedFlag = "àÒÆÞ¦È¬ëÙ£Ö�ÓÚåÛÑ¢ÕÓ�¡��ÒÅ¤�í";
            var key = "picoctf";
            var decryptedFlag = "";
            for (var i = 0; i < encryptedFlag.length; i++) {
                decryptedFlag += String.fromCharCode((encryptedFlag.charCodeAt(i) - key.charCodeAt(i % key.length) + 256) % 256);
            }
            alert(decryptedFlag);
        })();

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Web_Exploitation/Bookmarklet.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Web_Exploitation/Bookmarklet.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
