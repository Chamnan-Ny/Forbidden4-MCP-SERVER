# IceCTF-2016 : exposed-60

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0703729E0072F3D1`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/web/exposed-60/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/exposed-60/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

While NginX and PHP have their vulnerabilities, any experienced web developer can tell you that Git, when incorrectly secured, is an exploit waiting to happen. Chances are, this site's repository on GitHub is public. This is testable by running git clone http://exposed.vuln.icec.tf/.git. View the list of commits and use git diff for each commit to view the changes made. The commit added colors contains the following flag: <REDACTED_FLAG>

## Concept

While NginX and PHP have their vulnerabilities, any experienced web developer can tell you that Git, when incorrectly secured, is an exploit waiting to happen. Chances are, this site's repository on GitHub is public. This is testable by running git clone http://exposed.vuln.icec.tf/.git. View the list of commits and use git diff for each commit to view the changes made. The commit added colors contains the following flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for IceCTF-2016 : exposed-60 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

john, git

## Phases

### analysis: Writeup

While NginX and PHP have their vulnerabilities, any experienced web developer can tell you that Git, when incorrectly secured, is an exploit waiting to happen. Chances are, this site's repository on GitHub is public. This is testable by running git clone http://exposed.vuln.icec.tf/.git. View the list of commits and use git diff for each commit to view the changes made. The commit added colors contains the following flag: <REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/web/exposed-60/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/web/exposed-60/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
