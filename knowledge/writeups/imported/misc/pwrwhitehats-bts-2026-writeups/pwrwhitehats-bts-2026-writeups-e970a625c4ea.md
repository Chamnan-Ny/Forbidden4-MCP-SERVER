# Anomaly Research Group

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9546D5AC636D4607`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: misc/seedfinding/solution/README.md
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/misc/seedfinding/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

W opisie filmu można znaleźć zakodowany ROT13 link do kolejnego filmiku: uggcf://lbhgh.or/k5XnAKLOK_b Sam filmik przedstawia osobę, która napotyka ukryte przejście w górze, a w środku znajduje schody w dół. Dodatkowo od początku filmu można zauważyć, że jest włączony podgląd granic chunków. Gracz schodzi na dół i idzie korytarzem. To jest pierwsza część zadania - należy zapisać ułożenie bedrocka w celu znalezienia koordynatów. Następnie gracz wchodzi do portalu i idzie długim korytarzem, na końcu którego przechodzi przez portal i wychodzi w jungle temple. Dzięki granicom chunków łatwo jest ustalić ile kratek gracz przeszedł i jaka jest relatywna odległość jungle temple od chunku z widocznym

## Concept

W opisie filmu można znaleźć zakodowany ROT13 link do kolejnego filmiku: uggcf://lbhgh.or/k5XnAKLOK_b Sam filmik przedstawia osobę, która napotyka ukryte przejście w górze, a w środku znajduje schody w dół. Dodatkowo od początku filmu można zauważyć, że jest włączony podgląd granic chunków. Gracz schodzi na dół i idzie korytarzem. To jest pierwsza część zadania - należy zapisać ułożenie bedrocka w celu znalezienia koordynatów. Następnie gracz wchodzi do portalu i idzie długim korytarzem, na końcu którego przechodzi przez portal i wychodzi w jungle temple. Dzięki granicom chunków łatwo jest ustalić ile kratek gracz przeszedł i jaka jest relatywna odległość jungle temple od chunku z widocznym

## Objective

Reproduce the documented solution for Anomaly Research Group and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- a) Bedrock

## Tools

file

## Phases

### analysis: a) Bedrock

In order to get coordinates of starting chunk I recommend to use a tool https://github.com/DaMatrix/TerrainFinder/ After opening gui, the bedrock pattern below must be set: After running this tool a window should pop up with coordinates: x = 14336, z = -14832 So it is possible to calculate that entry portal is at: x = 14330, z = -14820

Documented artifact:
****************
****************
****************
****************
***************-
***************+
***************-
****+--+--*****-
****-****+*****-
****-****-*****-
*-+--****+*****-
*-*******--++---
*+**************
*+**************
****************

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `misc/seedfinding/solution/README.md`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/misc/seedfinding/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
