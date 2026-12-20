# I Wont Let You Down (misc, 1414 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E032556E80CC35D`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_huntress_ct/misc_i_wont_let_you_down/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/misc_i_wont_let_you_down/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 Huntress Ct
**Difficulty:** 

## Description

Go to the linked website and it's a rick roll. Use nmap on the ip address to get the open ports. Tried to ssh into the site but got a warning that shh is off limits. Used netcat to access the site nc {target_ip} 8888. Get rick rolled again but with the flag at the end.

## Concept

Go to the linked website and it's a rick roll. Use nmap on the ip address to get the open ports. Tried to ssh into the site but got a warning that shh is off limits. Used netcat to access the site nc {target_ip} 8888. Get rick rolled again but with the flag at the end.

## Objective

Reproduce the documented solution for I Wont Let You Down (misc, 1414 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

nmap, netcat

## Phases

### exploitation: Solution

Go to the linked website and it's a rick roll. Use nmap on the ip address to get the open ports. Tried to ssh into the site but got a warning that shh is off limits. Used netcat to access the site nc {target_ip} 8888. Get rick rolled again but with the flag at the end.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_huntress_ct/misc_i_wont_let_you_down/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/misc_i_wont_let_you_down/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
