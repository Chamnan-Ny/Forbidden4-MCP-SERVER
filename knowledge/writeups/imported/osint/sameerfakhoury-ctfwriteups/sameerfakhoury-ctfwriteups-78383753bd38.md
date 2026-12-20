# Atlas Tour

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-247A42D32C59830B`
> Repository: sameerfakhoury/CTFWriteups
> Original path: NCSCCTFv4/Atlas Tour.md
> Source: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/NCSCCTFv4/Atlas%20Tour.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** NCSCCTFv 4
**Difficulty:** medium

## Description

A Jordanian traveler named YakoobYousefAlKadeer set out to explore the world, capturing a photo in each continent he visited. Along his journey, he concealed seven secrets each one tied to a location. To unlock these secrets, we must uncover either the town name, the geographic coordinates, or even a full name linked to each spot. Once all seven secrets are found, we’ll need to combine them in the order they were posted. This final combination will allow us to decode and retrieve the original flag, based on this, you must connect to the provided socket and correctly answer questions to retrieve the flag.

## Concept

A Jordanian traveler named YakoobYousefAlKadeer set out to explore the world, capturing a photo in each continent he visited. Along his journey, he concealed seven secrets each one tied to a location. To unlock these secrets, we must uncover either the town name, the geographic coordinates, or even a full name linked to each spot. Once all seven secrets are found, we’ll need to combine them in the order they were posted. This final combination will allow us to decode and retrieve the original flag, based on this, you must connect to the provided socket and correctly answer questions to retrieve the flag.

## Objective

Reproduce the documented solution for Atlas Tour and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Solution
- Challenge Solution (command 2)
- Challenge Solution (command 3)

## Tools

netcat, cyberchef, docker

## Phases

### exploitation: Challenge Solution

First we need to check existence of the provided username within social media platforms using this tool https://www.idcrawl.com Going to the upper twitter link https://x.com/YakoobAlKadeer we can see that there is 7 posts that where presented, same as the number that was presented within the upper post, picture related to different continents and the same username, based on that we need to begin solving the questions, from the first posted post continuing to the upper one, also we will solve the

```bash
nc 127.0.0.1 5467
Connecting...

----|\----------------- **--------------------
----|/-----------------**---****---*****------
---/|-----------------**---**--**----**-------
--/-|_-------------****---******---**---------
-|--|-\------------****---**--**--*****-------
_|__|_|
  \_|_/

[x] YakoobYousefAlKadeer traveled the world, hiding seven secrets tied to locations. Uncover towns, coordinates, or names to reveal them and decode the final flag.

(1/7) This is one of the best stadiums ....
Answer: Diamniadio
Correct!
Code: TkNTQ3tUaDNfN19IMWQzM25fQ
```

### exploitation: Challenge Solution (command 2)

First we need to check existence of the provided username within social media platforms using this tool https://www.idcrawl.com Going to the upper twitter link https://x.com/YakoobAlKadeer we can see that there is 7 posts that where presented, same as the number that was presented within the upper post, picture related to different continents and the same username, based on that we need to begin solving the questions, from the first posted post continuing to the upper one, also we will solve the

Documented artifact:
TkNTQ3tUaDNfN19IMWQzM25fQ
Diamniadio
https://pastebin.com/Z5NjZ657
first

### exploitation: Challenge Solution (command 3)

First we need to check existence of the provided username within social media platforms using this tool https://www.idcrawl.com Going to the upper twitter link https://x.com/YakoobAlKadeer we can see that there is 7 posts that where presented, same as the number that was presented within the upper post, picture related to different continents and the same username, based on that we need to begin solving the questions, from the first posted post continuing to the upper one, also we will solve the

```bash
(2/7) Amman my hometown. What can I say? ....
Answer: WW94+HH Amman
Correct!
Code: zBudDFuM250c19BZnIxY0BfYW
```

## Source

- Repository: `sameerfakhoury/CTFWriteups`
- Path: `NCSCCTFv4/Atlas Tour.md`
- Commit: `c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1`
- URL: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/NCSCCTFv4/Atlas%20Tour.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
