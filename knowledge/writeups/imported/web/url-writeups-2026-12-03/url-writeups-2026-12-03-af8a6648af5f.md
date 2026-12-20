# Robots | Writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8692923B3F6C9554`
> Repository: url-writeups-2026-12-03
> Original path: 12-Robots-Writeups.md
> Source: https://0xb0b.gitbook.io/writeups/tryhackme/2025/robots
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

We start with an Nmap scan and find three open ports. On port 22 we have SSH and on port 80 and 9000 we have web servers. We get the robots.txt entries directly from the default script scan. We have some interesting directories from the robots.txt: We visit the index page of the site on port 80, but only get a Forbidden. On port 9000 we only have the Apache2 default page in front of us. We visit the directories of the robots txt, but we only get a login page on the path /harm/to/self. For the others we also only get a Forbidden. We visit the login page and see that it is a PHP page. Unfortunately, the login does not provide any feedback, for example to enumerate usernames. We use gobuster to

## Concept

We start with an Nmap scan and find three open ports. On port 22 we have SSH and on port 80 and 9000 we have web servers. We get the robots.txt entries directly from the default script scan. We have some interesting directories from the robots.txt: We visit the index page of the site on port 80, but only get a Forbidden. On port 9000 we only have the Apache2 default page in front of us. We visit the directories of the robots txt, but we only get a login page on the path /harm/to/self. For the others we also only get a Forbidden. We visit the login page and see that it is a PHP page. Unfortunately, the login does not provide any feedback, for example to enumerate usernames. We use gobuster to

## Objective

Reproduce the documented solution for Robots | Writeups and recover the flag.

## Prerequisites

- For the subsequent phases, we use ligolo to relay traffic between the docker container and our attacker machine to make the internal and external services of the docker container accessible from the container to our attacker machine. Ligolo-ng is a _simple_ , _lightweight_ and _fast_ tool that allows pentesters to establish tunnels from a reverse TCP/TLS connection using a tun interface (without t

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- Reconstruct Credentials

## Tools

nmap, gobuster, ffuf, curl, python, file, cyberchef, docker

## Phases

### recon: Recon

We start with an Nmap scan and find three open ports. On port 22 we have SSH and on port 80 and 9000 we have web servers. We get the robots.txt entries directly from the default script scan. We have some interesting directories from the robots.txt: We visit the index page of the site on port 80, but only get a Forbidden. On port 9000 we only have the Apache2 default page in front of us. We visit the directories of the robots txt, but we only get a login page on the path /harm/to/self. For the ot

**Expected:** reveals the PHP info page.

### recon: Reconstruct Credentials

Since we know how the initial passwords are composed [md5(username+ddmm)], we can write a script that generates all passwords for us and compares their hashes with the one found. This way we get to the original string and the hash of the original string which is the password. We execute our script, provide username and found hash, and we got a hit. We are able to log in via SSH as rigskard using the hash of the combined string. But we won't find the user.txt in the home directory of the user.

## Source

- Repository: `url-writeups-2026-12-03`
- Path: `12-Robots-Writeups.md`
- Commit: `e634073b3a05dec41df39b3eb95fd4019c366405`
- URL: https://0xb0b.gitbook.io/writeups/tryhackme/2025/robots

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
