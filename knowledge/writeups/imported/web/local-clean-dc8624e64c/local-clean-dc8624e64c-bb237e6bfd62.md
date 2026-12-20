# jina 09 nashra432 royal router tryhackme challenge walkthrough b52024847430

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DC934ED8E1EADC4`
> Repository: local/clean-dc8624e64c
> Original path: jina_09_nashra432-royal-router-tryhackme-challenge-walkthrough-b52024847430.md
> Source: 
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Title: Royal Router | TryHackMe Challenge Walkthrough 💀 URL Source: https://medium.com/@nashra432/royal-router-tryhackme-challenge-walkthrough-b52024847430 Published Time: 2025-10-22T12:59:38Z Markdown Content: https://medium.com/@nashra432?source=post_page---byline--b52024847430------------------------------------------ 3 min read Oct 22, 2025

## Concept

Title: Royal Router | TryHackMe Challenge Walkthrough 💀 URL Source: https://medium.com/@nashra432/royal-router-tryhackme-challenge-walkthrough-b52024847430 Published Time: 2025-10-22T12:59:38Z Markdown Content: https://medium.com/@nashra432?source=post_page---byline--b52024847430------------------------------------------ 3 min read Oct 22, 2025

## Objective

Reproduce the documented solution for jina 09 nashra432 royal router tryhackme challenge walkthrough b52024847430 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Exploitation

## Tools

nmap, burpsuite, wget, python

## Phases

### recon: Reconnaissance

nmap nmap -sC -sV {target_ip} Starting Nmap 7.95 ( . Nmap done: 1 IP address (1 host up) scanned in 74.59 seconds The above scan shows the port 80 Press enter or click to view image in full size We are in the router webpage Most of the time we can login without password — Here also password is blank. Press enter or click to view image in full size Target: D-Link DIR-615 C2, Firmware 3.03WW

**Expected:** shows the port 80 Press enter or click to view image in full size We are in the router webpage Most of the time we can login without password — Here also password is blank.

### exploitation: Exploitation

I did some research dir-615 vulnerabilities I have found an amazing article Press enter or click to view image in full size Here the article explains there are possible Command Injection on endpoint do_wps.asp (set_sta_enrollee_pin.cgi) at parameter set_sta_enrollee_pin Turn on the burp suite

## Source

- Repository: `local/clean-dc8624e64c`
- Path: `jina_09_nashra432-royal-router-tryhackme-challenge-walkthrough-b52024847430.md`
- Commit: ``
- URL: 

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
