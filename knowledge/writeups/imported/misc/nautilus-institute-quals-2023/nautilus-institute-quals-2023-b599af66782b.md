# wifi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-259160F6054D128B`
> Repository: Nautilus-Institute/quals-2023
> Original path: wifi/README.md
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/wifi/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

Hello Special Agent. We've gained access to a network, the password is defcon2023. We set up a proxy for you on a.b.c.d port yyyy Possible Hint: You might want to bridge in the connection to some kind of network simulator.

## Concept

Hello Special Agent. We've gained access to a network, the password is defcon2023. We set up a proxy for you on a.b.c.d port yyyy Possible Hint: You might want to bridge in the connection to some kind of network simulator.

## Objective

Reproduce the documented solution for wifi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Task Details:
- Testing:
- Testing: (command 2)

## Tools

socat, file

## Phases

### analysis: Task Details:

ap.py is running a scapy wifi network with a fake IP stack. Users have to connect. They can bridge macsim and scapy with the tcp port, to solve more easily. Or they will go and fix the wpa2 protocol 1. The very first network has the ssid/password of defcon2023. 2. Once they connect, they can DHCP to get an IP address. From there, they will need to scan the network for a host. The 10.10.x.y machines (where y is the boat ip), 10.10.x.1 will respond to ping. When a TCP packet is sent, the network r

Documented artifact:
BOATHELP = """BLYAT!
    HELP - This help file
    INFO - Info about the Yacht
    ANTENNA - Activate antenna
    POSITION - Show current Position
    DETONATE -
    CODE - Show code

**Expected:** shows them the GOST function for calculating hashes.

### analysis: Testing:

running ap:

```bash
socat exec:./ap.py tcp-listen:4444
```

### analysis: Testing: (command 2)

running ap:

```bash
socat exec:./solve.py tcp-connect:localhost:4444
```

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `wifi/README.md`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/wifi/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
