# Intermediate Nmap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F332260AC9EA67F`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Intermediate-Nmap/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Intermediate-Nmap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe Intermediate Nmap room, you can learn how to use nmap, netcat and ssh! Without further ado, let's dive in.

## Concept

Welcome to my another writeup! In this TryHackMe Intermediate Nmap room, you can learn how to use nmap, netcat and ssh! Without further ado, let's dive in.

## Objective

Reproduce the documented solution for Intermediate Nmap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Port 31337

## Tools

nmap, wget, netcat, python

## Phases

### analysis: Background

Can you combine your great nmap skills with other tools to log in to this machine? Difficulty: Easy Overall difficulty for me: Very easy Initial foothold: Very easy Privilege escalation: Very easy

**Expected:** You've learned some great nmap skills! Now can you combine that with other skills with netcat and protocols, to log in to this machine and find the flag? This VM MACHINE_IP is listening on a high port, and if you connect to it it may give you some information you can use to connect to a lower port commonly used for remote access!

### analysis: Port 31337

Found SSH credentials!

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Intermediate_Nmap]
└─# nc -nv $RHOSTS 31337
(UNKNOWN) [{target_ip}] 31337 (?) open
In case I forget - user:pass
ubuntu:{Redacted}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Intermediate-Nmap/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Intermediate-Nmap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
