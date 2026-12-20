# Getting started with Strapi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E1D701A59ACEF5D`
> Repository: downunderctf/Challenges_2023_Public
> Original path: web/strapi-in/publish/strapi-in/README.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/strapi-in/publish/strapi-in/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

Start your Strapi application with autoReload enabled. Learn more

## Concept

Start your Strapi application with autoReload enabled. Learn more

## Objective

Reproduce the documented solution for Getting started with Strapi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- develop
- start
- build

## Phases

### analysis: `develop`

Start your Strapi application with autoReload enabled. Learn more

```bash
npm run develop
# or
yarn develop
```

### analysis: `start`

Start your Strapi application with autoReload disabled. Learn more

```bash
npm run start
# or
yarn start
```

### analysis: `build`

Build your admin panel. Learn more

```bash
npm run build
# or
yarn build
```

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `web/strapi-in/publish/strapi-in/README.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/strapi-in/publish/strapi-in/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
