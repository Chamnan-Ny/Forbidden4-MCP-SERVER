# strapi in

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA823203B61AB136`
> Repository: downunderctf/Challenges_2023_Public
> Original path: web/strapi-in/solve/README.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/strapi-in/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

Checking the dependencies you can see that strapi-plugin-email-designer is installed. Checking the Github issues, you can see me trying to get in contact with the developer (they have ghosted me since January...) In this issue, I clearly pointed out they copied and pasted the vulnerable email template code from Strapi which made the plugin vulnerable to RCE. In the vulnerability disclosure for Strapi you can grab the SSTI email template payload. Checking the provided source code, there is a custom API for sending emails from a template using the email designer plugin that can be accessed at /api/sendtestemail/:refId. Exact steps to solve: 1. Login in with the provided account and create a custom email template using the email designer plugin with the following payload. 2. Send a request to /api/sendtestemail/{refId} where {refId} is the template reference ID created in step 1.

## Concept

Checking the dependencies you can see that strapi-plugin-email-designer is installed. Checking the Github issues, you can see me trying to get in contact with the developer (they have ghosted me since January...) In this issue, I clearly pointed out they copied and pasted the vulnerable email template code from Strapi which made the plugin vulnerable to RCE. In the vulnerability disclosure for Strapi you can grab the SSTI email template payload. Checking the provided source code, there is a custom API for sending emails from a template using the email designer plugin that can be accessed at /api/sendtestemail/:refId. Exact steps to solve: 1. Login in with the provided account and create a custom email template using the email designer plugin with the following payload. 2. Send a request to /api/sendtestemail/{refId} where {refId} is the template reference ID created in step 1.

## Objective

Reproduce the documented solution for strapi in and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

wget, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
%=*/}]}).output }` %>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
%=*/}]}).output }` %>

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `web/strapi-in/solve/README.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/strapi-in/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
