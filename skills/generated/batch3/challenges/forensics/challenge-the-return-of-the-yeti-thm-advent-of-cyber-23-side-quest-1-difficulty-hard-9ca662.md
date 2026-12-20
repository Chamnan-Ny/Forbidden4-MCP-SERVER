---
id: challenge-the-return-of-the-yeti-thm-advent-of-cyber-23-side-quest-1-difficulty-hard-9ca662
name: The Return of the Yeti (THM Advent of Cyber '23 Side Quest 1 Difficulty: Hard)
description: Using the QR code you pieced together in Advent of Cyber Side Quest Main you are given the url for the the first side quest. . Scan the QR code and you are in! Welcome to Return of the Yeti! You are give a file VanSpy.pcapng and 5 questions to answer. Question 1 - What's the name of the WiFi network in the PCAP?* Question 2 - What's the password to access the WiFi network?* Question 3 - What suspicious tool is used by the attacker to extract a juicy file from the server?* Question 4 - What is the case number assigned by the CyberPolice to the issues reported by McSkidy?* Question 5 - What is t
category: forensics
triggers: [the return of the yeti thm advent of cyber 23 side quest 1 d, memory_forensics, 2023 thm aoc side quests, return, yeti, thm, advent, cyber, side, quest]
tools: [file, wireshark, tshark, openssl]
artifacts: [.pcapng, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: joannebiltz-ctf-writeups-8406ed8204fc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# The Return of the Yeti (THM Advent of Cyber '23 Side Quest 1 Difficulty: Hard)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `joannebiltz-ctf-writeups-8406ed8204fc.json` (`TECH-9F826B30CFA20EC5`)
**Source validation:** `imported`

## When to use

- The Return of the Yeti (THM Advent of Cyber '23 Side Quest 1 Difficulty: Hard)
- memory_forensics
- 2023 THM AOC Side Quests

## Steps

### 1. Solution

Open the .pcapng file in Wireshark to begin. You should immediately see the answer to Q1 in the Beacon packets. To find the answer to Q2, the wifi password, we need to find the right tool to use. After a little googling I found that aircrack-ng was the best tool for this. To use aircrack-ng we will need the wifi name and the source MAC address from the pcapng file. Aircrack-ng does not work with pcapng files and will need to be converted to a .pcap file first. Use tshark in your terminal to get

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
