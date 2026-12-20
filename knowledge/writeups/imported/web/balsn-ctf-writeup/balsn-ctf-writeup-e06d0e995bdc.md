# util

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6362812407D6BDB6`
> Repository: balsn/ctf_writeup
> Original path: util/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/util/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Generate table of contents in Markdown. Install: Python 3.6 is required.

## Concept

Generate table of contents in Markdown. Install: Python 3.6 is required.

## Objective

Reproduce the documented solution for util and recover the flag.

## Prerequisites

- Install: npm install markdown-styles

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- markdown-to-html
- Manually
- TOC

## Tools

python, git

## Phases

### analysis: markdown-to-html

Render Markdown to stunning responsive web page with LaTeX support.

```bash
cd markdown-to-html
# Install Markdown to static HTML generator (https://github.com/mixu/markdown-styles)
npm install markdown-styles
# Install customized layout
cp -r balsn node_modules/markdown-styles/layouts/
```

### analysis: Manually

Make sure your working directory is the root of Git repository.

```bash
mkdir YYYYMMDD-ctfname
cp your-ctf-writeup.md YYYYMMDD-ctfname/README.md
./util/markdown-to-html/node_modules/markdown-styles/bin/generate-md --layout balsn --input YYYYMMDD-ctfname/README.md --output YYYYMMDD-ctfname
mv YYYYMMDD-ctfname/README.html YYYYMMDD-ctfname/index.html
./util/markdown-to-html/gen-sidebar.py YYYYMMDD-ctfname/index.html

./util/markdown-toc-generator/gen-toc.py YYYYMMDD-ctfname/README.md
```

### analysis: TOC

In order to generate table of contents correctly in Markdown, your input should like this:

**Expected:** # Balsn CTF

[TOC]

## Web

### web 1

## Reverse

### reverse 1

## Source

- Repository: `balsn/ctf_writeup`
- Path: `util/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/util/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
