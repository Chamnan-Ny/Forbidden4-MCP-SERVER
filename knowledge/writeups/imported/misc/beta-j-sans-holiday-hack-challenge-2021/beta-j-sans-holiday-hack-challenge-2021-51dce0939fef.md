# OBJECTIVE 3 - Thaw Frost Tower's Entrance

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5820C7F3912228E`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2021
> Original path: OBJECTIVE 03 - Thaw Frost Towers Entrance.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2003%20-%20Thaw%20Frost%20Towers%20Entrance.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2021
**Difficulty:** 

## Description

Turn up the heat to defrost the entrance to Frost Tower. Click on the Items tab in your badge to find a link to the Wifi Dongle’s CLI interface. Talk to Greasy Gopherguts outside the tower for tips.#

## Concept

Turn up the heat to defrost the entrance to Frost Tower. Click on the Items tab in your badge to find a link to the Wifi Dongle’s CLI interface. Talk to Greasy Gopherguts outside the tower for tips.#

## Objective

Reproduce the documented solution for OBJECTIVE 3 - Thaw Frost Tower's Entrance and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)
- PROCEDURE : (command 3)

## Tools

curl

## Phases

### analysis: PROCEDURE :

There’s an open window conveniently located close to Greasy Gopherguts – I’m thinking I can probably do a Wi-Fi scan from somewhere near this window... Running iwconfig confirms that I have a wifi interface named wlan0, so I can now scan for Wi-Fi networks on this interface: No luck.... oh wait there’s another open window and I think I can spot a round access point stuck to the wall too! OK, so let’s give this another go: Connecting to the (thankfully unsecured) Wi-Fi network we get a helpful MO

```bash
elf@4979e808b4f5:~$ iwconfig
wlan0     IEEE 802.11  ESSID:off/any
          Mode:Managed  Access Point: Not-Associated   Tx-Power=22 dBm
          Retry:off   RTS thr:off   Fragment thr=7 B
          Power Management:on
```

**Expected:** elf@4979e808b4f5:~$ iwlist wlan0 scan    
wlan0     No scan results
...
elf@b72ff8033ef5:~$ iwconfig wlan0 essid FROST-Nidus-Setup
** New network connection to Nidus Thermostat detected! Visit http://nidus-setup:8080/ to complete setup
(The setup is compatible with the 'curl' utility)

### analysis: PROCEDURE : (command 2)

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

**Expected:** elf@4979e808b4f5:~$ iwlist wlan0 scan    
wlan0     No scan results
...
elf@b72ff8033ef5:~$ iwconfig wlan0 essid FROST-Nidus-Setup
** New network connection to Nidus Thermostat detected! Visit http://nidus-setup:8080/ to complete setup
(The setup is compatible with the 'curl' utility)

### analysis: PROCEDURE : (command 3)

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

**Expected:** elf@4979e808b4f5:~$ iwlist wlan0 scan    
wlan0     No scan results
...
elf@b72ff8033ef5:~$ iwconfig wlan0 essid FROST-Nidus-Setup
** New network connection to Nidus Thermostat detected! Visit http://nidus-setup:8080/ to complete setup
(The setup is compatible with the 'curl' utility)

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2021`
- Path: `OBJECTIVE 03 - Thaw Frost Towers Entrance.md`
- Commit: `c4aa4494b21d750b8922b0385edba9eb388ec02b`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2003%20-%20Thaw%20Frost%20Towers%20Entrance.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
