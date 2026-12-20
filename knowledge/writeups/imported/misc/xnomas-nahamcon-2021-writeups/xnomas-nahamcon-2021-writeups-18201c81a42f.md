# Lyra

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-801CC662646DBA96`
> Repository: xnomas/Nahamcon-2021-Writeups
> Original path: The-Mission/Lyra/README.md
> Source: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/The-Mission/Lyra/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

How can we find her? Well using the previous list again: So we are looking for a Lyra Patte. Orion was on twitter, maybe I can find her there as well? Great! Now what does she have here? Is there maybe some sort of vulnerability or disclosure on their site? Time to check it out! https://constellations.page/constellations-documents/1/ At first glance this is an extremely boring document. All we have are Hiring Guidelines. But wait! Is that really all? Take a look at the URL: It works! Now just to find the page with a flag (fuzzing can be used, but this is easily done just manually. Check if there is a document 10. No? Try less, let's say 8, etc.):

## Concept

How can we find her? Well using the previous list again: So we are looking for a Lyra Patte. Orion was on twitter, maybe I can find her there as well? Great! Now what does she have here? Is there maybe some sort of vulnerability or disclosure on their site? Time to check it out! https://constellations.page/constellations-documents/1/ At first glance this is an extremely boring document. All we have are Hiring Guidelines. But wait! Is that really all? Take a look at the URL: It works! Now just to find the page with a flag (fuzzing can be used, but this is easily done just manually. Check if there is a document 10. No? Try less, let's say 8, etc.):

## Objective

Reproduce the documented solution for Lyra and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Finding Lyra
- Finding Lyra (command 2)

## Tools

file

## Phases

### analysis: Finding Lyra

How can we find her? Well using the previous list again: So we are looking for a Lyra Patte. Orion was on twitter, maybe I can find her there as well? Great! Now what does she have here? Is there maybe some sort of vulnerability or disclosure on their site? Time to check it out! https://constellations.page/constellations-documents/1/ At first glance this is an extremely boring document. All we have are Hiring Guidelines. But wait! Is that really all? Take a look at the URL: It works! Now just to

Documented artifact:
https://constellations.page/constellations-documents/1/

constellations-documents => Folder

/1/ => 1st file

### analysis: Finding Lyra (command 2)

How can we find her? Well using the previous list again: So we are looking for a Lyra Patte. Orion was on twitter, maybe I can find her there as well? Great! Now what does she have here? Is there maybe some sort of vulnerability or disclosure on their site? Time to check it out! https://constellations.page/constellations-documents/1/ At first glance this is an extremely boring document. All we have are Hiring Guidelines. But wait! Is that really all? Take a look at the URL: It works! Now just to

Documented artifact:
https://constellations.page/constellations-documents/5/

CONSTELLATIONS Default Account Passwords
INTERNAL: this should not be shared outside of the org
Personnel Names

User accounts following the naming convention of lowercase firstname.

orion
pavo
gus
vela
hercules
leo
lyra
gemini

Default Passwords
<REDACTED_FLAG>
starstar
allstars
starstruck
starshine
starsky
popstars
starship
....

## Source

- Repository: `xnomas/Nahamcon-2021-Writeups`
- Path: `The-Mission/Lyra/README.md`
- Commit: `b043e15b29b0613b1f5748449a934c4a180fcdf8`
- URL: https://github.com/xnomas/Nahamcon-2021-Writeups/blob/b043e15b29b0613b1f5748449a934c4a180fcdf8/The-Mission/Lyra/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
