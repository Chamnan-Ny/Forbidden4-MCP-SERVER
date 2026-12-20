---
id: misc-mavlink-drone-telemetry
name: MAVLink drone telemetry and firmware analysis
description: "Decode MAVLink v1/v2 frames, telemetry logs, mission items, parameters, and signing; analyze ArduPilot/PX4 firmware artifacts and drone radio captures for spoofing, replay, or payload recovery."
category: misc
triggers: ["mavlink", "ardupilot", "px4", "drone", "uav", "telemetry log", "tlog", "mission planner", "qgroundcontrol", "gps spoofing"]
tools: ["python3"]
optional_tools: ["python3", "pymavlink", "mavproxy", "wireshark", "tshark", "strings", "binwalk"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, misc-hardware-rf-sdr-ics-pipeline]
references: [skill:misc-category-overview, skill:misc-hardware-rf-sdr-ics-pipeline]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://mavlink.io/en/"
source_license: "Reference-documentation"
---
# MAVLink drone telemetry and firmware analysis

Use for authorized UAV logs, MAVLink captures, autopilot firmware, or telemetry CTF artifacts.

## Workflow

1. **Decode framing.** MAVLink v1 starts `FE` with length/seq/sysid/compid/msgid/payload/CRC (2-byte X.25 CRC); v2 starts `FD`, includes incompat/compat flags, and may use 13-byte signatures with `MAVLink 2 signing` (timestamp, link ID, signature). Extract frames from pcap/radio logs; validate CRC and message IDs against `common.xml`/dialect XML.
2. **Reconstruct telemetry.** Decode `HEARTBEAT`, `SYS_STATUS`, `GPS_RAW_INT`, `GLOBAL_POSITION_INT`, `ATTITUDE`, `VFR_HUD`, `COMMAND_LONG`, `COMMAND_ACK`, `MISSION_COUNT`/`MISSION_ITEM_INT`, `PARAM_SET`, `STATUSTEXT`, and `RC_CHANNELS`. Build flight track/speed/altitude/mode timeline and identify commands, arming, geofence, or mission changes.
3. **Inspect firmware/config.** Search firmware or logs for `ARDUPILOT`/`PX4`, board strings, parameters (`SYSID_THISMAV`, `FRAME_CLASS`, `FENCE_*`, `ARMING_CHECK`), signing keys, `MAVLink 2` keys, Wi-Fi/telemetry credentials, and OTA/debug interfaces. Check `tlog`/`.bin`/`.ulg` log formats for parameters and hidden strings.
4. **Test security properties.** In a lab simulator only, check for unsigned MAVLink acceptance, replayable commands, weak/default signing keys, unauthorized parameter changes, mission upload without auth, GPS spoofing/eKF anomalies, and telemetry injection. Verify with a controlled simulator state change or telemetry marker.
5. **Evidence.** Record frame offsets, sysid/compid, message IDs, CRC/signature presence, decoded fields, timestamps, and the command/mission that produced the challenge marker. Never transmit RF or commands to real aircraft.

## Research basis

- Primary reference: https://mavlink.io/en/ (protocol, message definitions, signing)
- Secondary reference: https://ardupilot.org/dev/docs/ and https://docs.px4.io/main/en/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"mavlink", b"ardupilot", b"px4", b"heartbeat", b"gps_raw_int", b"command_long", b"mission_item", b"param_set"]
hits = [t.decode() for t in terms if t in lower]
frames = data.count(b"\xfe") + data.count(b"\xfd")
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "mavlink_terms:", hits, "candidate_framing_bytes:", frames)
print("next: decode with pymavlink/mavproxy or custom parser; validate CRC and message IDs")
```
