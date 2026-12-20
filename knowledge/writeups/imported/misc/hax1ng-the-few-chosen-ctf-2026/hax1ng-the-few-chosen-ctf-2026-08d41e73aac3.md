# Fishing not Phishing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5CFEBA7D92908192`
> Repository: hax1ng/the-few-chosen-ctf-2026
> Original path: misc/fishing-not-phishing/README.md
> Source: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/misc/fishing-not-phishing/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** ually began fishing somewhere offshore. Reconstruct that moment from what's still out there.
**Difficulty:** 

## Description

We're handed one small, blurry photo of a fishing boat (Fishing.jpeg, 326x200, 16 KB) and asked to reconstruct a single fishing trip. The full description: Not every vessel leaves a clear trail behind. Three years ago, during this same month, one vessel departed from port and eventually began fishing somewhere offshore. The information needed to reconstruct that moment is still out there... Find the following: the vessel's MMSI the port of departure the date when the vessel started fishing the time when the fishing activity started the distance, in kilometers, between the departure port and the location where fishing began Flag format:  Time is in UTC, 12-hour format with AM/PM. Distance in kilometers, rounded to one decimal place. Port Name is lowercase. Example:  The "three years ago,

## Concept

Reproduce the documented solution for Fishing not Phishing and recover the flag.

## Objective

Reproduce the documented solution for Fishing not Phishing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Exploitation
- Flag

## Tools

python

## Phases

### exploitation: Exploitation

1. Pull the September 2023 activity from Global Fishing Watch. On the GFW map: 1. search for STEAUA DE MARE 1 (or MMSI 264900119); 2. select the matching Romanian vessel — its GFW vessel ID is b1ad0b9ae-e8b6-ee78-9648-cd40b961ce46; 3. set the date range to 2023-09-01 → 2023-10-01; 4. open the vessel's activity history and inspect the port + fishing events (grouping by voyage helps). The September trip departs from the port of Constanta, and the first apparent-fishing event has: The trailing Z is

```python
from math import asin, cos, radians, sin, sqrt

port = (44.1101, 28.7383)           # Constanta port event marker
fishing_event = (44.0637, 28.9227)  # first fishing event marker
R = 6371.0088                       # mean Earth radius (km)

lat1, lon1 = map(radians, port)
lat2, lon2 = map(radians, fishing_event)
dlat, dlon = lat2 - lat1, lon2 - lon1
a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
distance = 2 * R * asin(sqrt(a))
print(round(distance, 1))           # 15.6
```

**Expected:** 2023-09-21T07:17:06.000Z

### flag_recovery: Flag

Assemble the five recovered fields in the required order: Running solve_distance.py prints the assembled flag:

**Expected:** raw distance : 15.60... km
rounded (1dp): 15.6 km
flag         :

## Lessons Learned

- AIS is a goldmine for maritime OSINT. A partial hull name + reverse image search identifies the vessel; MMSI/IMO tie it to years of archived AIS tracks on Global Fishing Watch, VesselFinder, MarineTraffic, etc.
- Read the flavor text literally. "Three years ago, during this same month" pins the search window to September 2023 — without it you're scrolling a decade of history.
- "Apparent fishing" events on Global Fishing Watch are algorithm-inferred from AIS movement, which is what gives you a concrete start time and coordinates to work from.
- The gotcha is which distance. Several plausible distance fields exist; only the straight-line haversine between the two event markers (15.6 km) is accepted — not the API's startDistanceFromPortKm (11.0 km) or a raw AIS point. Always confirm *which* number the challenge is actually asking for.

## Source

- Repository: `hax1ng/the-few-chosen-ctf-2026`
- Path: `misc/fishing-not-phishing/README.md`
- Commit: `05d15b328273d9b78e4d1a7f661c9691d075a513`
- URL: https://github.com/hax1ng/the-few-chosen-ctf-2026/blob/05d15b328273d9b78e4d1a7f661c9691d075a513/misc/fishing-not-phishing/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
