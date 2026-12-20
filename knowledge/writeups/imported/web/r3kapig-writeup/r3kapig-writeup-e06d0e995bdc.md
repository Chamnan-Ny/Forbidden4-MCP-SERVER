# Usage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE57470E3CC2F169`
> Repository: r3kapig/writeup
> Original path: util/README.md
> Source: https://github.com/r3kapig/writeup/blob/619a9df412a98292627d4be46010065fe09f50b5/util/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Installation and Build requires python3 and nodejs 1. Install latest node and npm 2. Install latest python3. 3. Run ./install.sh

## Concept

Installation and Build requires python3 and nodejs 1. Install latest node and npm 2. Install latest python3. 3. Run ./install.sh

## Objective

Reproduce the documented solution for Usage and recover the flag.

## Prerequisites

- Install: npm install markdown-styles

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- markdown-to-html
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
cp -r r3kapig node_modules/markdown-styles/layouts/
```

### analysis: TOC

In order to generate table of contents correctly in Markdown, your input should like this:

**Expected:** # r3kapig CTF

[TOC]

## Web

### web 1

## Reverse

### reverse 1

## Source

- Repository: `r3kapig/writeup`
- Path: `util/README.md`
- Commit: `619a9df412a98292627d4be46010065fe09f50b5`
- URL: https://github.com/r3kapig/writeup/blob/619a9df412a98292627d4be46010065fe09f50b5/util/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
