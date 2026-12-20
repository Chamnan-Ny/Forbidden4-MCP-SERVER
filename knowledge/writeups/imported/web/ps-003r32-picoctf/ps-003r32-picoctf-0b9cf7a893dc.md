# Roboto Sans

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B342CB4C2B72892`
> Repository: PS-003R32/picoCTF
> Original path: picoCTF-2022/Web-Exploitation/Roboto Sans.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2022/Web-Exploitation/Roboto%20Sans.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

The flag is somewhere on this web application not necessarily on the website. Find it. Check this out. The title suggests us that the flag might be somewhere in a directory related to roboto sans, which is a font type. So you might go to the css file, but the flag is not present there. If you crawl through all the links the flag is not there either. So we will try navigating to the robots.txt file because it has allow lists. Type /robots.txt in the url. You will notice two lines containing, which looks like base64 encoding. Copy the encoded text and use the command line utility for base64 to decode it. Now we only have this encoded text. Do the decoding in parts as theres a semicolon which might be throwing an error. If you decode the second line, you will see it returns a path. Navigate to the path by adding it to the original url, as below. Flag:

## Concept

The flag is somewhere on this web application not necessarily on the website. Find it. Check this out. The title suggests us that the flag might be somewhere in a directory related to roboto sans, which is a font type. So you might go to the css file, but the flag is not present there. If you crawl through all the links the flag is not there either. So we will try navigating to the robots.txt file because it has allow lists. Type /robots.txt in the url. You will notice two lines containing, which looks like base64 encoding. Copy the encoded text and use the command line utility for base64 to decode it. Now we only have this encoded text. Do the decoding in parts as theres a semicolon which might be throwing an error. If you decode the second line, you will see it returns a path. Navigate to the path by adding it to the original url, as below. Flag:

## Objective

Reproduce the documented solution for Roboto Sans and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
echo "ZmxhZzEudHh0;anMvbXlmaWanMvbXlmaWxlLnR4dA==" | base64 -d
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `picoCTF-2022/Web-Exploitation/Roboto Sans.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2022/Web-Exploitation/Roboto%20Sans.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
