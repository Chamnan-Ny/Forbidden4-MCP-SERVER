# Papioutai

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CF45EFB916445805`
> Repository: AnouarVision/ctf-writeups
> Original path: 404CTF/2026/OSINT/Papioutai/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/Papioutai/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** 404 CTF
**Difficulty:** 

## Description

I'll admit that the moment I saw the title "Papioutai", my brain immediately started playing Stromae on autoplay: "Papa où t'es?". Jokes aside, the idea of the challenge is to find someone's great-grandfather. The first obvious step is to find the graduation year of the "Ulmien" mentioned. "Ulmien" refers to a former student of the École Normale Supérieure in Paris (ENS Ulm), and fortunately there is an online alumni directory at archicubes.ens.fr. I went to: https://www.archicubes.ens.fr/lannuaire and searched for Roux Jean. The result was this: The letter l indicates the promotion littéraire of the Ulm entrance exam. The correct candidate is clearly Jean Roux, 1912 l. The only problem is t

## Concept

I'll admit that the moment I saw the title "Papioutai", my brain immediately started playing Stromae on autoplay: "Papa où t'es?". Jokes aside, the idea of the challenge is to find someone's great-grandfather. The first obvious step is to find the graduation year of the "Ulmien" mentioned. "Ulmien" refers to a former student of the École Normale Supérieure in Paris (ENS Ulm), and fortunately there is an online alumni directory at archicubes.ens.fr. I went to: https://www.archicubes.ens.fr/lannuaire and searched for Roux Jean. The result was this: The letter l indicates the promotion littéraire of the Ulm entrance exam. The correct candidate is clearly Jean Roux, 1912 l. The only problem is t

## Objective

Reproduce the documented solution for Papioutai and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Reasoning about the birth year
- Opening the permalinks one by one
- Flag

## Phases

### analysis: Reasoning about the birth year

I tried to reason about age. A normalien from the 1912 promotion, how old could he have been? Students typically enter ENS around 19–20 years old, after two years of prépa. So our Jean Roux was likely born somewhere between 1891 and 1893. To verify, I opened the search on Mémoire des Hommes (https://www.memoiredeshommes.defense.gouv.fr/recherche-globale/rechercher-dans-les-bases-nominatives) and searched simply for Roux and Jean, without any filter on place of death. Then I started scrolling thr

**Expected:** Jean    31/3/1891   dep. 17 (Charente-Maritime)   died 18/10/1914
Jean    22/4/1893   dep. 33 (Gironde)              died 15/10/1914
Jean    30/6/1892   dep. 19 (Corrèze)              died 19/6/1916

### analysis: Opening the permalinks one by one

Each result on Mémoire des Hommes had an ARK permalink of the form: I opened several by hand. The first ones were ordinary soldiers who died in unrelated places. I was actually about to give up and look in another database when I opened the one for Jean born on 22/4/1893 in Gironde: https://www.memoiredeshommes.defense.gouv.fr/conflits-et-operations-2/premiere-guerre-mondiale/morts-pour-la-france-de-la-premiere-guerre-mondiale/faire-une-recherche?detail=4309972 And there… bingo. Courdemanges, th

Documented artifact:
https://www.memoiredeshommes.defense.gouv.fr:443/ark:40699/m005239ff9658531.moteur=...

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `404CTF/2026/OSINT/Papioutai/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/Papioutai/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
