---
id: kubstu-ctf-2026-echoes-of-the-plc
name: KubSTU CTF 2026 — Echoes of the PLC
description: After nightly maintenance on a "smart building" lab, the controller calibration log disappeared. The provided network dump is a mix of monitoring, firmware updates, equipment management, and large-scale backup traffic. The analyst is confident the log was transmitted over one of the service channels, but a plain data search found nothing.
category: forensics
triggers: [echoes of the plc, challenge, initial analysis, core idea, walkthrough, key takeaways, kubstu, ctf, echoes, plc]
tools: [tshark]
artifacts: [.pcap]
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: forensics-tech-echoes-of-the-plc-f538fa10
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# KubSTU CTF 2026 — Echoes of the PLC

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-echoes-of-the-plc-f538fa10.json` (`TECH-CE43A95AAEFD983B`)
**Source validation:** `imported`

## When to use

- Echoes of the PLC
- Challenge
- Initial Analysis
- Core Idea
- Walkthrough
- Key Takeaways

## Steps

### 1. Challenge

After nightly maintenance on a "smart building" lab, the controller calibration log disappeared. The provided network dump is a mix of monitoring, firmware updates, equipment management, and large-scale backup traffic. The analyst is confident the log was transmitted over one of the service channels, but a plain data search found nothing.

**Expected:** Produce the intermediate result or answer described here.

### 2. Initial Analysis

The only attachment is `echoes_of_the_plc.pcap`, an 8.71 MiB capture (not committed to this repo due to size — the challenge directory otherwise mirrors what's shown here, minus that file). A straightforward string/content search across the capture comes up empty, which is the challenge's whole point: the log isn't sitting in any single stream in plaintext — it's split and hidden across two unrelated protocols. Scanning the capture for anything unusual (rather than just grepping for text) turns up one short, out-of-place conversation around the 451-second mark: host `10.20.7.23` subscribes to an MQTT topic, `facility/maintenance/calibration-manifest`. MQTT is normally just used for IoT telemetry here, so a subscription to a topic literally named "calibration-manifest" is the thread worth pulling.

**Expected:** Produce the intermediate result or answer described here.

### 3. Core Idea

The MQTT publish on that topic isn't the log itself — it's a **recipe telling you how to reconstruct it from the rest of the capture**. Decoded, it reads: This is a classic **covert-channel-via-steganographic-protocol-abuse** setup: the real payload is smuggled as Modbus register-read responses (an industrial-control protocol that looks completely mundane in a "smart building" capture), XOR-masked against unrelated-looking ICMP Echo Reply payloads, and the pairing key between the two streams is a simple arithmetic offset. Once you know the recipe, extracting the data is pure bookkeeping — no cryptanalysis required, just careful protocol parsing and matching.

```python
{"source":"Modbus/TCP unit=7 function=0x04","order":"transaction_id ascending","mask":"ICMP Echo Reply id=3199; sequence = transaction_id - 0x4000","final":"zlib"}
```

**Expected:** Produce the intermediate result or answer described here.

### 4. Walkthrough

1. **Find and decode the MQTT manifest.** Filtering for the MQTT publish on `facility/maintenance/calibration-manifest` gives the JSON recipe above — this is the map for every remaining step. 2. **Pull the carrier data.** Select Modbus/TCP responses from source port 502 where `unit id == 7` and `function == 0x04` (Read Input Registers). Collect their data payloads keyed by transaction ID; the relevant transactions run `0x4001` through `0x4009`. 3. **Pull the mask data.** Select ICMP Echo Replies with identifier `3199` (`0x0c7f`). Their sequence numbers run 1 through 9, matching `transaction_id - 0x4000` from the Modbus side — that's the pairing rule from the manifest. 4. **XOR and concatenate.** For each Modbus transaction, XOR its data chunk against the ICMP payload with the matching sequence number, then concatenate all nine results in ascending transaction-ID order. 5. **Inflate.** The XORed result starts with `78 da` — the zlib magic bytes — confirming the manifest's `"final":"zlib

```python
PLC calibration journal
   device=west-wing-controller-07
   maintenance-window=2026-08-15T10:37:00Z
   Flag: <REDACTED_FLAG>
   

for transaction in sorted(modbus):
    sequence = transaction - 0x4000
    chunk = modbus[transaction]
    mask = masks.get(sequence)
    decoded.extend(a ^ b for a, b in zip(chunk, mask))
return zlib.decompress(decoded)
```

**Expected:** Produce the intermediate result or answer described here.

### 5. Key Takeaways

- When a plain text/string search across a capture fails, look for protocols and conversations that stand out by *behavior* rather than content — a one-off MQTT subscription in a sea of industrial traffic is the kind of anomaly worth chasing first. - A covert channel doesn't need encryption to hide data: splitting it across two unrelated, legitimate-looking protocols (Modbus reads + ICMP echo replies) and recombining with a simple XOR is enough to defeat casual inspection. - Always check decoded bytes against known magic numbers (`78 da` for zlib) before assuming an XOR/decode step is wrong — it's a fast way to confirm you found the right key/mask.

**Expected:** Produce the intermediate result or answer described here.

## Placeholders to review

`PLC`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
