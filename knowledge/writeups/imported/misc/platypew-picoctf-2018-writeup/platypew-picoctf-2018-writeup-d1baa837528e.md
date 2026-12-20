# pipe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-597C56ADA393BF77`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: General Skills/pipe/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/pipe/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

During your adventure, you will likely encounter a situation where you need to process data that you receive over the network rather than through a file. Can you find a way to save the output from this program and search for the flag? Connect with 2018shell1.picoctf.com 48696.

## Concept

During your adventure, you will likely encounter a situation where you need to process data that you receive over the network rather than through a file. Can you find a way to save the output from this program and search for the flag? Connect with 2018shell1.picoctf.com 48696.

## Objective

Reproduce the documented solution for pipe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, file

## Phases

### exploitation: Solution

The _pipe_ or the | passes standard output into standard input. Connect to the service and pipe output to _grep_ Do nc 2018shell1.picoctf.com 48696 | grep pico to get flag.

**Expected:** output into standard input.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `General Skills/pipe/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/General%20Skills/pipe/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
