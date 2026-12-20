# Bulma

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3DAFE2430E502B74`
> Repository: RPISEC/HackTheVote
> Original path: 2020/web/dotlocker/src/build/bulma-0.7.5/README.md
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2020/web/dotlocker/src/build/bulma-0.7.5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

Bulma is constantly in development! Try it out now:

## Concept

Bulma is constantly in development! Try it out now:

## Objective

Reproduce the documented solution for Bulma and recover the flag.

## Prerequisites

- Install: npm install bulma; yarn add bulma

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- NPM
- Yarn
- Bower
- Import

## Tools

python, file

## Phases

### analysis: NPM

or

```bash
npm install bulma
```

### analysis: Yarn

Perform the documented Yarn step.

```bash
yarn add bulma
```

### analysis: Bower

Perform the documented Bower step.

```bash
bower install bulma
```

### analysis: Import

After installation, you can import the CSS file into your project using this snippet:

```bash
import 'bulma/css/bulma.css'
```

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2020/web/dotlocker/src/build/bulma-0.7.5/README.md`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2020/web/dotlocker/src/build/bulma-0.7.5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
