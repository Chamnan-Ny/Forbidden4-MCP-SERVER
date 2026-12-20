# get flag 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5476AB053C84D6D`
> Repository: siunam321/CTF-Writeups
> Original path: Incognito-4.0/Web/get-flag-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Incognito-4.0/Web/get-flag-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for get flag 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Phases

### enumeration: Enumeration

Home page: So this challenge is almost the same as the "get flag 1" challenge, which is a SSRF localhost filter bypass. When we clicked the "Submit" button, it'll send a GET request to /getUrl, with parameter url: In "get flag 1", we used the following payload to bypass the localhost filter: However, it won't work in this challenge. Again, refer to HackTricks: After some trial and error, this bypass works: If I recall correctly, the [::] is the representation of IPv6's localhost. We got the flag

**Expected:** http://127.1:9001/flag.txt
...
http://[::]:9001/flag.txt

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Incognito-4.0/Web/get-flag-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Incognito-4.0/Web/get-flag-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
