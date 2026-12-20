---
id: misc-tpm2-measured-boot-attestation
name: TPM 2.0, measured boot, and attestation forensics
description: "Parse TPM 2.0 event logs, PCR banks, quotes, NV indices, sealed objects, and BitLocker/measured-boot artifacts; validate boot-chain integrity and recover secrets from provisioning or misconfiguration."
category: misc
triggers: ["tpm", "tpm2", "pcr", "measured boot", "event log", "tcg", "attestation", "quote", "bitlocker", "nvram", "tpm2-tools"]
tools: ["python3"]
optional_tools: ["python3", "tpm2_pcrread", "tpm2_eventlog", "tpm2_quote", "tpm2_nvread", "tpm2_unseal", "dislocker", "cryptsetup"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, forensics-windows-endpoint-timeline-deep]
references: [skill:misc-category-overview, skill:forensics-windows-endpoint-timeline-deep]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://trustedcomputinggroup.org/resource/tpm-library-specification/"
source_license: "Reference-documentation"
---
# TPM 2.0, measured boot, and attestation forensics

Use for authorized firmware/disk images containing TPM event logs, PCRs, sealed blobs, or BitLocker metadata.

## Workflow

1. **Locate TPM evidence.** Look for TCG event logs (`/sys/kernel/security/tpm0/binary_bios_measurements`, Windows `Measurements` WMI/EVTX, UEFI event logs), TPM NV indices (`0x01c10100+` BitLocker, owner/auth), PCR banks (SHA-1/SHA-256), `tpm2-tools` context files, and BitLocker/LUKS headers.
2. **Replay measurements.** Parse crypto-agile TCG event log records (PCR index, event type, digest, event data), replay extend operations into PCR banks, and compare against TPM quote/PCR values. Check Secure Boot db/dbx, boot manager, kernel/initrd, and option ROM measurements for gaps or unexpected entries.
3. **Analyze keys and sealed data.** Inspect TPM sealed objects and policy sessions (PCR policy, auth value, NV index, hierarchy), authorization values, and key hierarchies (SRK/EK/AK). For BitLocker/LUKS, look for recovery key protectors, TPM-sealed VMK, clear VMK in memory, or weak PCR policy that permits unlocking after tampering.
4. **Test attestation logic.** Validate quote signature, nonce freshness, PCR selection, and event-log quote matching. Check whether the verifier accepts stale/replayed quotes, mismatched PCR banks, or event-log truncation.
5. **Evidence.** Record event log offsets, PCR indices/banks, replayed vs quoted digest, policy hashes, NV index/owner, and recovered secret/path. Do not attempt to tamper with a real device TPM.

## Research basis

- Primary reference: https://trustedcomputinggroup.org/resource/tpm-library-specification/ (TPM 2.0 Library)
- Secondary reference: https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/trusted-platform-module-overview
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"tpm", b"pcr", b"tcg", b"bitlocker", b"eventlog", b"measurements", b"nvram", b"sealed"]
hits = [t.decode() for t in terms if t in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "tpm_signals:", hits)
print("next: parse event log records, replay PCR extends, inspect sealed/NV objects and quote signatures")
```
