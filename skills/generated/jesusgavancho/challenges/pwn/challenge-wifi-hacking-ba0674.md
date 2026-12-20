---
id: challenge-wifi-hacking-ba0674
name: wifi hacking
description: If BSSIDs found, we can find the location for devices using WiGLE. To find BSSID From SSID using WiGLE: 1. Access to WiGLE and login. 2. Go to View → Advanced Search. 3. Open the General Search tab. 4. Input the SSID in the SSID/Network Name. 5. Check the result.
category: pwn
triggers: [wifi hacking, general, unknown, wifi, hacking]
tools: [curl, file]
artifacts: [.cap, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-384ba428c421
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# wifi hacking

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-384ba428c421.json` (`TECH-975B6E62F1116BED`)
**Source validation:** `imported`

## When to use

- wifi hacking
- general
- Unknown

## Steps

### 1. Crack from A Packet Capture File

If we have a packet capture file (.cap or .pcap) of the WiFi network, we can crack the WiFi password using the file.

```bash
aircrack-ng example.cap -w wordlist.txt
```

### 2. Deauthentication Attack

Reference: https://medium.com/@flytechoriginal/state-of-wifi-security-in-2024-b88091015cc2 Using (Freeway)[https://github.com/FLOCK4H/Freeway], we can easily achieve this attack.

```bash
sudo Freeway -i wlan1 -a deauth
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
