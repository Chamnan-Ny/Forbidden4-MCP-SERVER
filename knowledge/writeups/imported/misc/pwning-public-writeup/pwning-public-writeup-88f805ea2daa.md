# cg casino

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15BB65DEFB179A2C`
> Repository: pwning/public-writeup
> Original path: codegate2019/cg_casino/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/cg_casino/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Codegate 2019
**Difficulty:** 

## Description

We're given a Docker environment which runs a 64-bit Linux binary as a xinetd service. The docker image is fairly standard, and derived from Ubuntu 16.04. The one unusual thing is that the image is meant to be run through docker-compose, and the docker-compose.yml file specifies the following environment variables: environment: ERASER1=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

## Concept

We're given a Docker environment which runs a 64-bit Linux binary as a xinetd service. The docker image is fairly standard, and derived from Ubuntu 16.04. The one unusual thing is that the image is meant to be run through docker-compose, and the docker-compose.yml file specifies the following environment variables: environment: ERASER1=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

## Objective

Reproduce the documented solution for cg casino and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- cg_casino - Pwnable - Writeup by Robert Xiao (@nneonneo)
- Solution

## Tools

file, docker

## Phases

### analysis: cg_casino - Pwnable - Writeup by Robert Xiao (@nneonneo)

We're given a Docker environment which runs a 64-bit Linux binary as a xinetd service. The docker image is fairly standard, and derived from Ubuntu 16.04. The one unusual thing is that the image is meant to be run through docker-compose, and the docker-compose.yml file specifies the following environment variables: environment: ERASER1=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

### exploitation: Solution

We first built a tiny shared library that calls execve("/bin/sh") in an init function (tiny.so) by hand-editing a normally-compiled library, and further editing it to remove newlines (which would break the line reading function). This turned out to be somewhat annoying because we had only 3KB of environment space to work with. Our first stage (exploit2.py). uses the stack overflow to write the library to the environment variable area on the stack. We then ask to "merge" /proc/self/environ into a

**Expected:** gives us a nice shell.

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2019/cg_casino/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2019/cg_casino/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
