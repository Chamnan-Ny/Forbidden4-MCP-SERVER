# MatchTheRegex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F6F1161554246E0`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Web_Exploitation/MatchTheRegex.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Web_Exploitation/MatchTheRegex.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/356

## Concept

The comment in the function suggests that the regular expression matching the input is ^p.....F!?. This means that the input should 1. Start with the lower letter 'p' 2. Then include any 5 characters ('.' matches any character) 3. Then be followed by an upper letter 'F' 4. Then have an optional '!'

## Objective

Reproduce the documented solution for MatchTheRegex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Checking the web page and source code

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/356

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Web Exploitation
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SUNDAY JACOB NWANYIM

Description:
How about trying to match a regular expression

The website is running here.

Hints:
1. Access the webpage and try to match the regular expression associated with the text field

### exploitation: Checking the web page and source code

Browsing to the web site you see: A 'Valid Input' text A text input field A Submit button Let's view the source of the web page and especially the send_request function

```javascript
function send_request() {
        let val = document.getElementById("name").value;
        // ^p.....F!?
        fetch(`/flag?input=${val}`)
            .then(res => res.text())
            .then(res => {
                const res_json = JSON.parse(res);
                alert(res_json.flag)
                return false;
            })
        return false;
    }
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Web_Exploitation/MatchTheRegex.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Web_Exploitation/MatchTheRegex.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
