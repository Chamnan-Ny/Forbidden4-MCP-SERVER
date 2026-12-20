---
id: osint-flight-maritime-tracking
name: Flight and maritime tracking (ADS-B/AIS) OSINT
description: "Use ADS-B/Mode-S and AIS vessel tracking data to reconstruct aircraft or ship movements, identify hulls/registrations, detect tracking gaps, and corroborate timelines."
category: osint
triggers: ["ads-b", "adsb", "flight tracking", "flightradar", "opensky", "maritime tracking", "ais tracking", "vessel tracking", "ship tracking", "mmsi", "imo number", "squawk", "icao hex"]
tools: ["python3"]
optional_tools: ["python3", "curl", "jq"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, challenge-cache-me-outside-8dd8c9]
references: [skill:osint-category-overview, skill:challenge-cache-me-outside-8dd8c9]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://openskynetwork.github.io/opensky-api/"
source_license: "Reference-documentation"
---
# Flight and maritime tracking (ADS-B/AIS) OSINT

Use when a challenge provides an aircraft/ship image, callsign, ICAO hex, MMSI, IMO, port, or timestamp to reconstruct movement.

## Workflow

1. **Extract identifiers.** Aircraft: ICAO 24-bit hex, registration/tail number, callsign/flight number, Mode-S squawk, ADS-B emitter category, altitude/speed track. Ships: MMSI (9 digits), IMO (7 digits, permanent), vessel name, call sign, flag state, type, draught, destination/ETA from AIS voyage fields.
2. **Build a movement timeline.** Query historical ADS-B/AIS sources (OpenSky, ADS-B Exchange, FlightAware, MarineTraffic, VesselFinder, FleetMon, public AIS archives) around the candidate time window. Record positions, heading/speed, altitude/draught, port calls, and gaps.
3. **Analyze behavior.** Look for holding patterns, diversions, unusual airport pairs, military/blocked aircraft, AIS dark periods, position jumps, impossible speed, AIS spoofing, ship-to-ship transfers, and flag/ownership changes. A single gap is not proof; corroborate with port/airport records, NOTAMs, satellite imagery, or news.
4. **Cross-reference people/companies.** Link tail number or IMO to registry, operator, owner, sanctions lists, corporate records, and past incidents. Use the immutable IMO for ships; MMSI can be reassigned.
5. **Evidence.** Save query URLs/API responses, timestamps in UTC, coordinates, track screenshots, and exact identifiers. State uncertainty when only crowdsourced ADS-B/AIS coverage is available.

## Guardrails

Only use public tracking data for authorized OSINT challenges. Do not track private individuals in real time or circumvent access controls.

## Research basis

- Primary reference: https://openskynetwork.github.io/opensky-api/ and https://opensky-network.org/
- Secondary reference: https://www.faa.gov/air_traffic/technology/adsb and https://www.imo.org/en/OurWork/Safety/Pages/AIS.aspx
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "jq"]})
print("aircraft_api_examples:", [
    "https://opensky-network.org/api/states/all",
    "https://opensky-network.org/api/flights/aircraft?icao24=<hex>&begin=<unix>&end=<unix>",
])
print("ship_lookup_keys:", ["MMSI", "IMO", "vessel name", "port call", "AIS gap", "draught"])
print("evidence: UTC timestamps, coords, source URL, identifier, gap/spoof analysis")
```
