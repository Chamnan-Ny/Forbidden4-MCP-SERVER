# misc 200 hacksound

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EFD1CE8CC474B56C`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/misc_200_hacksound/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/misc_200_hacksound/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

A well known blogger has came to a hotel that we had good relationships with its staffs. We tried to capture the sound of his room by placing a microphone inside the desk. We have recorded the sound about the time that he has typed a text in his blogg. You could find the text he typed in "Blog Text.txt". We reduce noises somehow and found that many characters may have the same keysound. Also we know that he use meaningful username and password. Could you extract the username and password of his blog? flag is concatenation of his username and password as usernamepassword. Download sound.tar.gz ENG PL The attached .wav file had no sound loud enough for our ears, but amplifying it using Audacit

## Concept

A well known blogger has came to a hotel that we had good relationships with its staffs. We tried to capture the sound of his room by placing a microphone inside the desk. We have recorded the sound about the time that he has typed a text in his blogg. You could find the text he typed in "Blog Text.txt". We reduce noises somehow and found that many characters may have the same keysound. Also we know that he use meaningful username and password. Could you extract the username and password of his blog? flag is concatenation of his username and password as usernamepassword. Download sound.tar.gz ENG PL The attached .wav file had no sound loud enough for our ears, but amplifying it using Audacit

## Objective

Reproduce the documented solution for misc 200 hacksound and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hack By The Sound (Misc, 200p)

## Tools

file, audacity

## Phases

### analysis: Hack By The Sound (Misc, 200p)

A well known blogger has came to a hotel that we had good relationships with its staffs. We tried to capture the sound of his room by placing a microphone inside the desk. We have recorded the sound about the time that he has typed a text in his blogg. You could find the text he typed in "Blog Text.txt". We reduce noises somehow and found that many characters may have the same keysound. Also we know that he use meaningful username and password. Could you extract the username and password of his

**Expected:** [] [] [ced] [frv] [ced] [ikl] [hny] [sw] [bgt] [ced] [il] [hny] [,.] [ced] [op] [mu] [] [
] [ ] [
] [ ] [] [a] [ced] [jmu] [ikl] [hny] [] [-sw] [op] [jmu] [ced] [bgt] [hny] [ikl] [hny] [bgt] [] [
] [ ] [
] [ ] []
...
[] [] [ced] [frv] [ced] [ikl] [hny] [sw] [bgt] [ced] [il] [hny] [,.] [ced] [op] [mu] [] [
] [ ] [
] [ ] [] [a] [ced] [jmu] [ikl] [hny] [] [-sw] [op] [jmu] [ced] [bgt] [hny] [ikl] [hny] [bgt] [] [
] [ ] [
] [ ] []

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/misc_200_hacksound/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/misc_200_hacksound/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
