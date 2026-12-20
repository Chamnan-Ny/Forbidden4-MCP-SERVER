# APT42 - Part 1 (re, 288 pts, 22 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F27DEC6D8D2E859F`
> Repository: p4-team/ctf
> Original path: 2018-06-23-google-ctf/apt42-part1/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/apt42-part1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 2018 06 23 Google CTF
**Difficulty:** 

## Description

Public 2018 06 23 google ctf write-up for APT42 - Part 1 (re, 288 pts, 22 solves).

## Concept

Public 2018 06 23 google ctf write-up for APT42 - Part 1 (re, 288 pts, 22 solves).

## Objective

Reproduce the documented solution for APT42 - Part 1 (re, 288 pts, 22 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

nmap, python, pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** michal@vps266773:~$ nmap -Pn mlwr-part1.ctfcompetition.com

Starting Nmap 7.40 ( https://nmap.org ) at 2018-06-24 23:58 CEST

Completed Connect Scan at 00:02, 189.48s elapsed (1000 total ports)
Nmap scan report for mlwr-part1.ctfcompetition.com ({target_ip})
Host is up (0.012s latency).
rDNS record for {target_ip}: {target_ip}.bc.googleusercontent.com
Scanned at 2018-06-24 23:58:53 CEST for 189s
Not shown: 999 filtered ports
PORT     STATE SERVICE
4242/tcp open  vrml-multi-use

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
There are 2 functions where the chunk packing method is used. 

One looks like a back-connecting shell that accepts commands and returns the output.

The second one is a lot smaller with a `part1 flag` string passed to our chunk packing function at the beginning, let's try that maybe?

We're gonna implement our chunk communication using python with pwntools:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Let's run it?

That wasn't so bad!

## Source

- Repository: `p4-team/ctf`
- Path: `2018-06-23-google-ctf/apt42-part1/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/apt42-part1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
