# The False Timeline

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-42D2690AAA7B37BF`
> Repository: hax1ng/css-ctf-2026-return-of-nexus
> Original path: forensics/the-false-timeline/README.md
> Source: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/forensics/the-false-timeline/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Css CTF 2026 Return Of Nexus
**Difficulty:** 

## Description

Nexus Incident Response recovered a filesystem image from Relay NX-17 after an unauthorised emergency key export. The application log blames Relay Administrator KAI-7, timestamping the export at ~03:17 — but KAI-7's session had already closed. Reconstruct the *true* incident timeline and recover the stolen emergency access key. Attachment: nexus_relay.img.xz (compresses a 128 MiB ext4 image — omitted here, see Files).

## Concept

Reproduce the documented solution for The False Timeline and recover the flag.

## Objective

Reproduce the documented solution for The False Timeline and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Vulnerability / core concept
- Vulnerability / core concept (command 2)
- Vulnerability / core concept (command 3)
- Exploitation

## Tools

python, file, sleuthkit

## Phases

### analysis: Vulnerability / core concept

Timeline tampering. The attacker leaned on the fact that an analyst will trust the first, most human-readable log. relay.log says: But three independent sources contradict it. auth.log shows KAI-7 logged out and then a su to the service account: metadata.db attributes the actual job to svc-relay, not KAI-7: And audit.log shows the real chain of events under svc-relay (uid 998), including the anti-forensic touch that planted the misleading mtime: (The event 99 proctitle hex decodes to touch -r /e

Documented artifact:
2101-10-01T03:17:03+10:00 relay-core: WARN export request accepted principal=KAI-7 resource=emergency-core

**Expected:** shows KAI-7 logged out and then a su to the service account: metadata.

### analysis: Vulnerability / core concept (command 2)

Timeline tampering. The attacker leaned on the fact that an analyst will trust the first, most human-readable log. relay.log says: But three independent sources contradict it. auth.log shows KAI-7 logged out and then a su to the service account: metadata.db attributes the actual job to svc-relay, not KAI-7: And audit.log shows the real chain of events under svc-relay (uid 998), including the anti-forensic touch that planted the misleading mtime: (The event 99 proctitle hex decodes to touch -r /e

Documented artifact:
02:52:11  Accepted publickey for kai ... session opened for user kai
03:05:41  session closed for user kai            <-- KAI-7 gone
03:10:02  Successful su for svc-relay by root    <-- someone else takes over

**Expected:** shows KAI-7 logged out and then a su to the service account: metadata.

### analysis: Vulnerability / core concept (command 3)

Timeline tampering. The attacker leaned on the fact that an analyst will trust the first, most human-readable log. relay.log says: But three independent sources contradict it. auth.log shows KAI-7 logged out and then a su to the service account: metadata.db attributes the actual job to svc-relay, not KAI-7: And audit.log shows the real chain of events under svc-relay (uid 998), including the anti-forensic touch that planted the misleading mtime: (The event 99 proctitle hex decodes to touch -r /e

Documented artifact:
sessions: b7a1c8d9-... KAI-7     ends epoch 4157543141 (03:05:41)
sessions: aab0c8b2-... svc-relay starts 4157543482, (never closed)
jobs:     2  session=aab0c8b2-...  emergency_export  emergency-core  completed  4157543568

**Expected:** shows KAI-7 logged out and then a su to the service account: metadata.

### exploitation: Exploitation

exporter.py derives the AES-256-GCM key deterministically from the execution context: All three inputs are recoverable from the evidence — and must be the *true* ones, not the decoy 03:17/KAI-7 values: machine_id = etc/machine-id session_uuid / event_epoch = the emergency_export row in metadata.db (session aab0c8b2-f8b1-4f11-9a72-6d8123a1005a, epoch 4157543568) solve.py pulls those, derives the key, and runs AES-GCM *authenticated* decryption over .ekey-cache. GCM's tag check means a wrong conte

```python
material = f"{machine_id.strip()}|{session_uuid.strip()}|{int(event_epoch)}"
key = hashlib.sha256(material.encode()).digest()
# on-disk blob: b"NXKEY_V1" + 12-byte nonce + ciphertext||tag
```

### exploitation: Exploitation (command 2)

exporter.py derives the AES-256-GCM key deterministically from the execution context: All three inputs are recoverable from the evidence — and must be the *true* ones, not the decoy 03:17/KAI-7 values: machine_id = etc/machine-id session_uuid / event_epoch = the emergency_export row in metadata.db (session aab0c8b2-f8b1-4f11-9a72-6d8123a1005a, epoch 4157543568) solve.py pulls those, derives the key, and runs AES-GCM *authenticated* decryption over .ekey-cache. GCM's tag check means a wrong conte

```bash
python3 solve.py
<REDACTED_FLAG>
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Never trust a single log. Cross-reference the application log against auth.log,
- touch -r copies a reference file's timestamps; a cache whose mtime exactly matches
- AES-GCM makes a great correctness oracle: if your reconstructed key/context is wrong,

## Source

- Repository: `hax1ng/css-ctf-2026-return-of-nexus`
- Path: `forensics/the-false-timeline/README.md`
- Commit: `7cbcbb44022c3743af5d20968d431f7a55caf583`
- URL: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/forensics/the-false-timeline/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
