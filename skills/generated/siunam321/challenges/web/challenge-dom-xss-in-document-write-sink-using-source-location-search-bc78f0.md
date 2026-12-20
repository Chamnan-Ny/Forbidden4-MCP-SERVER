---
id: challenge-dom-xss-in-document-write-sink-using-source-location-search-bc78f0
name: DOM XSS in document.write sink using source location.search
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: DOM XSS in document.write sink using source location.search! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [dom xss in document.write sink using source location.search, xss, unknown, dom, document.write, sink, source, location.search]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-dd07220c49f6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DOM XSS in document.write sink using source location.search

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-dd07220c49f6.json` (`TECH-ED2B7E9E32AE47E1`)
**Source validation:** `imported`

## When to use

- DOM XSS in document.write sink using source location.search
- xss
- Unknown

## Steps

### 1. Exploitation

Home page: In here, we can see there is a search box. Let's search something: As you can see, we can clicked the Search button, it'll send a GET request to /, with parameter search, and that parameter value is reflected to the web page. Also, in the view souce page, we can see that it's using JavaScript to implement the reflected search text: When function trackSearch(query) is called, it'll: Write an tag to the page query = a new object that searches GET parameter search Armed with above inform Documented artifact: Search function trackSearch(query) { document.write(''); } var query = (new URLSearchParams(window.location.search)).get('search'); if(query) { trackSearch(query); }

### 2. Exploitation (command 2)

Home page: In here, we can see there is a search box. Let's search something: As you can see, we can clicked the Search button, it'll send a GET request to /, with parameter search, and that parameter value is reflected to the web page. Also, in the view souce page, we can see that it's using JavaScript to implement the reflected search text: When function trackSearch(query) is called, it'll: Write an tag to the page query = a new object that searches GET parameter search Armed with above inform Documented artifact: '">document.write("alert(document.domain)");

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
