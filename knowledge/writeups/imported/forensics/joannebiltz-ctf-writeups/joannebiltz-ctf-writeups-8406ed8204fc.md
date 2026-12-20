# The Return of the Yeti (THM Advent of Cyber '23 Side Quest 1 Difficulty: Hard)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F826B30CFA20EC5`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_THM_AOC_Side_Quests/return_of_the_yeti/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_THM_AOC_Side_Quests/return_of_the_yeti/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** 2023 THM AOC Side Quests
**Difficulty:** 

## Description

Using the QR code you pieced together in Advent of Cyber Side Quest Main you are given the url for the the first side quest. . Scan the QR code and you are in! Welcome to Return of the Yeti! You are give a file VanSpy.pcapng and 5 questions to answer. Question 1 - What's the name of the WiFi network in the PCAP?* Question 2 - What's the password to access the WiFi network?* Question 3 - What suspicious tool is used by the attacker to extract a juicy file from the server?* Question 4 - What is the case number assigned by the CyberPolice to the issues reported by McSkidy?* Question 5 - What is the content of the yetikey1.txt file?*

## Concept

Using the QR code you pieced together in Advent of Cyber Side Quest Main you are given the url for the the first side quest. . Scan the QR code and you are in! Welcome to Return of the Yeti! You are give a file VanSpy.pcapng and 5 questions to answer. Question 1 - What's the name of the WiFi network in the PCAP?* Question 2 - What's the password to access the WiFi network?* Question 3 - What suspicious tool is used by the attacker to extract a juicy file from the server?* Question 4 - What is the case number assigned by the CyberPolice to the issues reported by McSkidy?* Question 5 - What is the content of the yetikey1.txt file?*

## Objective

Reproduce the documented solution for The Return of the Yeti (THM Advent of Cyber '23 Side Quest 1 Difficulty: Hard) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, wireshark, tshark, openssl

## Phases

### exploitation: Solution

Open the .pcapng file in Wireshark to begin. You should immediately see the answer to Q1 in the Beacon packets. To find the answer to Q2, the wifi password, we need to find the right tool to use. After a little googling I found that aircrack-ng was the best tool for this. To use aircrack-ng we will need the wifi name and the source MAC address from the pcapng file. Aircrack-ng does not work with pcapng files and will need to be converted to a .pcap file first. Use tshark in your terminal to get

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_THM_AOC_Side_Quests/return_of_the_yeti/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_THM_AOC_Side_Quests/return_of_the_yeti/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
