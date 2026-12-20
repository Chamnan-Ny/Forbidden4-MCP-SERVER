---
id: forensics-automotive-can-uds
name: Automotive CAN/ISO-TP/UDS forensic analysis
description: "Decode SocketCAN/candump captures, ISO-TP frames, and UDS diagnostics to reconstruct ECU sessions, seed-key unlocks, DIDs, and diagnostic writes in authorized lab captures."
category: forensics
triggers: ["can bus", "socketcan", "candump", "isotp", "iso-tp", "uds", "obd-ii", "obd", "automotive", "ecu", "arbitration id", "dbc file"]
tools: ["python3"]
optional_tools: ["python3", "candump", "cansniffer", "canplayer", "tshark", "udsoncan", "can-isotp"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, kubstu-ctf-2026-cry]
references: [skill:forensics-category-overview, skill:kubstu-ctf-2026-cry]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.kernel.org/networking/iso15765-2.html"
source_license: "Reference-documentation"
---
# Automotive CAN/ISO-TP/UDS forensic analysis

Use for candump logs, CAN captures, DBC files, or diagnostic traces from an authorized vehicle lab/CTF.

## Workflow

1. **Parse the capture.** Identify interface, bitrate, standard/extended IDs, CAN FD, and timestamp format. Group arbitration IDs, count periodic vs event frames, and decode DBC signals if provided. Identify diagnostic request/response pairs (e.g., tester ID 0x7xx, ECU response 0x7xx+8).
2. **Reassemble ISO-TP.** Decode Single Frame (SF), First Frame (FF), Consecutive Frame (CF), and Flow Control (FC); handle sequence numbers, padding, and multi-frame reassembly. Map logical requests to functional/physical addresses.
3. **Decode UDS services.** Track `0x10` DiagnosticSessionControl, `0x11` ECUReset, `0x22` ReadDataByIdentifier, `0x27` SecurityAccess (odd subfunction seed, even subfunction key), `0x2E` WriteDataByIdentifier, `0x31` RoutineControl, `0x3E` TesterPresent, `0x19` ReadDTCInformation, and negative responses `0x7F` with NRC. Correlate seed/key exchanges and unlocked services.
4. **Find the weakness.** Check for static/reused seeds, weak seed-to-key algorithm (XOR/add/counter/4-byte transform), missing lockout/rate limiting, hardcoded keys in firmware/DBC, or replayable security access. Recover the key algorithm from firmware/artifact and compute the key for a fresh seed.
5. **Verify.** Reconstruct the diagnostic transaction (session -> seed -> key -> write/routine) and extract the flag/marker or prove the write result. Record CAN IDs, payload hex, timestamps, and DBC signal values.

## Guardrails

Analyze offline captures or a provided lab simulator; never send diagnostic writes to real vehicles.

## Research basis

- Primary reference: https://docs.kernel.org/networking/iso15765-2.html and https://docs.kernel.org/networking/can.html
- Secondary reference: https://udsoncan.readthedocs.io/en/latest/udsoncan/intro.html and https://can-isotp.readthedocs.io/en/latest/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
import re
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
text = data.decode("utf-8", errors="ignore")
frames = re.findall(r"\(\d+\.\d+\)\s+(\w+)#([0-9A-Fa-f]+)", text)
uds = [frame for frame in frames if len(frame[1]) >= 4 and frame[1][:2].upper() in {"10", "11", "22", "27", "2E", "31", "3E", "7F"}]
print("artifact:", path.name, "parsed_frames:", len(frames), "uds_like_frames:", len(uds), "sample_ids:", sorted({f[0] for f in frames})[:12])
if frames:
    print("first_frames:", frames[:5])
```
