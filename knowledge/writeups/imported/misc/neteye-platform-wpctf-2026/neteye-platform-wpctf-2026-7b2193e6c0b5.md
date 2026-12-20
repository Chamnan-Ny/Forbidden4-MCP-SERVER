# Art Gallery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97FB2D18085982AF`
> Repository: neteye-platform/wpctf-2026
> Original path: challenges/misc/medium/art-gallery/writeup.md
> Source: https://github.com/neteye-platform/wpctf-2026/blob/6967e181b3f1ad3fe2dc382e8fadfc03006566c6/challenges/misc/medium/art-gallery/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Wpctf 2026
**Difficulty:** 

## Description

The player will access the web page described in the challenge text. They can create an account and try out the image generation. Trying out the parameters to see how it affects image generation timings. During that time, the user will also notice that a user named admin_bot logs in once a minute, which can already give a skilled player an idea what the exploit could be. Inspecting the network headers will also show the user that the webserver used is civetweb-1.16 a web framework for C and C++. Playing around with the profile string feature during the image generation, the player can notice that the strings are only copied after the image was generated. This, together with the information t

## Concept

The player will access the web page described in the challenge text. They can create an account and try out the image generation. Trying out the parameters to see how it affects image generation timings. During that time, the user will also notice that a user named admin_bot logs in once a minute, which can already give a skilled player an idea what the exploit could be. Inspecting the network headers will also show the user that the webserver used is civetweb-1.16 a web framework for C and C++. Playing around with the profile string feature during the image generation, the player can notice that the strings are only copied after the image was generated. This, together with the information t

## Objective

Reproduce the documented solution for Art Gallery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

The player will access the web page described in the challenge text. They can create an account and try out the image generation. Trying out the parameters to see how it affects image generation timings. During that time, the user will also notice that a user named admin_bot logs in once a minute, which can already give a skilled player an idea what the exploit could be. Inspecting the network headers will also show the user that the webserver used is civetweb-1.16 a web framework for C and C++.

**Expected:** show the user that the webserver used is civetweb-1.

## Source

- Repository: `neteye-platform/wpctf-2026`
- Path: `challenges/misc/medium/art-gallery/writeup.md`
- Commit: `6967e181b3f1ad3fe2dc382e8fadfc03006566c6`
- URL: https://github.com/neteye-platform/wpctf-2026/blob/6967e181b3f1ad3fe2dc382e8fadfc03006566c6/challenges/misc/medium/art-gallery/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
