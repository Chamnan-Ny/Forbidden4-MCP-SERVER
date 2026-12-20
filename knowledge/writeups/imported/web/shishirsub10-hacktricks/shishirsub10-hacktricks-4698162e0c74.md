# Evil Twin EAP-TLS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-953AD733B13AB3D6`
> Repository: shishirsub10/hacktricks
> Original path: generic-methodologies-and-resources/pentesting-wifi/evil-twin-eap-tls.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/pentesting-wifi/evil-twin-eap-tls.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

During an assessment, an interesting error was encountered when using the hostapd-wpe tool. The tool rejected the client's connection due to the client's certificate being signed by an unknown Certificate Authority (CA). This indicated that the client did trust the fake server's certificate, pointing to lax security configurations on the client side.

## Concept

During an assessment, an interesting error was encountered when using the hostapd-wpe tool. The tool rejected the client's connection due to the client's certificate being signed by an unknown Certificate Authority (CA). This indicated that the client did trust the fake server's certificate, pointing to lax security configurations on the client side.

## Objective

The goal was to modify the tool to accept any client certificate. This would allow the establishment of a connection with the malicious wireless network and enable a MiTM attack, potentially capturing plaintext credentials or other sensitive data.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Objective: Setting Up a Man-in-the-Middle (MiTM) Attack
- Solution: Modifying `hostapd-wpe
- Execution of the Attack
- Observations from the Attack

## Tools

openssl

## Phases

### exploitation: Objective: Setting Up a Man-in-the-Middle (MiTM) Attack

The goal was to modify the tool to accept any client certificate. This would allow the establishment of a connection with the malicious wireless network and enable a MiTM attack, potentially capturing plaintext credentials or other sensitive data.

### exploitation: Solution: Modifying `hostapd-wpe`

Analysis of the source code of hostapd-wpe revealed that the client certificate validation was controlled by a parameter (verify_peer) in the OpenSSL function SSL_set_verify. By changing this parameter's value from 1 (validate) to 0 (do not validate), the tool was made to accept any client certificate.

**Expected:** revealed that the client certificate validation was controlled by a parameter (verify_peer) in the OpenSSL function SSL_set_verify.

### exploitation: Execution of the Attack

1. Environment Check: Use airodump-ng to monitor wireless networks and identify targets. 2. Set Up Fake AP: Run the modified hostapd-wpe to create a fake Access Point (AP) mimicking the target network. 3. Captive Portal Customization: Customize the login page of the captive portal to appear legitimate and familiar to the target user. 4. De-authentication Attack: Optionally, perform a de-auth attack to disconnect the client from the legitimate network and connect them to the fake AP. 5. Capturing

### exploitation: Observations from the Attack

On Windows machines, the system might automatically connect to the fake AP, presenting the captive portal when web navigation is attempted. On an iPhone, the user might be prompted to accept a new certificate and then presented with the captive portal.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `generic-methodologies-and-resources/pentesting-wifi/evil-twin-eap-tls.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/generic-methodologies-and-resources/pentesting-wifi/evil-twin-eap-tls.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
