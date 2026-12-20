# GET aHEAD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7E44E7B6FF2DB07`
> Repository: siunam321/CTF-Writeups
> Original path: picoGym/Web-Exploitation/GET-aHEAD/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoGym/Web-Exploitation/GET-aHEAD/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this picoGym challenge, you'll learn: HTTP HEAD method! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this picoGym challenge, you'll learn: HTTP HEAD method! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for GET aHEAD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

curl, file

## Phases

### flag_recovery: Find the flag

Home page: View source page: In here, we see there are 2 forms, and they both sending a POST request to index.php. When we click those buttons, it'll change the background color to red or blue: Seems nothing right? In the challenge's title, it has a hint: HEAD HTTP method. The HTTP HEAD method requests the headers that would be returned if the HEAD request's URL was instead requested with the HTTP GET method. For example, if a URL might produce a large download, a HEAD request could read its Con

**Expected:** [...]

    

[...]

    

[...]
...
┌[siunam♥earth]-(~/ctf/picoGym/Web-Exploitation)-[2023.03.03|16:43:47(HKT)]
└> curl -I http://mercury.picoctf.net:15931/         
HTTP/1.1 200 OK
flag: <REDACTED_FLAG>
Content-type: text/html; charset=UTF-8

**Fallback:** When we click those buttons, it'll change the background color to red or blue: Seems nothing right? In the challenge's title, it has a hint: HEAD HTTP method.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoGym/Web-Exploitation/GET-aHEAD/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoGym/Web-Exploitation/GET-aHEAD/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
