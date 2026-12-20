---
id: challenge-objective-11-customer-complaint-analysis-77d341
name: OBJECTIVE 11 - Customer Complaint Analysis
description: A human has accessed the Jack Frost Tower network with a non-compliant host. Which three trolls complained about the human? Enter the troll names in alphabetical order separated by spaces. Talk to Tinsel Upatree in the kitchen for hints.
category: web
triggers: [objective 11 - customer complaint analysis, general, sans holiday hack challenge 2021, objective, customer, complaint, analysis]
tools: [file, wireshark]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2021-5f2cddac2e99
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 11 - Customer Complaint Analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2021-5f2cddac2e99.json` (`TECH-63FAC6A32A8ED29A`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 11 - Customer Complaint Analysis
- general
- SANS Holiday Hack Challenge 2021

## Steps

### 1. PROCEDURE :

It’s clear that this is going to be a WireShark filtering challenge – so first thing to do is to fire up WireShark and open the provided pcap file. Looking at the pcap file I can see that complaints are registered through a web form called /feedback/guest_complaint.php in plaintext through an HTTP PUT method. We can filter for these events by using the following simple display filter: The hints make reference to RFC3514 which sets the reserved bit in an IPv4 header to mark the packet as ‘evil’. Documented artifact: http contains "complaint.php" and http contains "POST" and ip.flags.rb==0

**Expected:** http contains "complaint.php" and http contains "POST"

### 2. PROCEDURE : (command 2)

It’s clear that this is going to be a WireShark filtering challenge – so first thing to do is to fire up WireShark and open the provided pcap file. Looking at the pcap file I can see that complaints are registered through a web form called /feedback/guest_complaint.php in plaintext through an HTTP PUT method. We can filter for these events by using the following simple display filter: The hints make reference to RFC3514 which sets the reserved bit in an IPv4 header to mark the packet as ‘evil’. Documented artifact: http contains "complaint.php" and http contains "POST" and http contains "1024" and ip.flags.rb==1

**Expected:** http contains "complaint.php" and http contains "POST"

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
