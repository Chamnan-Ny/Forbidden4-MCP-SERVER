# The Great Escape

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA789DDA2750FDD3`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/thegreatescape.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/thegreatescape.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Overall, probably one of the more fun rooms in recent times for me. SSRF into OS Command Injection into Git history crawling was special, port knocking and docker remote management plus a container escape was also cool. And even the initial enumeration, as frustrating as it was, *felt* more logical/puzzle-like than the normal dumb enumeration. All props to the creator.

## Concept

Overall, probably one of the more fun rooms in recent times for me. SSRF into OS Command Injection into Git history crawling was special, port knocking and docker remote management plus a container escape was also cool. And even the initial enumeration, as frustrating as it was, *felt* more logical/puzzle-like than the normal dumb enumeration. All props to the creator.

## Objective

Reproduce the documented solution for The Great Escape and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First steps with Recon

## Tools

nmap, gobuster, ffuf, dirb, burpsuite, curl, wget, netcat, file, hydra, git, docker

## Phases

### recon: First steps with Recon

1. enumeration revealed 22 and 80. version scanning took a *while*, which later I discovered was because that 22 port is running endlessh, a ssh tarpit. 2. on 80 was a photo website, abd basic enumeration revealed: it had two links, courses and admin, both of which redirected to a login page. there was a signup link that was disabled. requests to login went via a /api/login method. /api/ had nothing to see here. there were numerous webpacked javascript files: i found the message 'if you can see

**Expected:** revealed 22 and 80.

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/thegreatescape.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/thegreatescape.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
