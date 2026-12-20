# Web and DNS OSINT - Cross-Challenge Container IP Reuse (RITSEC 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2AA224E1F2990CF5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#cross-challenge-container-ip-reuse-ritsec-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

In Docker-hosted CTF infrastructures, all challenges in the same subnet often share an internal IP range. Leak the container's REMOTE_ADDR or routing table from one challenge (typically via a command-injection or SSRF), then apply that leaked IP to any other challenge that gates on REMOTE_ADDR hashes, X-Forwarded-For checks, or MD5(IP)-based upload paths.

## Concept

Apply the documented Cross-Challenge Container IP Reuse (RITSEC 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Cross-Challenge Container IP Reuse (RITSEC 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- In Docker-hosted CTF infrastructures, all challenges in the same subnet often share an internal IP range. Leak the container's REMOTE_ADDR or routing table from one challenge (typi
- Cross-Challenge Container IP Reuse (RITSEC 2018)

## Tools

docker

## Phases

### analysis: Recognize Cross-Challenge Container IP Reuse (RITSEC 2018)

In Docker-hosted CTF infrastructures, all challenges in the same subnet often share an internal IP range. Leak the container's REMOTE_ADDR or routing table from one challenge (typically via a command-injection or SSRF), then apply that leaked IP to any other challenge that gates on REMOTE_ADDR hashes, X-Forwarded-For checks, or MD5(IP)-based upload paths.

### exploitation: Cross-Challenge Container IP Reuse (RITSEC 2018)

Apply the documented cross-challenge container ip reuse (ritsec 2018) technique with challenge-specific parameters and inspect the result.

**Expected:** # Challenge A leaks REMOTE_ADDR = {target_ip}
# Challenge B expects upload at /uploads/md5({target_ip})/md5(time()).ext

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#cross-challenge-container-ip-reuse-ritsec-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
