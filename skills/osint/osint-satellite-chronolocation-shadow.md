---
id: osint-satellite-chronolocation-shadow
name: Satellite imagery and shadow chronolocation
description: "Estimate capture time and verify location from shadows, solar azimuth/elevation, historical satellite imagery, and environmental change using NOAA solar calculations and Copernicus imagery."
category: osint
triggers: ["chronolocation", "shadow analysis", "solar azimuth", "solar elevation", "suncalc", "satellite imagery", "historical imagery", "copernicus", "sentinel imagery", "shadow length", "time of day photo"]
tools: ["python3"]
optional_tools: ["python3", "curl", "gdal", "qgis"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, osint-geolocation-photo]
references: [skill:osint-category-overview, skill:osint-geolocation-photo]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://gml.noaa.gov/grad/solcalc/calcdetails.html"
source_license: "Reference-documentation"
---
# Satellite imagery and shadow chronolocation

Use when a photo or satellite image has no timestamp/GPS and must be bounded by shadows, solar geometry, or historical imagery.

## Workflow

1. **Geolocate first.** Confirm candidate coordinates from landmarks, roads, signs, and imagery. Chronolocation without a location is underdetermined; document the location confidence and error radius.
2. **Measure shadow geometry.** On overhead/satellite imagery, measure the shadow bearing from object base to shadow tip (true north, not grid/magnetic) to obtain solar azimuth (shadow bearing + 180 degrees). Measure a vertical object of known/estimated height and its shadow length on level ground to get solar elevation = arctan(height / shadow length). Propagate height and ground-slope uncertainty.
3. **Solve for time.** Use NOAA solar formulas or SunCalc for the candidate latitude/longitude/date. Azimuth selects a time uniquely; elevation alone gives morning and afternoon candidates. Check time zone/DST rules and refraction. If date is unknown, enumerate date/time pairs and use seasonal/environmental clues (foliage, snow, sun angle, construction progress).
4. **Use satellite imagery change.** Search Sentinel-2/Copernicus/Landsat and commercial historical imagery for acquisition dates, scene metadata, cloud cover, and visible construction/vehicle changes that bracket the event. Radar (Sentinel-1) can corroborate change regardless of daylight/cloud.
5. **Evidence.** Record coordinates, measured pixels/meters, object height assumption, computed azimuth/elevation, candidate UTC times, timezone handling, and uncertainty interval. Cross-check with a second solar implementation or nearby known shadow.

## Research basis

- Primary reference: https://gml.noaa.gov/grad/solcalc/calcdetails.html and https://gml.noaa.gov/grad/solcalc/
- Secondary reference: https://documentation.dataspace.copernicus.eu/Data/Sentinel2.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import math
from datetime import datetime, timezone

def approximate_solar(lat, lon, when):
    day = when.timetuple().tm_yday
    hour = when.hour + when.minute / 60 + when.second / 3600
    gamma = 2 * math.pi / 365 * (day - 1 + (hour - 12) / 24)
    eqtime = 229.18 * (0.000075 + 0.001868 * math.cos(gamma) - 0.032077 * math.sin(gamma) - 0.014615 * math.cos(2 * gamma) - 0.040849 * math.sin(2 * gamma))
    decl = 0.006918 - 0.399912 * math.cos(gamma) + 0.070257 * math.sin(gamma) - 0.006758 * math.cos(2 * gamma) + 0.000907 * math.sin(2 * gamma) - 0.002697 * math.cos(3 * gamma) + 0.00148 * math.sin(3 * gamma)
    tst = hour * 60 + eqtime + 4 * lon
    ha = math.radians(tst / 4 - 180)
    lat_r, decl_r = math.radians(lat), decl
    cos_zen = math.sin(lat_r) * math.sin(decl_r) + math.cos(lat_r) * math.cos(decl_r) * math.cos(ha)
    elevation = 90 - math.degrees(math.acos(max(-1, min(1, cos_zen))))
    return round(elevation, 2)

print("example_elevation_equator_noon_utc:", approximate_solar(0.0, 0.0, datetime(2026, 6, 21, 12, tzinfo=timezone.utc)))
print("use: shadow bearing -> solar azimuth; known height / shadow length -> elevation; enumerate date/time and timezone/DST")
```
