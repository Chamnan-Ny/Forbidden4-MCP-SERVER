# SSRF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3C1F289290E0A36`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: SSRF.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/SSRF.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Room Brief In this room, you'll learn what an SSRF is, what kind of impact they can have, you'll view some example SSRF attacks, how you can discover SSRF vulnerabilities, how to circumvent input rules and then we have a practice for you against with to try your newfound skills. What is an SSRF? SSRF stands for Server-Side Request Forgery. It's a vulnerability that allows a malicious user to cause the webserver to make an additional or edited HTTP request to the resource of the attacker's choosing. Types of SSRF There are two types of SSRF vulnerability; the first is a regular SSRF where data is returned to the attacker's screen. The second is a Blind SSRF vulnerability where an SSRF occurs,

## Concept

Room Brief In this room, you'll learn what an SSRF is, what kind of impact they can have, you'll view some example SSRF attacks, how you can discover SSRF vulnerabilities, how to circumvent input rules and then we have a practice for you against with to try your newfound skills. What is an SSRF? SSRF stands for Server-Side Request Forgery. It's a vulnerability that allows a malicious user to cause the webserver to make an additional or edited HTTP request to the resource of the attacker's choosing. Types of SSRF There are two types of SSRF vulnerability; the first is a regular SSRF where data is returned to the attacker's screen. The second is a Blind SSRF vulnerability where an SSRF occurs,

## Objective

Reproduce the documented solution for SSRF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SSRF Examples
- SSRF Examples (command 2)

## Tools

burpsuite, file

## Phases

### analysis: SSRF Examples

Click the View Site button, which will take you through some common SSRF examples, how to exploit them and even a simulation to see if you can take advantage of an SSRF vulnerability using what you've learnt. Instructions The below example shows how the attacker can have complete control over the page requested by the webserver. The Expected Request is what the website.thm server is expecting to receive, with the section in red being the URL that the website will fetch for the information. The a

Documented artifact:
https://website.thm/item/2?server=server.website.thm/flag?id=9

404 Not Found
nginx 1.18
Server Requesting: https://server.website.thm/flag?id=9.website.thm/api/item?id=2

**Expected:** shows how the attacker can have complete control over the page requested by the webserver.

### analysis: SSRF Examples (command 2)

Click the View Site button, which will take you through some common SSRF examples, how to exploit them and even a simulation to see if you can take advantage of an SSRF vulnerability using what you've learnt. Instructions The below example shows how the attacker can have complete control over the page requested by the webserver. The Expected Request is what the website.thm server is expecting to receive, with the section in red being the URL that the website will fetch for the information. The a

Documented artifact:
https://website.thm/item/2?server=server.website.thm/flag?id=9&x

Flag ID: 9 Found!
<REDACTED_FLAG>
Server Requesting: https://server.website.thm/flag?id=9&x.website.thm/api/item?id=2

**Expected:** shows how the attacker can have complete control over the page requested by the webserver.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `SSRF.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/SSRF.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
