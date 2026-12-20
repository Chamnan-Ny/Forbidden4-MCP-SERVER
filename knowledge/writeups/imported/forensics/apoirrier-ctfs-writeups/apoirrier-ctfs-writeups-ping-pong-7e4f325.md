# Ping pong

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B6091B76BD8A929A`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Forensics/PingPong.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Forensics/PingPong.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous fournit une capture réseau contenant des paquets ICMP (ping). On remarque que les tailles des paquets sont différentes, alors que les ping sont censés être de même taille. De plus, on voit les tailles des premiers paquets: 94, 90, 94: le premier et troisième paquet ont la même longueur, et le second est 4 de moins, comme les codes ASCII de 404. En regardant de plus près, la taille du payload du paquet est exactement le code ASCII de 404, donc le flag est probablement caché ici.

## Concept

Reproduce the documented solution for Ping pong and recover the flag.

## Objective

Reproduce the documented solution for Ping pong and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

Le script Python suivant permet de récupérer le flag: Flag: .

```python
from scapy.all import *

flag = []

for packet in rdpcap('ping.pcapng'):
    if packet['IP'].src != "{target_ip}":
        continue
    flag.append(len(packet) - 42)

print("".join([chr(x) for x in flag]))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Forensics/PingPong.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Forensics/PingPong.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
