# Welcome to Wireshark 66 - Forensics Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D09BB14EE48C0D1`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Forensics/Welcome To Wireshark/readme.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/Welcome%20To%20Wireshark/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

We believe someone is using TCP to communicate sensitive information to outsiders. Can you find the data?

## Concept

This task is designed for total beginners to introduce them to Wireshark. First, you have to download it. Just follow this link and select the version that suits your system. Once you install it and open the capture file, you'll see a large number of packets. In a nutshell, packets are units of data formatted to be sent over the network. Various protocols are used for formatting them. For this task, we will focus on TCP. To understand TCP for this challenge, you just need to know about the TCP handshake. In short, before sending data, the client must initiate a connection with the server. This is done using different types of TCP packets, as shown below. After initiating the connection, the

## Objective

Reproduce the documented solution for Welcome to Wireshark 66 - Forensics Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis

## Tools

file, wireshark

## Phases

### analysis: Analysis

This task is designed for total beginners to introduce them to Wireshark. First, you have to download it. Just follow this link and select the version that suits your system. Once you install it and open the capture file, you'll see a large number of packets. In a nutshell, packets are units of data formatted to be sent over the network. Various protocols are used for formatting them. For this task, we will focus on TCP. To understand TCP for this challenge, you just need to know about the TCP h

**Expected:** shown below.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Forensics/Welcome To Wireshark/readme.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/Welcome%20To%20Wireshark/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
