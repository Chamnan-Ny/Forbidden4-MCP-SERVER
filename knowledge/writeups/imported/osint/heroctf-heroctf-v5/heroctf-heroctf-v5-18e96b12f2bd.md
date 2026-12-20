# Hero Agency 3/4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F83F4428A8269D6C`
> Repository: HeroCTF/HeroCTF_v5
> Original path: OSINT/hero_agency_3/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/OSINT/hero_agency_3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `social_media_osint`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

As an special agent of the Hero Agency, you have received an urgent message through a brain implant device. Your mission is to use OSINT techniques to gather information and brilliantly solve the mission. The clock is ticking, so use your skills wisely and act quickly to prevent any harm from coming to innocent lives. Good luck!* What kind of evidence was left behind by the thugs on the kidnapping spot? Format : <REDACTED_FLAG> Author : cresus

## Concept

As an special agent of the Hero Agency, you have received an urgent message through a brain implant device. Your mission is to use OSINT techniques to gather information and brilliantly solve the mission. The clock is ticking, so use your skills wisely and act quickly to prevent any harm from coming to innocent lives. Good luck!* What kind of evidence was left behind by the thugs on the kidnapping spot? Format : <REDACTED_FLAG> Author : cresus

## Objective

Reproduce the documented solution for Hero Agency 3/4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Flag

## Phases

### analysis: Write up

We know that the agent we are looking for was kidnapped on rue de la coutume in Vannes, at about 18:50 on Tuesday, May 9, 2023. A good lead is to inquire on the social networks if someone would have attended the scene. To do this we can use Twitter and his advanced search feature which allows to use dates and GPS coordinates: Thanks to this research, we came across a very interesting publication: The person says he witnessed a kidnapping, in Vannes, 5 minutes after the Super Saragora race was ov

**Expected:** since:2023-05-09 && geocode:47.66067289583415,-2.757803064539331,1km

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `OSINT/hero_agency_3/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/OSINT/hero_agency_3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
