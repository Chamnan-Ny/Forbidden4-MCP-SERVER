# dev.corp 1/4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB8D09A530D3AC36`
> Repository: siunam321/CTF-Writeups
> Original path: HeroCTF-v5/Forensic/dev-corp-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Forensic/dev-corp-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

258 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

258 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for dev.corp 1/4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file, git

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: It's a webserver access log. In the company's infrastructure's diagram, we can see that it has a Gitlab service: Hmm... Let's search for git in the access.log: Right off the bat, we see something weird. Someone sent 4 requests to /shell and /.git. However, those requests response a 404 Not Found HTTP status. Let's move on! Then, I found the /.git requests again. But this time, it responses a 200 OK HTTP status. Also, there's a very sussy GET request in

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Forensic/dev-corp-1-4)-[2023.05.13|15:17:07(HKT)]
└> file access.log
access.log: ASCII text, with very long lines (455)
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Forensic/dev-corp-1-4)-[2023.05.13|15:17:09(HKT)]
└> wc -l access.log
1856 access.log
```

**Expected:** we see something weird.

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: It's a webserver access log. In the company's infrastructure's diagram, we can see that it has a Gitlab service: Hmm... Let's search for git in the access.log: Right off the bat, we see something weird. Someone sent 4 requests to /shell and /.git. However, those requests response a 404 Not Found HTTP status. Let's move on! Then, I found the /.git requests again. But this time, it responses a 200 OK HTTP status. Also, there's a very sussy GET request in

Documented artifact:
internalproxy.devcorp.local - - [02/May/2023:13:12:29 +0000] "GET //wp-admin/admin-ajax.php?action=duplicator_download&file=../../../../../../../../../etc/passwd HTTP/1.1" 200 2240 "-" "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:104.0) Gecko/20100101 Firefox/104.0"

**Expected:** we see something weird.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HeroCTF-v5/Forensic/dev-corp-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HeroCTF-v5/Forensic/dev-corp-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
