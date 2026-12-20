# playful-puppy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5CCCFE417F0EBF18`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Forensics/playful-puppy/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Forensics/playful-puppy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

I lost my dog in Minecraft. Can you find him? The name of the dog wrapped in "<REDACTED_FLAG>" is the flag.

## Concept

I lost my dog in Minecraft. Can you find him? The name of the dog wrapped in "<REDACTED_FLAG>" is the flag.

## Objective

Reproduce the documented solution for playful-puppy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Use NBTExplorer to view the entities in the world. Then, you can use google to find that the name of the tag determining collar color is called CollarColor. With further research, you can find that the id of the color "Blue" is 11. Then, use control-F to search for the tag, "CollarColor", with value 11. After a few searches, you can find a dog whose CollarColor is 11, and is of the black variant. The name of the dog will be shown in the data, giving you the flag

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Forensics/playful-puppy/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Forensics/playful-puppy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
