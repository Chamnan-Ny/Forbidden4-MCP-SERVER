# API Key and Token Leaks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30E91D0B2F453AF1`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: API Key Leaks/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/API%20Key%20Leaks/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Tools Methodology Common Causes of Leaks Validate The API Key Reducing The Attack Surface References

## Concept

Tools Methodology Common Causes of Leaks Validate The API Key Reducing The Attack Surface References

## Objective

Reproduce the documented solution for API Key and Token Leaks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Validate The API Key
- Reducing The Attack Surface

## Tools

burpsuite, curl, file, docker

## Phases

### analysis: Validate The API Key

If assistance is needed in identifying the service that generated the token, mazen160/secrets-patterns-db can be consulted. It is the largest open-source database for detecting secrets, API keys, passwords, tokens, and more. This database contains regex patterns for various secrets. Use streaak/keyhacks or read the documentation of the service to find a quick way to verify the validity of an API key. Example: Telegram Bot API Token curl https://api.telegram.org/bot/getMe

Documented artifact:
patterns:
  - pattern:
      name: AWS API Gateway
      regex: '[0-9a-z]+.execute-api.[0-9a-z._-]+.amazonaws.com'
      confidence: low
  - pattern:
      name: AWS API Key
      regex: AKIA[0-9A-Z]{16}
      confidence: high

### exploitation: Reducing The Attack Surface

Check the existence of a private key or AWS credentials before committing your changes in a GitHub repository. Add these lines to your .pre-commit-config.yaml file.

Documented artifact:
-   repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v3.2.0
    hooks:
    -   id: detect-aws-credentials
    -   id: detect-private-key

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `API Key Leaks/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/API%20Key%20Leaks/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
