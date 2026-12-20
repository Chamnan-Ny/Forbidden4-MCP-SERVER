# Ancient History

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E641D185E75D1A3D`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Web Exploitation/Ancient History/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Web%20Exploitation/Ancient%20History/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

I must have been sleep hacking or something, I don't remember visiting all of these sites... http://mercury.picoctf.net:52731/ (try a couple different browsers if it's not working right)

## Concept

I must have been sleep hacking or something, I don't remember visiting all of these sites... http://mercury.picoctf.net:52731/ (try a couple different browsers if it's not working right)

## Objective

Reproduce the documented solution for Ancient History and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach

## Phases

### analysis: Approach

Haha I probably did this the "un-fun" way. First upon inspecting the page, I realized there's a lot of JavaScript *stuff*. ...as you can see... that's a lot of *stuff*. I noticed some commands that look like: The ?p is the first character in "picoCTF". By manually searching for "url" and assembling the characters together one by one, the flag can be obtained.

```js
window.history.pushState({urlpath:'/index.html?p'}, "", '/index.html?p');
```

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Web Exploitation/Ancient History/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Web%20Exploitation/Ancient%20History/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
