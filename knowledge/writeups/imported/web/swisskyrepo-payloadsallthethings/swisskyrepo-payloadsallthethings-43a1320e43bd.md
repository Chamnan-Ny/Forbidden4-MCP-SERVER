# HTTP Parameter Pollution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9B23E005C1B3505F`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: HTTP Parameter Pollution/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/HTTP%20Parameter%20Pollution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Tools Methodology Parameter Pollution Table Parameter Pollution Payloads References

## Concept

Tools Methodology Parameter Pollution Table Parameter Pollution Payloads References

## Objective

Reproduce the documented solution for HTTP Parameter Pollution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Methodology

## Tools

burpsuite, python

## Phases

### analysis: Methodology

HTTP Parameter Pollution (HPP) is a web security vulnerability where an attacker injects multiple instances of the same HTTP parameter into a request. The server's behavior when processing duplicate parameters can vary, potentially leading to unexpected or exploitable behavior. HPP can target two levels: Client-Side HPP: Exploits JavaScript code running on the client (browser). Server-Side HPP: Exploits how the server processes multiple parameters with the same name. Examples:

```bash
/app?debug=false&debug=true
/transfer?amount=1&amount=5000
```

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `HTTP Parameter Pollution/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/HTTP%20Parameter%20Pollution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
