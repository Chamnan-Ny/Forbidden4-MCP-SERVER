# protoTYPE:v2 - sanityXSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-892AD3496FE6771D`
> Repository: siunam321/CTF-Writeups
> Original path: HKCERT-CTF-2022/Web/protoTYPEv2-sanityXSS/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2022/Web/protoTYPEv2-sanityXSS/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** HKCERT CTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★ Challenge difficulty: ★★☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★ Challenge difficulty: ★★☆☆☆

## Objective

Reproduce the documented solution for protoTYPE:v2 - sanityXSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

file

## Phases

### flag_recovery: Find the flag

In the home page, we can Edit the album, and report abuse! Edit: We're allow to edit the URL! Which very likely can be abused to XSS (Cross-Site Scripting)! Report Abuse: In here, we can send an abuse ticket, and an admin will inspect that! Let's use Webhook.site to capture the admin requests! Then send an abuse ticket: We received a GET request! User-Agent: Hmm... The referer looks sussy: http://prototype:3000/ It's local, maybe it's vulnerable to SSRF (Server-Side Request Forgery)? However, I

Documented artifact:

**Expected:** Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HKCERT-CTF-2022/Web/protoTYPEv2-sanityXSS/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2022/Web/protoTYPEv2-sanityXSS/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
