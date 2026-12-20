# EKOPARTY CTF 2016 : mr-robot-25

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9AF5D0CE118D1329`
> Repository: ctfs/write-ups-2016
> Original path: ekoparty-ctf-2016/web/mr-robot-25/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/ekoparty-ctf-2016/web/mr-robot-25/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ekoparty CTF 2016
**Difficulty:** 

## Description

The two biggest clues in this challenge are the title and the description. If you were to search around about robots, web, and disallow, you should come across information regarding a domain's robots.txt file. You can read more about it here but generally it's a file stored in the root of most domains that search engines (like Google) read before crawling (adding pages from that to search result collections) the website. This file instructs the search engine what it can crawl. If you go to https://ctf.ekoparty.org/robots.txt you will be show the following raw text: If you then go to that link https://ctf.ekoparty.org/static/wIMti7Z27b.txt you will find the flag: <REDACTED_FLAG>

## Concept

The two biggest clues in this challenge are the title and the description. If you were to search around about robots, web, and disallow, you should come across information regarding a domain's robots.txt file. You can read more about it here but generally it's a file stored in the root of most domains that search engines (like Google) read before crawling (adding pages from that to search result collections) the website. This file instructs the search engine what it can crawl. If you go to https://ctf.ekoparty.org/robots.txt you will be show the following raw text: If you then go to that link https://ctf.ekoparty.org/static/wIMti7Z27b.txt you will find the flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for EKOPARTY CTF 2016 : mr-robot-25 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

The two biggest clues in this challenge are the title and the description. If you were to search around about robots, web, and disallow, you should come across information regarding a domain's robots.txt file. You can read more about it here but generally it's a file stored in the root of most domains that search engines (like Google) read before crawling (adding pages from that to search result collections) the website. This file instructs the search engine what it can crawl. If you go to https

**Expected:** User-agent: *
Disallow: /static/wIMti7Z27b.txt

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `ekoparty-ctf-2016/web/mr-robot-25/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/ekoparty-ctf-2016/web/mr-robot-25/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
