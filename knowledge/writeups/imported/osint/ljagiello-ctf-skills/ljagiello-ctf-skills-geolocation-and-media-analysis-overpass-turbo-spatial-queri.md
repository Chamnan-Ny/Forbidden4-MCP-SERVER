# Geolocation and Media Analysis - Overpass Turbo Spatial Queries (LAB'OSINT 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AB890C489704889`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/geolocation-and-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#overpass-turbo-spatial-queries-labosint-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Portrait robot): Find a specific business (newsagent) near a metro entrance in a known city. Overpass Turbo queries OpenStreetMap data to locate POIs by type within a radius of other POIs.

## Concept

Apply the documented Overpass Turbo Spatial Queries (LAB'OSINT 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Overpass Turbo Spatial Queries (LAB'OSINT 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (Portrait robot): Find a specific business (newsagent) near a metro entrance in a known city. Overpass Turbo queries OpenStreetMap data to locate POIs by type within a radius of ot
- Overpass Turbo Spatial Queries (LAB'OSINT 2025)

## Phases

### analysis: Recognize Overpass Turbo Spatial Queries (LAB'OSINT 2025)

(Portrait robot): Find a specific business (newsagent) near a metro entrance in a known city. Overpass Turbo queries OpenStreetMap data to locate POIs by type within a radius of other POIs.

### exploitation: Overpass Turbo Spatial Queries (LAB'OSINT 2025)

Apply the documented overpass turbo spatial queries (lab'osint 2025) technique with challenge-specific parameters and inspect the result.

**Expected:** [out:json][timeout:25];
{{geocodeArea:Barcelona}}->.searchArea;

(
  node["railway"="subway_entrance"](area.searchArea);
)->.metros;

(
  node(around.metros:10)["shop"~"newsagent|kiosk"];
  way(around.metros:10)["shop"~"newsagent|kiosk"];
);

out body;
>;
out skel qt;

### analysis: Overpass Turbo Spatial Queries (LAB'OSINT 2025) (implementation 2)

Apply the documented overpass turbo spatial queries (lab'osint 2025) technique with challenge-specific parameters and inspect the result.

**Expected:** # All cafes near train stations in a city
{{geocodeArea:CityName}}->.a;
node["railway"="station"](area.a)->.stations;
node(around.stations:50)["amenity"="cafe"];

# All ATMs in a neighborhood
node["amenity"="atm"]({{bbox}});

# Hotels near a specific coordinate (lat,lon)
node(around:200,48.8566,2.3522)["tourism"="hotel"];

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/geolocation-and-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#overpass-turbo-spatial-queries-labosint-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
