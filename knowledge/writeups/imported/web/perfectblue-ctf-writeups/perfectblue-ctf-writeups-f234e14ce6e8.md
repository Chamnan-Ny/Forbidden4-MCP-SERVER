# Web 01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF026AC97932519E`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/whitehat-grandprix-2020/web01/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/web01/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** 2020
**Difficulty:** 

## Description

This challenge introduces two bugs, one of which leads to solution: There's SSRF and LFI in page parameter. After trying multiple files, we realised that there's some sort of filtering in place that prevents directly including files such as /etc/passwd. To bypass filter we use /./ prefix to path. This way it's possible to dump /etc/passwd. Example: http://{target_ip}/?page=/./etc/passwd

## Concept

This challenge introduces two bugs, one of which leads to solution: There's SSRF and LFI in page parameter. After trying multiple files, we realised that there's some sort of filtering in place that prevents directly including files such as /etc/passwd. To bypass filter we use /./ prefix to path. This way it's possible to dump /etc/passwd. Example: http://{target_ip}/?page=/./etc/passwd

## Objective

Reproduce the documented solution for Web 01 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon

## Tools

file

## Phases

### recon: Recon

This challenge introduces two bugs, one of which leads to solution: There's SSRF and LFI in page parameter. After trying multiple files, we realised that there's some sort of filtering in place that prevents directly including files such as /etc/passwd. To bypass filter we use /./ prefix to path. This way it's possible to dump /etc/passwd. Example: http://{target_ip}/?page=/./etc/passwd

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/whitehat-grandprix-2020/web01/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/web01/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
