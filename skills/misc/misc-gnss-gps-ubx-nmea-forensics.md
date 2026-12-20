---
id: misc-gnss-gps-ubx-nmea-forensics
name: GNSS/GPS NMEA, UBX, RTCM, and RINEX analysis
description: "Parse GPS/GNSS logs (NMEA, u-blox UBX, RTCM, RINEX), validate fix/trajectory consistency, and detect spoofing, jamming, teleportation, or timestamp anomalies."
category: misc
triggers: ["gnss", "gps", "nmea", "ubx", "rtcm", "rinex", "gps spoofing", "gnss spoofing", "pseudorange", "ephemeris", "geofence", "satellite navigation"]
tools: ["python3"]
optional_tools: ["python3", "gpsbabel", "rtklib", "gnuradio", "tshark"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-salseo-d31899]
references: [skill:misc-category-overview, skill:challenge-salseo-d31899]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.gps.gov/technical/"
source_license: "Reference-documentation"
---
# GNSS/GPS NMEA, UBX, RTCM, and RINEX analysis

Use for GPS logs, NMEA text, UBX binary captures, RINEX observation/navigation files, or telemetry dumps in CTF challenges.

## Workflow

1. **Identify format and version.** NMEA 0183 ASCII sentences start with `$` and end with `*XX` checksum (`$GNGGA`, `$GNRMC`, `$GNGSA`, `$GPGSV`, `$GNVTG`, `$GNGLL`); u-blox UBX binary frames start with sync `B5 62`, class/id, length, payload, checksum; RTCM3 starts `D3 00`; RINEX has a header with version/observables/time system. Split concatenated streams and validate checksums.
2. **Extract fixes and health.** Parse time, latitude/longitude, fix quality, number of satellites, HDOP/PDOP, altitude, geoid separation, speed/course, and receiver clock bias. Note timestamps in UTC vs GPS week/seconds and leap-second offset.
3. **Check consistency.** Plot or compute implied speed/acceleration between consecutive fixes, compare with timestamps and map roads/water, look for abrupt jumps, stationary drift, repeated identical coordinates, missing satellite counts, impossible HDOP, or constellation changes. GNSS spoofing may show synchronized jumps, low C/N0 anomalies, or a receiver reporting a valid fix in an impossible location.
4. **Analyze signal/navigation data.** For UBX inspect NAV-PVT, NAV-STATUS, NAV-SAT, RAWX, RXM-RAWX/RTCM, survey-in, and antenna status frames. For RINEX compare pseudoranges, carrier phase, cycle slips, and broadcast ephemeris/orbit positions; compute expected satellite geometry if needed. For RTCM decode message types and base-station coordinates.
5. **Verify and document.** Reconstruct the trajectory/event window and any geofence violation or hidden message in coordinates/waypoints. Record file offset, sentence/frame type, checksum validity, time system, and the anomaly that supports the conclusion.

## Research basis

- Primary reference: https://www.gps.gov/technical/ (GPS.gov technical documentation)
- Secondary reference: https://www.u-blox.com/en/product/u-center (u-blox receiver/NMEA/UBX tooling documentation)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
import re
from collections import Counter
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
text = data.decode("ascii", errors="ignore")
nmea = re.findall(r"\$(?:GN|GP|GL|GA|GB|BD)[A-Z]{3},[^*\r\n]*\*[0-9A-Fa-f]{2}", text)
types = Counter(sentence[1:6] for sentence in nmea)
ubx = data.count(b"\xb5\x62")
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "nmea_sentences:", len(nmea), "types:", dict(types), "ubx_sync_count:", ubx)
if nmea:
    print("first_sentences:", nmea[:3])
```
