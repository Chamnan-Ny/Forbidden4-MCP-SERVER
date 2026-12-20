# picobrowser

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-009BD9EC42CE43D7`
> Repository: PS-003R32/picoCTF
> Original path: picoCTF-2019/Web-Exploitation/picobrowser.md
> Source: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2019/Web-Exploitation/picobrowser.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

This website can be rendered only by picobrowser, go and catch the flag! https://jupiter.challenges.picoctf.org/problem/28921/ (link) or http://jupiter.challenges.picoctf.org:28921 In this challenge the server will only respond and return the flag if we are using picobrowser. Since theres no such browser, we will use curl to send http requests. curl has a useragent field which we can set for any browser. So we will use the following command to send requests. Flag:

## Concept

This website can be rendered only by picobrowser, go and catch the flag! https://jupiter.challenges.picoctf.org/problem/28921/ (link) or http://jupiter.challenges.picoctf.org:28921 In this challenge the server will only respond and return the flag if we are using picobrowser. Since theres no such browser, we will use curl to send http requests. curl has a useragent field which we can set for any browser. So we will use the following command to send requests. Flag:

## Objective

Reproduce the documented solution for picobrowser and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

curl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
curl -A "picobrowser" https://jupiter.challenges.picoctf.org/problem/28921/flag > opt.txt
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
cat opt.txt | grep <REDACTED_FLAG>
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `PS-003R32/picoCTF`
- Path: `picoCTF-2019/Web-Exploitation/picobrowser.md`
- Commit: `bcaf80b370d938d63f2b924f648d681ce5fd96da`
- URL: https://github.com/PS-003R32/picoCTF/blob/bcaf80b370d938d63f2b924f648d681ce5fd96da/picoCTF-2019/Web-Exploitation/picobrowser.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
