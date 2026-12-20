# Dependency Confusion

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC761C674AC50D20`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/dependency-confusion.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/dependency-confusion.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

In summary, a dependency confusion vulnerability occurs when a project is using a library with a misspelled name, inexistent or with an unspecified version and the used dependency repository allows to gather updated versions from public repositories. Misspelled: Import reqests instead of requests Inexistent: Import company-logging, an internal library which no longer exists Unspecified version: Import an internal existent company-requests library , but the repo check public repos to see if there are greater versions.

## Concept

In summary, a dependency confusion vulnerability occurs when a project is using a library with a misspelled name, inexistent or with an unspecified version and the used dependency repository allows to gather updated versions from public repositories. Misspelled: Import reqests instead of requests Inexistent: Import company-logging, an internal library which no longer exists Unspecified version: Import an internal existent company-requests library , but the repo check public repos to see if there are greater versions.

## Objective

Reproduce the documented solution for Dependency Confusion and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

python

## Phases

### exploitation: Exploitation

{% hint style="warning" %} In all cases the attacker just need to publish a malicious package with name of libraries used by the victim company. {% endhint %}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/dependency-confusion.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/dependency-confusion.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
