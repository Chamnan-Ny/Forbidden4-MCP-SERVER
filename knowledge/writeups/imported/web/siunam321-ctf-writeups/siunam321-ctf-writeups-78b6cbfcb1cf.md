# Red Panda Search | Made with Spring Boot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3440B2248F90588D`
> Repository: siunam321/CTF-Writeups
> Original path: HackTheBox/RedPanda/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBox/RedPanda/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Red Panda Search | Made with Spring Boot.

## Concept

Public write-up for Red Panda Search | Made with Spring Boot.

## Objective

Reproduce the documented solution for Red Panda Search | Made with Spring Boot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

wget, socat, python, strings, file, exiftool, tcpdump

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** The `author` GET parameter may vulnerable to Local File Inclusion (LFI)?

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Nope.

Okay, let's take a step back. Maybe there is a command injection in `/search`??

**Input:**

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** **Output:**

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Ohh... There must be a filter filtering special characters. Let's test them all one by one.

**Banned:**

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** **Allowed:**

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** I'll write a simple python script to test the command injection:

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HackTheBox/RedPanda/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBox/RedPanda/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
