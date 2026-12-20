# CSAW CTF 2014: hashes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45D33476015521B0`
> Repository: ctfs/write-ups-2014
> Original path: csaw-ctf-2014/hashes/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/hashes/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CSAW CTF 2014
**Difficulty:** 

## Description

The linked page uses an old version of the jQuery library (v1.6.1), which enables an XSS vulnerability when e.g. $('#' + userContent) is called (CVE-2011-4969). The page also contains this script: This makes it possible to inject arbitrary JavaScript simply by changing the hash in the URL. For example, # displays an alert box. The page also features a form that can be used to submit image URLs that will then be visited by a bot. Assuming the bot has special admin privileges on this website, and possibly an interesting cookie, let’s try submitting this URL: This redirects the bot to a page under our control, passing along the cookie value. The log script is a simple server-side script written

## Concept

The linked page uses an old version of the jQuery library (v1.6.1), which enables an XSS vulnerability when e.g. $('#' + userContent) is called (CVE-2011-4969). The page also contains this script: This makes it possible to inject arbitrary JavaScript simply by changing the hash in the URL. For example, # displays an alert box. The page also features a form that can be used to submit image URLs that will then be visited by a bot. Assuming the bot has special admin privileges on this website, and possibly an interesting cookie, let’s try submitting this URL: This redirects the bot to a page under our control, passing along the cookie value. The log script is a simple server-side script written

## Objective

Reproduce the documented solution for CSAW CTF 2014: hashes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

The linked page uses an old version of the jQuery library (v1.6.1), which enables an XSS vulnerability when e.g. $('#' + userContent) is called (CVE-2011-4969). The page also contains this script: This makes it possible to inject arbitrary JavaScript simply by changing the hash in the URL. For example, # displays an alert box. The page also features a form that can be used to submit image URLs that will then be visited by a bot. Assuming the bot has special admin privileges on this website, and

```js
$(window).bind( 'hashchange', function(e) {
  $('.image').hide()
  tag = window.location.hash
  $(tag).show()
});
tag = window.location.hash
$(tag).show()
```

### analysis: Write-up (command 2)

The linked page uses an old version of the jQuery library (v1.6.1), which enables an XSS vulnerability when e.g. $('#' + userContent) is called (CVE-2011-4969). The page also contains this script: This makes it possible to inject arbitrary JavaScript simply by changing the hash in the URL. For example, # displays an alert box. The page also features a form that can be used to submit image URLs that will then be visited by a bot. Assuming the bot has special admin privileges on this website, and

Documented artifact:
http://{target_ip}:7878/#

### analysis: Write-up (command 3)

The linked page uses an old version of the jQuery library (v1.6.1), which enables an XSS vulnerability when e.g. $('#' + userContent) is called (CVE-2011-4969). The page also contains this script: This makes it possible to inject arbitrary JavaScript simply by changing the hash in the URL. For example, # displays an alert box. The page also features a form that can be used to submit image URLs that will then be visited by a bot. Assuming the bot has special admin privileges on this website, and

Documented artifact:
win="<REDACTED_FLAG>"

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `csaw-ctf-2014/hashes/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/csaw-ctf-2014/hashes/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
