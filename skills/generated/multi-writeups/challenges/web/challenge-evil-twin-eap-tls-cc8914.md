---
id: challenge-evil-twin-eap-tls-cc8914
name: Evil Twin EAP-TLS
description: During an assessment, an interesting error was encountered when using the hostapd-wpe tool. The tool rejected the client's connection due to the client's certificate being signed by an unknown Certificate Authority (CA). This indicated that the client did trust the fake server's certificate, pointing to lax security configurations on the client side.
category: web
triggers: [evil twin eap-tls, path_traversal, unknown, evil, twin, eap-tls]
tools: [openssl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-4698162e0c74
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Evil Twin EAP-TLS

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-4698162e0c74.json` (`TECH-953AD733B13AB3D6`)
**Source validation:** `imported`

## When to use

- Evil Twin EAP-TLS
- path_traversal
- Unknown

## Steps

### 1. Objective: Setting Up a Man-in-the-Middle (MiTM) Attack

The goal was to modify the tool to accept any client certificate. This would allow the establishment of a connection with the malicious wireless network and enable a MiTM attack, potentially capturing plaintext credentials or other sensitive data.

### 2. Solution: Modifying `hostapd-wpe`

Analysis of the source code of hostapd-wpe revealed that the client certificate validation was controlled by a parameter (verify_peer) in the OpenSSL function SSL_set_verify. By changing this parameter's value from 1 (validate) to 0 (do not validate), the tool was made to accept any client certificate.

**Expected:** revealed that the client certificate validation was controlled by a parameter (verify_peer) in the OpenSSL function SSL_set_verify.

### 3. Execution of the Attack

1. Environment Check: Use airodump-ng to monitor wireless networks and identify targets. 2. Set Up Fake AP: Run the modified hostapd-wpe to create a fake Access Point (AP) mimicking the target network. 3. Captive Portal Customization: Customize the login page of the captive portal to appear legitimate and familiar to the target user. 4. De-authentication Attack: Optionally, perform a de-auth attack to disconnect the client from the legitimate network and connect them to the fake AP. 5. Capturing

### 4. Observations from the Attack

On Windows machines, the system might automatically connect to the fake AP, presenting the captive portal when web navigation is attempted. On an iPhone, the user might be prompted to accept a new certificate and then presented with the captive portal.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
