# Dev Admin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7BC00CDA7DFB3713`
> Repository: siunam321/CTF-Writeups
> Original path: GuidePoint-Security-Oct27-2022/Web/Dev-Admin/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/GuidePoint-Security-Oct27-2022/Web/Dev-Admin/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** GuidePoint Security Oct 27 2022
**Difficulty:** 

## Description

Overall difficulty for me: Very easy In this challenge, we can spawn a docker instance:

## Concept

Overall difficulty for me: Very easy In this challenge, we can spawn a docker instance:

## Objective

Reproduce the documented solution for Dev Admin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

docker

## Phases

### flag_recovery: Find the flag

Home page: The reason why it said Not Authorized!, is becase when we go to this page (index.php), it sets a cookie for us! We have a cookie is set, and the key name called dev_session! The %3D is URL encoded, let's decode that: It's a base64 encoded string! Let's decode that via base64 -d! Nice! What if we set the false value to true?? Will I become authorized? To do so, I'll reverse the above processes: (-n for no new line character) Edit the cookie: Then hard refresh the page: (Ctrl + Shift +

Documented artifact:
┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/Dev-Admin]
└─# echo "YWRtaW5pc3RyYXRvcjpmYWxzZQ==" | base64 -d
administrator:false

**Expected:** ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/Dev-Admin]
└─# echo -n "administrator:true" | base64          
YWRtaW5pc3RyYXRvcjp0cnVl

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `GuidePoint-Security-Oct27-2022/Web/Dev-Admin/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/GuidePoint-Security-Oct27-2022/Web/Dev-Admin/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
