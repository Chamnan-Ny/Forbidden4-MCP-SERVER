# Galaxians writeups website

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C4C1F198E0D0002`
> Repository: shiltemann/CTF-writeups-public
> Original path: website/README.md
> Source: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Writeups in the writeups folder, in a subfolder per event To create an empty writup with frontmatter etc: ./bin/create-writeup.sh Writeups will appear in alphabetical order of filename, so use a namingscheme like challenge1-title-of-challege.md, orso

## Concept

Writeups in the writeups folder, in a subfolder per event To create an empty writup with frontmatter etc: ./bin/create-writeup.sh Writeups will appear in alphabetical order of filename, so use a namingscheme like challenge1-title-of-challege.md, orso

## Objective

Reproduce the documented solution for Galaxians writeups website and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeups folder
- Adding event

## Tools

file

## Phases

### analysis: Writeups folder

The folder structure

Documented artifact:
writeups
├── EventTitle
│   ├── writeupfiles
│   │   ├── file1.py
│   │   ├── file2.txt
│   │   ├── file3.png
│   ├── index.md
│   ├── challenge1-title-of-chall.md
│   ├── challenge2-title-of-chall.md
│   ├── challenge3-title.md
├── AnotherEventTitle
│   ├── index.md
... ...

### analysis: Adding event

To add a new event, create a folder in writeups with the event name. Add an index.md file:

Documented artifact:
---
layout: ctf-event
title: Title of Event
date: 2042-04-02

difficulty: false  # optional, if an event doesnt have difficulty, hide it from table
points: false      # optional, if an event doesnt have difficulty, hide it from table

cover: hacky-easter.png # image in assets/img/, defaults to galaxians logo
---

Some description of the event

## Source

- Repository: `shiltemann/CTF-writeups-public`
- Path: `website/README.md`
- Commit: `df8ae292ab30edd4317e92bf268c28e7eba5632f`
- URL: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
