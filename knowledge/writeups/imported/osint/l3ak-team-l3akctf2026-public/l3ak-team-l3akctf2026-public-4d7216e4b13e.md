# Government Spy 2.0 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B115E996E7682316`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: osint/Government Spy 2.0/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/osint/Government%20Spy%202.0/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

We spawn into a clearly-European neighborhood with some houses in view and more interestingly, two stork nests with both birds present. One of the houses has the number 92 on it and the architecture looks distinctly Polish. Crucially, stork nests are actually tracked by several databases, including OpenStreetMap. We can write an overpass turbo query to find all buildings in Poland numbered 92 that are within 50m of at least 2 stork nests. It only returns 2 results and the first one is our location: Challenge location Flag: <REDACTED_FLAG>

## Concept

We spawn into a clearly-European neighborhood with some houses in view and more interestingly, two stork nests with both birds present. One of the houses has the number 92 on it and the architecture looks distinctly Polish. Crucially, stork nests are actually tracked by several databases, including OpenStreetMap. We can write an overpass turbo query to find all buildings in Poland numbered 92 that are within 50m of at least 2 stork nests. It only returns 2 results and the first one is our location: Challenge location Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Government Spy 2.0 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Authors: Suvoni, OnyxCinder

## Phases

### analysis: Authors: Suvoni, OnyxCinder

We spawn into a clearly-European neighborhood with some houses in view and more interestingly, two stork nests with both birds present. One of the houses has the number 92 on it and the architecture looks distinctly Polish. Crucially, stork nests are actually tracked by several databases, including OpenStreetMap. We can write an overpass turbo query to find all buildings in Poland numbered 92 that are within 50m of at least 2 stork nests. It only returns 2 results and the first one is our locati

**Expected:** [out:csv(
  "addr:housenumber",
  "addr:street",
  "addr:city",
  "addr:place",
  building,
  name,
  ::type,
  ::id,
  ::lat,
  ::lon;
  true;
  ","
)][timeout:500];

area["ISO3166-1"="PL"][admin_level=2]->.poland;

// Stork nests in Poland
(
  nwr(area.poland)["birds_nest"="stork"];
  nwr(area.poland)["natural"="birds_nest"]["species"~"Ciconia|stork|bocian", i];
  nwr(area.poland)["natural"="birds_nest"]["name"~"bocian|stork", i];
  nwr(area.poland)["man_made"="nesting_site"]["species"~"Ciconia|stork|bocian", i];
)->.stork_nests;

// Candidate buildings numbered 92 within 50 m of at least one stork nest
(
  nwr(area.poland)(around.stork_nests:50)
    ["addr:housenumber"="92"]
    ["building"];
)->.candidate92;

// Keep only candidates with at least 2 stork nests within 50 m
foreach.candidate92->.b(
  nwr.stork_nests(around.b:50)->.near_storks;

  if (near_storks.count(nwr) >= 2) {
    .b out center qt;
  }
);
...
addr:housenumber,addr:street,addr:city,addr:place,building,name,@type,@id,@lat,@lon
92,,,Zapałów,yes,,way,368174935,50.0904538,22.8706524
92,,,Krowica Hołodowska,yes,,way,368196989,50.1044429,23.2308515

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `osint/Government Spy 2.0/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/osint/Government%20Spy%202.0/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
