# OBJECTIVE 11 - Customer Complaint Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63FAC6A32A8ED29A`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2021
> Original path: OBJECTIVE 11 - Customer Complaint Analysis.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2011%20-%20Customer%20Complaint%20Analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2021
**Difficulty:** 

## Description

A human has accessed the Jack Frost Tower network with a non-compliant host. Which three trolls complained about the human? Enter the troll names in alphabetical order separated by spaces. Talk to Tinsel Upatree in the kitchen for hints.

## Concept

A human has accessed the Jack Frost Tower network with a non-compliant host. Which three trolls complained about the human? Enter the troll names in alphabetical order separated by spaces. Talk to Tinsel Upatree in the kitchen for hints.

## Objective

Reproduce the documented solution for OBJECTIVE 11 - Customer Complaint Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)

## Tools

file, wireshark

## Phases

### analysis: PROCEDURE :

It’s clear that this is going to be a WireShark filtering challenge – so first thing to do is to fire up WireShark and open the provided pcap file. Looking at the pcap file I can see that complaints are registered through a web form called /feedback/guest_complaint.php in plaintext through an HTTP PUT method. We can filter for these events by using the following simple display filter: The hints make reference to RFC3514 which sets the reserved bit in an IPv4 header to mark the packet as ‘evil’.

Documented artifact:
http contains "complaint.php" and http contains "POST" and  ip.flags.rb==0

**Expected:** http contains "complaint.php" and http contains "POST"

### analysis: PROCEDURE : (command 2)

It’s clear that this is going to be a WireShark filtering challenge – so first thing to do is to fire up WireShark and open the provided pcap file. Looking at the pcap file I can see that complaints are registered through a web form called /feedback/guest_complaint.php in plaintext through an HTTP PUT method. We can filter for these events by using the following simple display filter: The hints make reference to RFC3514 which sets the reserved bit in an IPv4 header to mark the packet as ‘evil’.

Documented artifact:
http contains "complaint.php" and http contains "POST" and http contains "1024" and  ip.flags.rb==1

**Expected:** http contains "complaint.php" and http contains "POST"

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2021`
- Path: `OBJECTIVE 11 - Customer Complaint Analysis.md`
- Commit: `c4aa4494b21d750b8922b0385edba9eb388ec02b`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2021/blob/c4aa4494b21d750b8922b0385edba9eb388ec02b/OBJECTIVE%2011%20-%20Customer%20Complaint%20Analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
