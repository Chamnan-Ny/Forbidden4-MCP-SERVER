# h4x0rs.club part 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77B7BB58634CA765`
> Repository: l4wio/CTF-challenges-by-me
> Original path: 0ctf_quals-2018/h4x0rs.club/README.md
> Source: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/0ctf_quals-2018/h4x0rs.club/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 0 CTF Quals 2018
**Difficulty:** 

## Description

Upload exploit.html and alert.js to l4w.io for example. Create 2 users: blah1 && blah2 Root cause: There is DOM-XSS at client.js when setting title on badges function. CSP contains strict-dynamic, so you can just simply inject '>... To do it, take a look at the backend side, they will send a message to top not parent . so we can inject our evil iframe in the middle.

## Concept

Upload exploit.html and alert.js to l4w.io for example. Create 2 users: blah1 && blah2 Root cause: There is DOM-XSS at client.js when setting title on badges function. CSP contains strict-dynamic, so you can just simply inject '>... To do it, take a look at the backend side, they will send a message to top not parent . so we can inject our evil iframe in the middle.

## Objective

Reproduce the documented solution for h4x0rs.club part 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https://h4x0rs.club/game/
- blah1
- blah2

## Phases

### analysis: https://h4x0rs.club/game/

Upload exploit.html and alert.js to l4w.io for example. Create 2 users: blah1 && blah2 Root cause: There is DOM-XSS at client.js when setting title on badges function. CSP contains strict-dynamic, so you can just simply inject '>... To do it, take a look at the backend side, they will send a message to top not parent . so we can inject our evil iframe in the middle.

Documented artifact:
Get document .cookie of the administartor.

h4x0rs.club

backend_www got backup at /var/www/html.tar.gz

Hint: Get open-redirect first, lead admin to the w0rld!

### analysis: blah1

Set biography as the following:

Documented artifact:

### analysis: blah2

Set biography as the following: with a local src is allowed by XSS Auditor. So using open-redirect for 2 various reason. Then report blah2 user along with #report

Documented artifact:
' id=report-btn>

## Source

- Repository: `l4wio/CTF-challenges-by-me`
- Path: `0ctf_quals-2018/h4x0rs.club/README.md`
- Commit: `9513ec38a93b785b3ba765aff3d9b18023e83b1d`
- URL: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/0ctf_quals-2018/h4x0rs.club/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
