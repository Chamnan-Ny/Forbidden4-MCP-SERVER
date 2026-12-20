# fancy-alive-monitoring

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5866074F5AC6693`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Web Exploitation/fancy-alive-monitoring/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Web%20Exploitation/fancy-alive-monitoring/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

One of my school mate developed an alive monitoring tool. Can you get a flag from http://2018shell1.picoctf.com:31070 (link)?

## Concept

One of my school mate developed an alive monitoring tool. Can you get a flag from http://2018shell1.picoctf.com:31070 (link)?

## Objective

Reproduce the documented solution for fancy-alive-monitoring and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python

## Phases

### exploitation: Solution

Looking at the php source code, we can see that the regex on the server side is missing a _$_ at the back. This means that we can append any shell command after the IP Address. There's also client side Javascript, but we can circumvent it using Python. All we have to do is to append a listener using netcat and get the flag. In this case, I set the port to 54433. Pipe the command cat *flag* to receive the flag. Exploit: {target_ip}; cat *flag* | nc -lp 54433. _8.8.8.8_ is used because that's the IP o

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Web Exploitation/fancy-alive-monitoring/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Web%20Exploitation/fancy-alive-monitoring/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
