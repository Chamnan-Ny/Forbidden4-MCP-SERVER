# Canular savant (3/3)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62F4B33880CF6290`
> Repository: AnouarVision/ctf-writeups
> Original path: 404CTF/2026/OSINT/CanularSavant3/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/CanularSavant3/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** 404 CTF
**Difficulty:** 

## Description

From Canular Savant 1 we know the starting point is the Rond-point des Champs-Élysées-Marcel-Dassault. From Canular Savant 2 we know the person is moving northward. In the Canular Savant 3 prompt there is an interesting clue: the sun was "resting" on the traffic light diametrically opposite to me. This image immediately made me think of those iconic photos that circulate online, where the sun aligns perfectly with a monument. In Paris, the most famous phenomenon of this kind is the sunset perfectly aligned with the Arc de Triomphe, visible along the axis of the Champs-Élysées. To confirm the intuition I searched on Google: and landed on this article from the SAF (https://saf-astronomie.fr/so

## Concept

From Canular Savant 1 we know the starting point is the Rond-point des Champs-Élysées-Marcel-Dassault. From Canular Savant 2 we know the person is moving northward. In the Canular Savant 3 prompt there is an interesting clue: the sun was "resting" on the traffic light diametrically opposite to me. This image immediately made me think of those iconic photos that circulate online, where the sun aligns perfectly with a monument. In Paris, the most famous phenomenon of this kind is the sunset perfectly aligned with the Arc de Triomphe, visible along the axis of the Champs-Élysées. To confirm the intuition I searched on Google: and landed on this article from the SAF (https://saf-astronomie.fr/so

## Objective

Reproduce the documented solution for Canular savant (3/3) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Geolocating the crosswalk
- First reasoning mistake
- The Bourbaki members
- Flag

## Phases

### analysis: Geolocating the crosswalk

From Canular Savant 1 we know the starting point is the Rond-point des Champs-Élysées-Marcel-Dassault. From Canular Savant 2 we know the person is moving northward. In the Canular Savant 3 prompt there is an interesting clue: the sun was "resting" on the traffic light diametrically opposite to me. This image immediately made me think of those iconic photos that circulate online, where the sun aligns perfectly with a monument. In Paris, the most famous phenomenon of this kind is the sunset perfec

**Expected:** soleil couchant arc de triomphe paris rond-point

### analysis: First reasoning mistake

The SAF article clearly states that the sun aligns with the Champs-Élysées axis twice a year: in May and in August. From there I made my first wrong turn: since we're in May, I thought the May window had just passed or was ending, so the next useful occasion would be in August. At that point I looked among the Bourbaki members for anyone with a birthday around late July to early August: Henri Cartan: 29 July 1904 Jacques Tits: 12 August 1930 The reasoning seemed consistent, so I tried the flag:

Documented artifact:
<REDACTED_FLAG>

### analysis: The Bourbaki members

The phrase "environ une semaine avant" clearly points to a birthday around 3–4 May. At this point I opened the Wikipedia page for Nicolas Bourbaki, going through each member's biography: and started scrolling through the list of known members looking for anyone born at the beginning of May. I found two perfectly compatible candidates: My second (wrong) attempt was Claude Chabauty. At that point I crossed my fingers and tried the other name: André Weil. Fortunately, it was him.

**Expected:** https://en.wikipedia.org/wiki/Nicolas_Bourbaki

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `404CTF/2026/OSINT/CanularSavant3/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/CanularSavant3/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
