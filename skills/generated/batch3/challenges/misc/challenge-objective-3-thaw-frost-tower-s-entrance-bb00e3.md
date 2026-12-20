---
id: challenge-objective-3-thaw-frost-tower-s-entrance-bb00e3
name: OBJECTIVE 3 - Thaw Frost Tower's Entrance
description: Turn up the heat to defrost the entrance to Frost Tower. Click on the Items tab in your badge to find a link to the Wifi Dongle’s CLI interface. Talk to Greasy Gopherguts outside the tower for tips.#
category: misc
triggers: [objective 3 - thaw frost tower s entrance, general, sans holiday hack challenge 2021, objective, thaw, frost, tower, entrance]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2021-51dce0939fef
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 3 - Thaw Frost Tower's Entrance

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2021-51dce0939fef.json` (`TECH-C5820C7F3912228E`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 3 - Thaw Frost Tower's Entrance
- general
- SANS Holiday Hack Challenge 2021

## Steps

### 1. PROCEDURE :

There’s an open window conveniently located close to Greasy Gopherguts – I’m thinking I can probably do a Wi-Fi scan from somewhere near this window... Running iwconfig confirms that I have a wifi interface named wlan0, so I can now scan for Wi-Fi networks on this interface: No luck.... oh wait there’s another open window and I think I can spot a round access point stuck to the wall too! OK, so let’s give this another go: Connecting to the (thankfully unsecured) Wi-Fi network we get a helpful MO

```bash
elf@4979e808b4f5:~$ iwconfig
wlan0     IEEE 802.11  ESSID:off/any
          Mode:Managed  Access Point: Not-Associated   Tx-Power=22 dBm
          Retry:off   RTS thr:off   Fragment thr=7 B
          Power Management:on
```

**Expected:** elf@4979e808b4f5:~$ iwlist wlan0 scan wlan0 No scan results ... elf@b72ff8033ef5:~$ iwconfig wlan0 essid FROST-Nidus-Setup ** New network connection to Nidus Thermostat detected! Visit http://nidus-setup:8080/ to complete setup (The setup is compatible with the 'curl' utility)

### 2. PROCEDURE : (command 2)

There’s an open window conveniently located close to Greasy Gopherguts – I’m thinking I can probably do a Wi-Fi scan from somewhere near this window... Running iwconfig confirms that I have a wifi interface named wlan0, so I can now scan for Wi-Fi networks on this interface: No luck.... oh wait there’s another open window and I think I can spot a round access point stuck to the wall too! OK, so let’s give this another go: Connecting to the (thankfully unsecured) Wi-Fi network we get a helpful MO

```bash
elf@b72ff8033ef5:~$ iwlist wlan0 scan
wlan0     Scan completed :
          Cell 01 - Address: 02:4A:46:68:69:21
                    Frequency:5.2 GHz (Channel 40)
                    Quality=48/70  Signal level=-62 dBm
                    Encryption key:off
                    Bit Rates:400 Mb/s
                    ESSID:"FROST-Nidus-Setup"
```

**Expected:** elf@4979e808b4f5:~$ iwlist wlan0 scan wlan0 No scan results ... elf@b72ff8033ef5:~$ iwconfig wlan0 essid FROST-Nidus-Setup ** New network connection to Nidus Thermostat detected! Visit http://nidus-setup:8080/ to complete setup (The setup is compatible with the 'curl' utility)

### 3. PROCEDURE : (command 3)

There’s an open window conveniently located close to Greasy Gopherguts – I’m thinking I can probably do a Wi-Fi scan from somewhere near this window... Running iwconfig confirms that I have a wifi interface named wlan0, so I can now scan for Wi-Fi networks on this interface: No luck.... oh wait there’s another open window and I think I can spot a round access point stuck to the wall too! OK, so let’s give this another go: Connecting to the (thankfully unsecured) Wi-Fi network we get a helpful MO

```bash
elf@b72ff8033ef5:~$ curl http://nidus-setup:8080/
◈──────────────────────────────────────────────────────────────────────────────◈

Nidus Thermostat Setup

◈──────────────────────────────────────────────────────────────────────────────◈

WARNING Your Nidus Thermostat is not currently configured! Access to this
device is restricted until you register your thermostat » /register. Once you
have completed registration, the device will be fully activated.

In the meantime, Due to North Pole Health and Safety regulations
42 N.P.H.S 2600(h)(0) - frostbite protection, you may adjust the temperature.

API

The API for your Nidus Thermostat is located at http://nidus-setup:8080/apidoc
```

**Expected:** elf@4979e808b4f5:~$ iwlist wlan0 scan wlan0 No scan results ... elf@b72ff8033ef5:~$ iwconfig wlan0 essid FROST-Nidus-Setup ** New network connection to Nidus Thermostat detected! Visit http://nidus-setup:8080/ to complete setup (The setup is compatible with the 'curl' utility)

## Placeholders to review

`IEEE`, `ESSID`, `RTS`, `FROST`, `WARNING`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
