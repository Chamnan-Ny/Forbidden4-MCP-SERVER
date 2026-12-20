# Subversion

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE34E3E730076EC3`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Insecure Source Code Management/Subversion.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Insecure%20Source%20Code%20Management/Subversion.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

anantshri/svn-extractor - Simple script to extract all web resources by means of .SVN folder exposed over network. python svn-extractor.py --url "url with .svn available"

## Concept

anantshri/svn-extractor - Simple script to extract all web resources by means of .SVN folder exposed over network. python svn-extractor.py --url "url with .svn available"

## Objective

Reproduce the documented solution for Subversion and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Methodology

## Tools

curl, python, file

## Phases

### analysis: Methodology

1. Download the svn database from http://server/path_to_vulnerable_site/.svn/wc.db INSERT INTO "NODES" VALUES(1,'trunk/test.txt',0,'trunk',1,'trunk/test.txt',2,'normal',NULL,NULL,'file',X'2829',NULL,'$sha1$945a60e68acc693fcb74abadb588aac1a9135f62',NULL,2,1456056344886288,'bl4de',38,1456056261000000,NULL,NULL); 2. Download interesting files remove $sha1$ prefix add .svn-base postfix use first byte from hash as a subdirectory of the pristine/ directory (94 in this case) create complete path, which

```bash
curl http://blog.domain.com/.svn/text-base/wp-config.php.svn-base
```

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Insecure Source Code Management/Subversion.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Insecure%20Source%20Code%20Management/Subversion.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
