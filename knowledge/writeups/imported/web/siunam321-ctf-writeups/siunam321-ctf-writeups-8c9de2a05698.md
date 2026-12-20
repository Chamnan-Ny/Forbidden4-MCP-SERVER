# Host header authentication bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-19AC63ABD19D95A0`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/HTTP-Host-Header-Attacks/HTTP-Host-Header-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Host-Header-Attacks/HTTP-Host-Header-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Host header authentication bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Host header authentication bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Host header authentication bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Home page: Let's go to the admin panel(/admin): it's only available to local users. In the lab's background, it said: This lab makes an assumption about the privilege level of the user based on the HTTP Host header. Hmm... What if I intercept the GET request to /admin, and then modify the Host header to localhost? Let's forward that request: Oh! I can access to the admin panel! Let's delete user carlos! Nice!

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/HTTP-Host-Header-Attacks/HTTP-Host-Header-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/HTTP-Host-Header-Attacks/HTTP-Host-Header-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
