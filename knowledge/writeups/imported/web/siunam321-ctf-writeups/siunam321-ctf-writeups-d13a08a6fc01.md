# get flag 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE21BB477C152C24`
> Repository: siunam321/CTF-Writeups
> Original path: Incognito-4.0/Web/get-flag-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Incognito-4.0/Web/get-flag-1/README.md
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

Reproduce the documented solution for get flag 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Exploitation

## Phases

### enumeration: Enumeration

Home page: View source page: As you can see, it's a simple HTML form. When we clicked the "Submit" button, it'll send a GET request to /getUrl, with parameter url. Let's try to send something: In here, our supplied URL is reflected to the web page!

**Expected:** [...]
URL Form

    
        Enter URL:
        
    
    Submit

[...]

### exploitation: Exploitation

Armed with above information, it seems like it may be vulnerable to SSRF (Server-Side Request Forgery)! Which means we can try to reach internal services! Umm... What?? It should reach to the internal service on port 9001... Maybe there are some filters?? If so, we can try to bypass that. According to HackTricks, we can use the following payload to bypass it: After some trial and error, this payload works! This payload 127.1 is the same as 127.0.0.1, which is localhost. Nice! We got the flag! Fl

**Expected:** http://127.1:9001/flag.txt

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Incognito-4.0/Web/get-flag-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Incognito-4.0/Web/get-flag-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
