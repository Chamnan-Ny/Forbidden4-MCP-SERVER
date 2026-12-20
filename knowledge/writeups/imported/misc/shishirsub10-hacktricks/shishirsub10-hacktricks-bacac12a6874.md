# NodeJS Express

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CE59922B51C3464`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-web/nodejs-express.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/nodejs-express.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The tool https://github.com/DigitalInterruption/cookie-monster is a utility for automating the testing and re-signing of Express.js cookie secrets.

## Concept

The tool https://github.com/DigitalInterruption/cookie-monster is a utility for automating the testing and re-signing of Express.js cookie secrets.

## Objective

Reproduce the documented solution for NodeJS Express and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Encode and sign a new cookie

## Phases

### analysis: Encode and sign a new cookie

iI you know the secret you can sign a the cookie.

```bash
cookie-monster -e -f new_cookie.json -k secret
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-web/nodejs-express.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-web/nodejs-express.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
