---
id: challenge-dom-xss-in-innerhtml-sink-using-source-location-search-b54095
name: DOM XSS in innerHTML sink using source location.search
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in innerHTML sink using source location.search! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [dom xss in innerhtml sink using source location.search, xss, unknown, dom, innerhtml, sink, source, location.search]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-424c8e09fc9e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DOM XSS in innerHTML sink using source location.search

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-424c8e09fc9e.json` (`TECH-08F9DEFB26D0E941`)
**Source validation:** `imported`

## When to use

- DOM XSS in innerHTML sink using source location.search
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In the home page, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the JavaScript will do: query = URL's GET parameter search value If query is set, then call function doSearchQuery(query) Function doSearchQuery(query) will get the HTML content of element searchMessage, which is the tag To inject alert() JavaScript function, we first need to know that innerHTML sink(Dangerous JavaScript functio Documented artifact: 1 search results for ' test ' function doSearchQuery(query) { document.getElementById('searchMessage').innerHTML = query; } var query = (new URLSearchParams(window.location.search)).get('search'); if(query) { doSearchQuery(query); }

### 2. Exploitation (command 2)

Home page: In the home page, we can see there is a search box. Let's search something: As you can see, our input is reflected to the web page. View source page: In here, the JavaScript will do: query = URL's GET parameter search value If query is set, then call function doSearchQuery(query) Function doSearchQuery(query) will get the HTML content of element searchMessage, which is the tag To inject alert() JavaScript function, we first need to know that innerHTML sink(Dangerous JavaScript functio Documented artifact:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
