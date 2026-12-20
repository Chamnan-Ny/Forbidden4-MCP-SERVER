# Space Race

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A20059A5574E0ECF`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: RE/SpaceRace/README.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/SpaceRace/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

This challenge is focused on interacting with vehicle networks using CANBUS to communicate. The onboard rover software has various arbitration IDs that it uses to determine different parameters about the vehicle. The player is given some skeleton PyGame code to visualize the race but has to actually implement the rest of the communications themselves by reverse engineering the provided binary.

## Concept

This challenge is focused on interacting with vehicle networks using CANBUS to communicate. The onboard rover software has various arbitration IDs that it uses to determine different parameters about the vehicle. The player is given some skeleton PyGame code to visualize the race but has to actually implement the rest of the communications themselves by reverse engineering the provided binary.

## Objective

Reproduce the documented solution for Space Race and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Deployment

## Tools

docker

## Phases

### analysis: Deployment

The server component can be deployed by building the Dockerfile in src/server

```bash
docker build -t space-race .
docker run -p 1337:1337 space-race
```

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `RE/SpaceRace/README.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/SpaceRace/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
