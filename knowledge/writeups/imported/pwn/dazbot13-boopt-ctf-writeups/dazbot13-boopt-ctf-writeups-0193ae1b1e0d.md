# Operation BLACKHOLE 1→8 — Analyse de trafic DDoS (pcap)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE2428829A87BA6A`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: out-context/operation-blackhole.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/out-context/operation-blackhole.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Our subsidiary, Acme Corp, was hit by a DDoS attack last night. The SOC team captured the network traffic during the incident. Objective: Analyze CTF1.pcapng and answer the 8 questions.* Les 8 challenges partagent le même fichier pcap et posent chacun une question d'analyse forensique réseau. L'outil principal est Wireshark (ou tshark en ligne de commande).

## Concept

Our subsidiary, Acme Corp, was hit by a DDoS attack last night. The SOC team captured the network traffic during the incident. Objective: Analyze CTF1.pcapng and answer the 8 questions.* Les 8 challenges partagent le même fichier pcap et posent chacun une question d'analyse forensique réseau. L'outil principal est Wireshark (ou tshark en ligne de commande).

## Objective

Reproduce the documented solution for Operation BLACKHOLE 1→8 — Analyse de trafic DDoS (pcap) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- BLACKHOLE 6 (15 pts) — « What is the duration of the attack, in seconds? »
- BLACKHOLE 7 (15 pts) — « How many HTTP requests does the capture contain? »
- BLACKHOLE 8 (30 pts) — « What is the flag hidden in an HTTP header? »

## Tools

wireshark, tshark

## Phases

### exploitation: BLACKHOLE 6 (15 pts) — « What is the duration of the attack, in seconds? »

Filtrer les requêtes de l'attaquant : ip.src == . Prendre le timestamp du premier et du dernier paquet. En tshark : Flag : <REDACTED_FLAG>

```bash
tshark -r CTF1.pcapng -Y "ip.src == " -T fields -e frame.time_epoch | \
  awk 'NR==1{first=$1} END{printf "%.0f\n", $1-first}'
```

### analysis: BLACKHOLE 7 (15 pts) — « How many HTTP requests does the capture contain? »

Attention : compter toutes les requêtes HTTP du pcap (pas seulement celles de l'attaquant), sauf si la question précise « malicious requests ». Flag : <REDACTED_FLAG>

```bash
tshark -r CTF1.pcapng -Y "http.request" | wc -l
```

### flag_recovery: BLACKHOLE 8 (30 pts) — « What is the flag hidden in an HTTP header? »

Parcourir les headers HTTP inhabituels. Chercher un header custom contenant <REDACTED_FLAG>"<REDACTED_FLAG>" sur les bytes du paquet. Flag : <REDACTED_FLAG>

```bash
tshark -r CTF1.pcapng -Y "http" -T fields -e http.request.full_uri -e http.response.code \
  -e http.file_data -e http.request.line | grep -iE 'ctf\{|flag'
```

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `out-context/operation-blackhole.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/out-context/operation-blackhole.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
