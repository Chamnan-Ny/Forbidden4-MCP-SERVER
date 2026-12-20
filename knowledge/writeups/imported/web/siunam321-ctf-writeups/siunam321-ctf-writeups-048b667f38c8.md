# where are the robots

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A1F3FD6C14E29955`
> Repository: siunam321/CTF-Writeups
> Original path: picoGym/Web-Exploitation/where-are-the-robots/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoGym/Web-Exploitation/where-are-the-robots/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this picoGym challenge, you'll learn: Reading web crawler file (robots.txt)! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this picoGym challenge, you'll learn: Reading web crawler file (robots.txt)! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for where are the robots and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)

## Tools

curl, file

## Phases

### enumeration: Enumeration

Home page: Pretty empty. In the challenge's title and the home page, it's referring to a file called robots.txt, which is a file for web crawler (an Internet bot that systematically browses the World Wide Web). Let's try to read that file: As you can see, it's disallowing web crawler (not us) to view /8028f.html. Let's go there! We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/picoGym/Web-Exploitation)-[2023.03.03|18:14:29(HKT)]
└> curl https://jupiter.challenges.picoctf.org/problem/60915/robots.txt
User-agent: *
Disallow: /8028f.html
```

### enumeration: Enumeration (command 2)

Home page: Pretty empty. In the challenge's title and the home page, it's referring to a file called robots.txt, which is a file for web crawler (an Internet bot that systematically browses the World Wide Web). Let's try to read that file: As you can see, it's disallowing web crawler (not us) to view /8028f.html. Let's go there! We found the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/picoGym/Web-Exploitation)-[2023.03.03|18:25:41(HKT)]
└> curl -s https://jupiter.challenges.picoctf.org/problem/60915/8028f.html | html2text

Guess you found the robots
<REDACTED_FLAG>
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoGym/Web-Exploitation/where-are-the-robots/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoGym/Web-Exploitation/where-are-the-robots/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
