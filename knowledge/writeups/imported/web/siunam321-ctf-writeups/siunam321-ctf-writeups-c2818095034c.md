# Insecure direct object references

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C01B719935F13EBE`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-9/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-9/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Insecure direct object references! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Insecure direct object references! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Insecure direct object references and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Home page: In here, we can see there is a Live chat link: Hmm... Let's send something and intercept the request in Burp Suite: Nothing weird. How about the View transcript button? It's sending a POST request to /download-transcript with the transcript data. Let's forward that request. Then, we'll see this request, which is very interesting: It's sending a GET request to /download-transcript/4.txt! Hmm... What if I change the 4.txt to 1.txt? Or 2.txt, and so on? To do so, I'll send that GET reque

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-9/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-9/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
